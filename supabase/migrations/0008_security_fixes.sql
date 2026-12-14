-- Security fixes from the December 2026 audit.
-- Run once in the Supabase SQL editor, after 0001–0007.

-- 1. Only an admin sets a person's program.
--    Before this, anyone who signed up could type any program once and then
--    read that program's program-only posts. Now residents ask the site admin,
--    who sets it in Supabase (Table Editor → profiles → program), for example:
--      update public.profiles set program = 'MCW Otolaryngology'
--      where id = (select id from auth.users where email = 'resident@example.com');
create or replace function public.prevent_role_change()
returns trigger
language plpgsql
as $$
begin
  -- auth.uid() is null when run from the Supabase SQL editor.
  if auth.uid() is not null and not public.is_admin() then
    if new.role is distinct from old.role then
      raise exception 'Only an admin can change roles';
    end if;
    if new.program is distinct from old.program then
      raise exception 'Ask the site admin to set your program';
    end if;
  end if;
  return new;
end;
$$;

-- 2. Chapter files: PDFs only, 50 MB at most, enforced by storage itself
--    (the upload form already checks this, but the API did not).
update storage.buckets
set file_size_limit = 52428800,
    allowed_mime_types = array['application/pdf']
where id = 'chapter-files';

-- 3. Library images: readable only when the study they belong to is published
--    (admins still see everything). Before this, any signed-in user could
--    open an image from an unpublished study if they knew its file path.
drop policy if exists "library images: read" on storage.objects;
create policy "library images: read" on storage.objects for select to authenticated using (
  bucket_id = 'library-images'
  and (
    public.is_admin()
    or exists (
      select 1
      from public.radiology_images ri
      join public.radiology_studies s on s.id = ri.study_id
      where ri.storage_path = storage.objects.name
        and s.published
    )
  )
);
