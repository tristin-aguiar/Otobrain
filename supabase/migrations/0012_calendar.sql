-- Personal calendar: cases, to-dos, notes and important dates.
-- Private to each user. Nobody else can read it, admins included, and the
-- AI Intern reads it only through the owner's own signed-in session.
-- Cases are logged de-identified: procedure, side, attending initials. No
-- patient names, MRNs, dates of birth or photos.

create table public.calendar_items (
  id          bigint generated always as identity primary key,
  user_id     uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  kind        text not null check (kind in ('case', 'todo', 'note', 'date')),
  day         date not null,
  title       text not null check (char_length(title) between 1 and 200),
  details     text not null default '' check (char_length(details) <= 5000),
  side        text check (side in ('Left', 'Right', 'Bilateral', 'Midline')),
  attending   text check (char_length(attending) <= 10),   -- initials only
  done        boolean not null default false,               -- for to-dos
  resources   jsonb not null default '[]'                   -- [{label, url}] the user's own links
              check (jsonb_typeof(resources) = 'array' and jsonb_array_length(resources) <= 30),
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now()
);

create index calendar_items_user_day on public.calendar_items (user_id, day);

create trigger calendar_items_touch before update on public.calendar_items
  for each row execute function public.touch_updated_at();

alter table public.calendar_items enable row level security;

create policy "calendar: owner only" on public.calendar_items
  for all to authenticated
  using (user_id = (select auth.uid()))
  with check (user_id = (select auth.uid()));

revoke all on public.calendar_items from anon;
grant select, insert, update, delete on public.calendar_items to authenticated;
