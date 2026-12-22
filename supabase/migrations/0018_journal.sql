-- My Journal: the Road to ENT Intern Year Bootcamp plan, reflections (typed or
-- spoken), workouts, fitness tests, books and weekly check-ins.
--
-- Private twice over: a row is readable only by the person who wrote it, AND
-- only while that person is an admin. Another admin would get their own empty
-- journal, never this one. To open the journal to residents later, drop the
-- is_admin() half of journal_owner() below; the owner half stays.
-- No patient details, in writing or in recordings.

create function public.journal_owner(owner uuid)
returns boolean
language sql
stable
set search_path = ''
as $$
  select owner = (select auth.uid()) and (select public.is_admin());
$$;
revoke all on function public.journal_owner(uuid) from public, anon;
grant execute on function public.journal_owner(uuid) to authenticated;

create table public.journal_entries (
  id             bigint generated always as identity primary key,
  user_id        uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  day            date not null,
  prompt         text check (char_length(prompt) <= 300),
  body           text not null default '' check (char_length(body) <= 20000),
  transcript     text not null default '' check (char_length(transcript) <= 40000),   -- the recording as text
  audio_path     text unique,                       -- in journal-audio: {user_id}/...
  audio_seconds  integer check (audio_seconds between 0 and 36000),
  created_at     timestamptz not null default now(),
  updated_at     timestamptz not null default now(),
  check (body <> '' or audio_path is not null),
  check (audio_path is null or split_part(audio_path, '/', 1) = user_id::text)
);
create index journal_entries_user_day on public.journal_entries (user_id, day desc);

create table public.journal_weeks (
  user_id      uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  week         date not null check (extract(isodow from week) = 1),   -- a Monday
  study_hours  numeric(4,1) check (study_hours between 0 and 168),
  energy       smallint check (energy between 1 and 5),
  gave         text not null default '' check (char_length(gave) <= 5000),
  drained      text not null default '' check (char_length(drained) <= 5000),
  change_next  text not null default '' check (char_length(change_next) <= 5000),
  updated_at   timestamptz not null default now(),
  primary key (user_id, week)
);

-- Ticks on the plan: weekly topics, phase checkpoints, setup tasks.
create table public.journal_checks (
  user_id  uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  key      text not null check (char_length(key) between 1 and 60),
  done_on  date not null default current_date,
  primary key (user_id, key)
);

create table public.journal_workouts (
  id          bigint generated always as identity primary key,
  user_id     uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  day         date not null,
  kind        text not null check (kind in ('strength', 'cardio', 'other')),
  title       text not null check (char_length(title) between 1 and 120),
  minutes     integer not null check (minutes between 1 and 1440),
  miles       numeric(5,2) check (miles between 0 and 500),
  effort      smallint check (effort between 1 and 5),
  notes       text not null default '' check (char_length(notes) <= 5000),
  post        text not null default '' check (char_length(post) <= 10000),   -- saved draft for social media
  created_at  timestamptz not null default now()
);
create index journal_workouts_user_day on public.journal_workouts (user_id, day desc);

create table public.journal_fitness_tests (
  user_id        uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  week           date not null,
  mile_seconds   integer check (mile_seconds between 1 and 7200),
  pushups        integer check (pushups between 0 and 1000),
  plank_seconds  integer check (plank_seconds between 0 and 36000),
  hang_seconds   integer check (hang_seconds between 0 and 36000),
  primary key (user_id, week)
);

create table public.journal_books (
  id           bigint generated always as identity primary key,
  user_id      uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  title        text not null check (char_length(title) between 1 and 200),
  author       text not null default '' check (char_length(author) <= 200),
  status       text not null default 'reading' check (status in ('want', 'reading', 'finished', 'stopped')),
  medical      boolean not null default false,
  finished_on  date,
  rating       smallint check (rating between 1 and 5),
  takeaway     text not null default '' check (char_length(takeaway) <= 1000),
  review       text not null default '' check (char_length(review) <= 20000),
  post         text not null default '' check (char_length(post) <= 10000),
  created_at   timestamptz not null default now(),
  updated_at   timestamptz not null default now()
);
create index journal_books_user on public.journal_books (user_id);

create table public.journal_reading (
  id       bigint generated always as identity primary key,
  user_id  uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  day      date not null,
  minutes  integer not null check (minutes between 1 and 1440),
  book_id  bigint references public.journal_books (id) on delete set null
);
create index journal_reading_user_day on public.journal_reading (user_id, day desc);
create index journal_reading_book on public.journal_reading (book_id);

-- One evening notification, at a Chicago time the person picks.
create table public.journal_settings (
  user_id    uuid primary key default auth.uid() references public.profiles (id) on delete cascade,
  remind     boolean not null default false,
  remind_at  time not null default '20:30' check (remind_at between '12:00' and '22:30'),
  last_sent  date
);

create trigger journal_entries_touch before update on public.journal_entries for each row execute function public.touch_updated_at();
create trigger journal_weeks_touch   before update on public.journal_weeks   for each row execute function public.touch_updated_at();
create trigger journal_books_touch   before update on public.journal_books   for each row execute function public.touch_updated_at();

do $$
declare t text;
begin
  foreach t in array array['journal_entries','journal_weeks','journal_checks','journal_workouts','journal_fitness_tests','journal_books','journal_reading','journal_settings'] loop
    execute format('alter table public.%I enable row level security', t);
    execute format('create policy "journal: owner only" on public.%I for all to authenticated using (public.journal_owner(user_id)) with check (public.journal_owner(user_id))', t);
    execute format('revoke all on public.%I from anon', t);
    execute format('grant select, insert, update, delete on public.%I to authenticated', t);
  end loop;
end $$;

-- Voice reflections: a private bucket, one folder per person, 25 MB each.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types) values (
  'journal-audio', 'journal-audio', false, 26214400,
  array['audio/mp4','audio/x-m4a','audio/m4a','audio/aac','audio/mpeg','audio/webm','audio/ogg','audio/wav','audio/x-wav']
) on conflict (id) do nothing;

create policy "journal audio: owner read" on storage.objects for select to authenticated
  using (bucket_id = 'journal-audio' and (storage.foldername(name))[1] = (select auth.uid())::text and (select public.is_admin()));
create policy "journal audio: owner insert" on storage.objects for insert to authenticated
  with check (bucket_id = 'journal-audio' and (storage.foldername(name))[1] = (select auth.uid())::text and (select public.is_admin()));
create policy "journal audio: owner delete" on storage.objects for delete to authenticated
  using (bucket_id = 'journal-audio' and (storage.foldername(name))[1] = (select auth.uid())::text and (select public.is_admin()));

-- The send-reminders Edge Function calls this every minute. It returns who to
-- nudge now and marks them, so nobody is nudged twice in a day. It stays quiet
-- once that day's reflection (on Sundays, the week's check-in) is written.
create function public.claim_journal_reminders()
returns table (user_id uuid, sunday boolean)
language sql
security definer
set search_path = ''
as $$
  with clock as (
    select (now() at time zone 'America/Chicago')::date as today, (now() at time zone 'America/Chicago')::time as t
  )
  update public.journal_settings s
  set last_sent = c.today
  from clock c
  where s.remind
    and s.last_sent is distinct from c.today
    and c.t >= s.remind_at and c.t < s.remind_at + interval '1 hour'
    and exists (select 1 from public.profiles p where p.id = s.user_id and p.role = 'admin')
    and case when extract(isodow from c.today) = 7
      then not exists (select 1 from public.journal_weeks w where w.user_id = s.user_id and w.week = c.today - 6)
      else not exists (select 1 from public.journal_entries e where e.user_id = s.user_id and e.day = c.today)
    end
  returning s.user_id, extract(isodow from c.today) = 7;
$$;
revoke all on function public.claim_journal_reminders() from public, anon, authenticated;
grant execute on function public.claim_journal_reminders() to service_role;
