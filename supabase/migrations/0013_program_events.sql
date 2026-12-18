-- Program events: didactics, grand rounds, journal club, courses and other
-- residency dates that an admin enters once and every resident sees on their
-- own calendar, next to their private entries. Each event can carry its
-- materials: uploaded slides and handouts, links, and journal club articles.
--
-- Who sees an event: signed-in users whose program matches the event's
-- program, or everyone when program is empty. Only admins add, change or
-- remove events and materials. Residents can't change them.
-- Material files live in the private program-materials bucket under a folder
-- named with the event id; a file is readable only when its event is.

create table public.program_events (
  id          bigint generated always as identity primary key,
  kind        text not null check (kind in ('didactics', 'grand_rounds', 'journal_club', 'course', 'event')),
  day         date not null,
  start_time  time,
  end_time    time,
  title       text not null check (char_length(title) between 1 and 200),
  location    text check (char_length(location) <= 200),
  details     text not null default '' check (char_length(details) <= 5000),
  program     text,                              -- null: every program
  created_by  uuid references public.profiles (id) on delete set null default auth.uid(),
  created_at  timestamptz not null default now(),
  updated_at  timestamptz not null default now()
);

create table public.program_event_materials (
  id          bigint generated always as identity primary key,
  event_id    bigint not null references public.program_events (id) on delete cascade,
  kind        text not null check (kind in ('file', 'link', 'article')),
  title       text not null check (char_length(title) between 1 and 300),
  citation    text check (char_length(citation) <= 500),        -- articles: authors, journal, year
  url         text check (url is null or url ~* '^https?://'),
  file_path   text,                                             -- in program-materials: {event_id}/...
  file_name   text,
  created_at  timestamptz not null default now(),
  check (kind <> 'file' or file_path is not null),
  check (kind <> 'link' or url is not null),
  check (file_path is null or split_part(file_path, '/', 1) = event_id::text)
);

create index program_events_day on public.program_events (day);
create index program_event_materials_event on public.program_event_materials (event_id);

create trigger program_events_touch before update on public.program_events
  for each row execute function public.touch_updated_at();

alter table public.program_events          enable row level security;
alter table public.program_event_materials enable row level security;

create policy "program events: read" on public.program_events for select to authenticated using (
  public.is_admin()
  or program is null
  or program = (select p.program from public.profiles p where p.id = (select auth.uid()))
);
create policy "program events: admin" on public.program_events for all to authenticated
  using (public.is_admin()) with check (public.is_admin());

-- Materials follow their event (the subquery applies the event's read rule).
create policy "event materials: read" on public.program_event_materials for select to authenticated using (
  exists (select 1 from public.program_events e where e.id = event_id)
);
create policy "event materials: admin" on public.program_event_materials for all to authenticated
  using (public.is_admin()) with check (public.is_admin());

revoke all on public.program_events, public.program_event_materials from anon;
grant select, insert, update, delete on public.program_events, public.program_event_materials to authenticated;

-- Material files: PDFs, slides, documents, images and short videos, 50 MB each.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types) values (
  'program-materials', 'program-materials', false, 52428800,
  array[
    'application/pdf',
    'application/vnd.ms-powerpoint',
    'application/vnd.openxmlformats-officedocument.presentationml.presentation',
    'application/msword',
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
    'application/vnd.ms-excel',
    'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    'image/png', 'image/jpeg',
    'video/mp4'
  ]
) on conflict (id) do nothing;

create policy "program materials: read" on storage.objects for select to authenticated using (
  bucket_id = 'program-materials'
  and (public.is_admin() or exists (select 1 from public.program_event_materials m where m.file_path = storage.objects.name))
);
create policy "program materials: admin insert" on storage.objects for insert to authenticated
  with check (bucket_id = 'program-materials' and public.is_admin());
create policy "program materials: admin update" on storage.objects for update to authenticated
  using (bucket_id = 'program-materials' and public.is_admin());
create policy "program materials: admin delete" on storage.objects for delete to authenticated
  using (bucket_id = 'program-materials' and public.is_admin());
