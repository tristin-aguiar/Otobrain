-- Runs the send-reminders Edge Function every minute.
-- Before applying: deploy the function, set its CRON_SECRET secret, and store
-- the same value in Vault (not in git):
--   select vault.create_secret('<secret>', 'reminders_cron_secret');

create extension if not exists pg_cron;
create extension if not exists pg_net;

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
