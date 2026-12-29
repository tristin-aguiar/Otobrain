-- The send-reminders Edge Function runs as service_role, which newer Supabase
-- projects do not grant table access to. Without this, every calendar and
-- journal reminder fails with "permission denied". Only what the job uses.
grant select, update on public.calendar_items     to service_role;
grant select         on public.calendar_settings  to service_role;
grant select, delete on public.push_subscriptions to service_role;
