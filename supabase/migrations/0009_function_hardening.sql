-- Tidy-up from Supabase's security checker (December 2026). Nothing here
-- changes what any user can see or do.

-- The sign-up trigger function should only ever run as a trigger, never be
-- called directly through the API. Triggers still fire without this grant.
revoke execute on function public.handle_new_user() from public, anon, authenticated;

-- is_admin() is used by the row-level security rules, so signed-in users
-- keep access; signed-out visitors don't need it.
revoke execute on function public.is_admin() from public, anon;
grant execute on function public.is_admin() to authenticated;

-- Pin the search path so these functions can't be pointed at look-alike
-- objects. Both only use fully qualified names or built-ins.
alter function public.prevent_role_change() set search_path = '';
alter function public.touch_updated_at() set search_path = '';
