-- Resources: textbook chapters, podcasts, didactics, guest lectures,
-- resident-led slide decks, articles and videos, shared by every user.
-- One resource can be attached to many library items (a pathology entry,
-- a consult guide, a basic science topic, a radiology study), so a podcast
-- on epistaxis can sit on both the pathology entry and the consult guide,
-- and each page shows where else it is used.
-- Run once in the Supabase SQL editor, after 0001–0009.

create table public.resources (
  id           serial primary key,
  kind         text not null check (kind in ('textbook', 'podcast', 'didactic', 'guest_lecture', 'resident_slides', 'article', 'video', 'other')),
  title        text not null,
  url          text check (url is null or url ~* '^https?://'),
  source       text,                         -- podcast name, speaker, presenter, journal
  description  text,
  chapter_id   int references public.chapters (id) on delete cascade,  -- for textbook chapters
  created_by   uuid references public.profiles (id),
  created_at   timestamptz not null default now(),
  updated_at   timestamptz not null default now()
);

create table public.resource_links (
  resource_id  int not null references public.resources (id) on delete cascade,
  item_type    text not null check (item_type in ('pathology', 'consult_guide', 'radiology', 'basic_science')),
  item_id      int not null,
  created_at   timestamptz not null default now(),
  primary key (resource_id, item_type, item_id)
);

create index resource_links_item on public.resource_links (item_type, item_id);
create index resources_chapter on public.resources (chapter_id);

create trigger touch_resources before update on public.resources
  for each row execute function public.touch_updated_at();

alter table public.resources      enable row level security;
alter table public.resource_links enable row level security;

create policy "resources: read"  on public.resources      for select to authenticated using (true);
create policy "resources: admin" on public.resources      for all    to authenticated using (public.is_admin()) with check (public.is_admin());
create policy "resource links: read"  on public.resource_links for select to authenticated using (true);
create policy "resource links: admin" on public.resource_links for all    to authenticated using (public.is_admin()) with check (public.is_admin());

grant select, insert, update, delete on public.resources, public.resource_links to authenticated;
grant usage, select on sequence public.resources_id_seq to authenticated;
