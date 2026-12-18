-- Sources, verification and flashcards for the shared library.
--
-- 1. Pathology and basic science entries get a numbered source list, a
--    verification report (one row per cited line, from the source check) and
--    a verification level shown to readers.
-- 2. Flashcards (cloze, basic and image occlusion) belong to one library entry.
--    Every card starts as a draft; only the admin can publish it, one by one.
-- 3. Each user's review schedule (FSRS) and review history are private to them.
-- 4. Anyone signed in can flag a card as wrong; only admins read flags.

-- ---------- Sources and verification on entries ------------------------

alter table public.pathology_entries
  add column sources        jsonb not null default '[]' check (jsonb_typeof(sources) = 'array'),      -- [{n, label, url, kind}]
  add column further_reading jsonb not null default '[]' check (jsonb_typeof(further_reading) = 'array'), -- chapter ids, not used to verify
  add column verification   jsonb not null default '{}' check (jsonb_typeof(verification) = 'object'), -- {checked_at, method, lines: [{where, text, status, source, evidence}]}
  add column verified_level text  not null default 'none' check (verified_level in ('none', 'author', 'faculty')),
  add column review_due     date;

alter table public.basic_science_topics
  add column sources        jsonb not null default '[]' check (jsonb_typeof(sources) = 'array'),
  add column further_reading jsonb not null default '[]' check (jsonb_typeof(further_reading) = 'array'),
  add column verification   jsonb not null default '{}' check (jsonb_typeof(verification) = 'object'),
  add column verified_level text  not null default 'none' check (verified_level in ('none', 'author', 'faculty')),
  add column review_due     date;

-- ---------- Flashcards --------------------------------------------------

create table public.flashcards (
  id           bigint generated always as identity primary key,
  key          text not null unique,                    -- stable id used by imports and Anki exports
  item_type    text not null check (item_type in ('pathology', 'basic_science')),
  item_id      int  not null,
  kind         text not null check (kind in ('cloze', 'basic', 'occlusion')),
  front        text not null default '' check (char_length(front) <= 2000),  -- cloze text uses {{c1::answer}}
  back         text not null default '' check (char_length(back) <= 2000),
  extra        text not null default '' check (char_length(extra) <= 2000),
  occlusion    jsonb,                                   -- {figure, target, masks: [region ids]}
  source_line  text,                                    -- the entry line this card was written from
  tags         text[] not null default '{}',
  published    boolean not null default false,
  sort         int not null default 0,
  created_at   timestamptz not null default now(),
  updated_at   timestamptz not null default now()
);

create index flashcards_item on public.flashcards (item_type, item_id);

create trigger flashcards_touch before update on public.flashcards
  for each row execute function public.touch_updated_at();

alter table public.flashcards enable row level security;

create policy "flashcards: read published" on public.flashcards
  for select to authenticated using (published or (select public.is_admin()));
create policy "flashcards: admin writes" on public.flashcards
  for all to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));

revoke all on public.flashcards from anon;
grant select, insert, update, delete on public.flashcards to authenticated;

-- ---------- Review state (FSRS), one row per user, card and cloze number ----

create table public.card_states (
  user_id         uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  card_id         bigint not null references public.flashcards (id) on delete cascade,
  ord             smallint not null default 1,          -- cloze number; 1 for basic and occlusion cards
  due             timestamptz not null,
  stability       double precision not null default 0,
  difficulty      double precision not null default 0,
  elapsed_days    int not null default 0,
  scheduled_days  int not null default 0,
  learning_steps  int not null default 0,
  reps            int not null default 0,
  lapses          int not null default 0,
  state           smallint not null default 0,          -- 0 new, 1 learning, 2 review, 3 relearning
  last_review     timestamptz,
  suspended       boolean not null default false,
  primary key (user_id, card_id, ord)
);

create index card_states_due on public.card_states (user_id, due);

create table public.card_reviews (
  id           bigint generated always as identity primary key,
  user_id      uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  card_id      bigint not null references public.flashcards (id) on delete cascade,
  ord          smallint not null default 1,
  rating       smallint not null check (rating between 1 and 4),   -- 1 again, 2 hard, 3 good, 4 easy
  state        smallint not null,
  elapsed_days int not null default 0,
  scheduled_days int not null default 0,
  duration_ms  int,
  reviewed_at  timestamptz not null default now()
);

create index card_reviews_user on public.card_reviews (user_id, reviewed_at);

create table public.study_settings (
  user_id        uuid primary key default auth.uid() references public.profiles (id) on delete cascade,
  new_per_day    int not null default 20 check (new_per_day between 0 and 200),
  max_reviews    int not null default 200 check (max_reviews between 10 and 2000),
  retention      numeric(3,2) not null default 0.90 check (retention between 0.70 and 0.97),
  updated_at     timestamptz not null default now()
);

alter table public.card_states   enable row level security;
alter table public.card_reviews  enable row level security;
alter table public.study_settings enable row level security;

create policy "card states: owner only" on public.card_states
  for all to authenticated using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy "card reviews: owner only" on public.card_reviews
  for all to authenticated using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy "study settings: owner only" on public.study_settings
  for all to authenticated using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

revoke all on public.card_states, public.card_reviews, public.study_settings from anon;
grant select, insert, update, delete on public.card_states, public.card_reviews, public.study_settings to authenticated;

-- ---------- Error reports on cards ---------------------------------------

create table public.card_flags (
  id          bigint generated always as identity primary key,
  card_id     bigint not null references public.flashcards (id) on delete cascade,
  user_id     uuid not null default auth.uid() references public.profiles (id) on delete cascade,
  note        text not null check (char_length(note) between 1 and 1000),
  resolved    boolean not null default false,
  created_at  timestamptz not null default now()
);

alter table public.card_flags enable row level security;

create policy "card flags: report" on public.card_flags
  for insert to authenticated with check (user_id = (select auth.uid()));
create policy "card flags: read own or admin" on public.card_flags
  for select to authenticated using (user_id = (select auth.uid()) or (select public.is_admin()));
create policy "card flags: admin resolves" on public.card_flags
  for update to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));

revoke all on public.card_flags from anon;
grant select, insert, update on public.card_flags to authenticated;
