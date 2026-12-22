-- Runs the send-reminders Edge Function every minute.
-- Secrets live in Vault, not git. Before applying, create them once:
--   select vault.create_secret('<random>', 'reminders_cron_secret');
--   select vault.create_secret('<VAPID private key>', 'reminders_vapid_private');

create extension if not exists pg_cron;
create extension if not exists pg_net;

-- The Edge Function reads its Vault secrets through this, as service role only.
create function public.reminder_secret(secret_name text)
returns text
language sql
stable
security definer
set search_path = ''
as $$
  select decrypted_secret from vault.decrypted_secrets
  where name = secret_name and name in ('reminders_cron_secret', 'reminders_vapid_private');
$$;

revoke all on function public.reminder_secret(text) from public, anon, authenticated;
grant execute on function public.reminder_secret(text) to service_role;

select cron.schedule(
  'send-reminders',
  '* * * * *',
  $$
  select net.http_post(
    url     := 'https://epoyfkqchlwvbsrklork.supabase.co/functions/v1/send-reminders',
    headers := jsonb_build_object(
      'Content-Type', 'application/json',
      'x-cron-secret', (select decrypted_secret from vault.decrypted_secrets where name = 'reminders_cron_secret')
    ),
    body    := '{}'::jsonb
  );
  $$
);
