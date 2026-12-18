-- Site-wide search for the search bar.
-- Runs as the signed-in user (security invoker), so the row-level security
-- rules decide what each person can find: residents only see published
-- library entries and posts they are allowed to read.
-- Entry text is matched on field values only, not field names, so a search
-- for "workup" or "flags" doesn't match every guide.

create or replace function public.search_site(q text)
returns table (kind text, slug text, title text, detail text, rank int)
language sql
stable
security invoker
set search_path = ''
as $$
  with term as (select '%' || replace(replace(replace(trim(q), '\', '\\'), '%', '\%'), '_', '\_') || '%' as t)
  select * from (
    select 'consult-guides'::text, g.slug, g.title, g.urgency::text,
           case when g.title ilike (select t from term) then 0 else 2 end
      from public.consult_guides g
     where g.title ilike (select t from term) or (select string_agg(v.value::text, ' ') from jsonb_each(to_jsonb(g)) v) ilike (select t from term)
    union all
    select 'pathology', p.slug, p.name, p.subspecialty::text,
           case when p.name ilike (select t from term) then 0 else 2 end
      from public.pathology_entries p
     where p.name ilike (select t from term) or (select string_agg(v.value::text, ' ') from jsonb_each(to_jsonb(p)) v) ilike (select t from term)
    union all
    select 'radiology', r.slug, r.name, r.modality::text,
           case when r.name ilike (select t from term) then 0 else 2 end
      from public.radiology_studies r
     where r.name ilike (select t from term) or (select string_agg(v.value::text, ' ') from jsonb_each(to_jsonb(r)) v) ilike (select t from term)
    union all
    select 'basic-science', b.slug, b.name, b.discipline::text,
           case when b.name ilike (select t from term) then 0 else 2 end
      from public.basic_science_topics b
     where b.name ilike (select t from term) or (select string_agg(v.value::text, ' ') from jsonb_each(to_jsonb(b)) v) ilike (select t from term)
    union all
    select 'curriculum', c.textbook_id::text || '-' || c.id::text, c.title, tb.short_name || ' ch. ' || c.number, 1
      from public.chapters c join public.textbooks tb on tb.id = c.textbook_id
     where c.title ilike (select t from term)
    union all
    select 'this-week', po.slug, po.title, po.category::text,
           case when po.title ilike (select t from term) then 1 else 3 end
      from public.posts po
     where po.status = 'published'
       and (po.title ilike (select t from term) or po.body ilike (select t from term))
  ) hits (kind, slug, title, detail, rank)
  where length(trim(q)) >= 2
  order by rank, title
  limit 60;
$$;

revoke execute on function public.search_site(text) from public, anon;
grant execute on function public.search_site(text) to authenticated;

-- Fix a misspelled web address.
update public.consult_guides set slug = 'peritonsillar-abscess' where slug = 'peritonsillar-abcess';
