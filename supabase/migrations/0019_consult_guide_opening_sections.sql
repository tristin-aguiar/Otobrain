-- Optional opening sections for the finalized consult guide format.
-- Existing guides keep empty arrays, so older entries stay valid.
-- Site search already scans every consult_guides column, so keywords and
-- abbreviation definitions become searchable as soon as these columns exist.
alter table public.consult_guides
  add column if not exists abbreviations            text[] not null default '{}',
  add column if not exists clinical_considerations  text[] not null default '{}';
