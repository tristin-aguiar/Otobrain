-- Reminders for private calendar entries, phone notification sign-ups, and a
-- private calendar link (iCalendar feed) for Apple, Google or Outlook Calendar.
-- Sending is done by the send-reminders Edge Function (0017 schedules it).

-- 1. "Remind me" on an entry. remind_at is worked out here, in Chicago time,
--    so the app and the sender always agree on when a reminder is due.
alter table public.calendar_items
  add column remind      text check (remind in ('15m', '1h', 'night', 'morning')),
  add column remind_at   timestamptz,
  add column reminded_at timestamptz;

create function public.calendar_items_set_remind_at()
returns trigger
language plpgsql
set search_path = ''
as $$
declare
  due timestamptz;
begin
  due := case
    when new.remind is null then null
    when new.remind in ('15m', '1h') and new.start_time is not null then
      ((new.day + new.start_time) at time zone 'America/Chicago')
        - case new.remind when '15m' then interval '15 minutes' else interval '1 hour' end
    when new.remind = 'night' then ((new.day - 1) + time '20:00') at time zone 'America/Chicago'
    else (new.day + time '06:00') at time zone 'America/Chicago'   -- morning of, and timed choices on all-day entries
  end;
  if tg_op = 'INSERT' or due is distinct from old.remind_at then
    new.remind_at := due;
    new.reminded_at := null;
  end if;
  return new;
end;
$$;

create trigger calendar_items_remind_at before insert or update on public.calendar_items
  for each row execute function public.calendar_items_set_remind_at();

create index calendar_items_due on public.calendar_items (remind_at) where reminded_at is null;

-- 2. Each person's reminder and calendar-link settings. Owner only.
create table public.calendar_settings (
  user_id          uuid primary key default auth.uid() references public.profiles (id) on delete cascade,
  email_reminders  boolean not null default true,
  push_reminders   boolean not null default true,
  feed_token       text unique check (feed_token is null or char_length(feed_token) >= 32),
  updated_at       timestamptz not null default now()
);

create trigger calendar_settings_touch before update on public.calendar_settings
  for each row execute function public.touch_updated_at();

alter table public.calendar_settings enable row level security;
create policy "calendar settings: owner only" on public.calendar_settings for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
revoke all on public.calendar_settings from anon;
grant select, insert, update, delete on public.calendar_settings to authenticated;

-- 3. Phone and browser notification sign-ups (Web Push). Owner only.
create table public.push_subscriptions (
  id          bigint generated always as identity primary key,
  user_id     uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  endpoint    text not null unique check (endpoint ~* '^https://'),
  p256dh      text not null,
  auth        text not null,
  user_agent  text,
  created_at  timestamptz not null default now()
);

create index push_subscriptions_user on public.push_subscriptions (user_id);

alter table public.push_subscriptions enable row level security;
create policy "push subscriptions: owner only" on public.push_subscriptions for all to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
revoke all on public.push_subscriptions from anon;
grant select, insert, update, delete on public.push_subscriptions to authenticated;

-- 4. The calendar link. Calendar apps can't sign in, so the link carries a
--    long random token instead. This function returns only the token owner's
--    entries plus the program events they can see, and nothing else.
create function public.calendar_feed(token text)
returns table (
  uid text, kind text, day date, start_time time, end_time time,
  title text, details text, location text, path text
)
language sql
stable
security definer
set search_path = ''
as $$
  with owner as (
    select s.user_id, p.program
    from public.calendar_settings s
    join public.profiles p on p.id = s.user_id
    where s.feed_token = token and char_length(token) >= 32
  )
  select 'item-' || i.id, i.kind, i.day, i.start_time, i.end_time,
         i.title || case when i.kind = 'case' and (i.side is not null or i.attending is not null)
                         then ' (' || concat_ws(', ', i.side, i.attending) || ')' else '' end,
         i.details, null::text, '/calendar/' || i.id
  from public.calendar_items i
  join owner o on o.user_id = i.user_id
  where i.day between current_date - 60 and current_date + 400
  union all
  select 'event-' || e.id, e.kind, e.day, e.start_time, e.end_time,
         e.title, e.details, e.location, '/calendar/event/' || e.id
  from public.program_events e
  join owner o on e.program is null or e.program = o.program
  where e.day between current_date - 60 and current_date + 400;
$$;

revoke all on function public.calendar_feed(text) from public;
grant execute on function public.calendar_feed(text) to anon, authenticated;
