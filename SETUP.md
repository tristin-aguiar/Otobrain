# Putting Otobrain online

About 30 minutes, no coding. You will use three free accounts: GitHub (already done), Supabase (database, logins, file storage) and Vercel (hosting).

Never paste passwords or keys into a chat. They go only into the Supabase and Vercel websites.

## 1. Create the database (Supabase)

1. Go to https://supabase.com and sign up (signing in with GitHub is easiest).
2. Click **New project**. Name it `otobrain`, create a strong database password and save it in your password manager, pick the region closest to you, and create the project. It takes a minute or two.
3. In the left menu open **SQL Editor** → **New query**.
4. Open `supabase/migrations/0001_v1_schema.sql` in this repository on GitHub, click **Copy raw file**, paste it into the editor and click **Run**. It should say "Success. No rows returned".
5. Click **New query** again and do the same with `supabase/migrations/0002_program_lock_and_authors.sql`.
6. Do the same once more with `supabase/migrations/0003_grant_signed_in_access.sql`. Newer Supabase projects need this so signed-in users can reach the tables.
   Then run the remaining files in order the same way, `0004` through `0020`. `0008_security_fixes.sql` makes programs admin-set, limits chapter uploads to PDFs under 50 MB, and hides images from unpublished radiology studies; `0009_function_hardening.sql` tidies up database function permissions; `0010_resources.sql` adds the Resources tab; `0011_site_search.sql` adds the search bar. `0012` to `0016` add the calendar, program events and flashcards; `0017_schedule_reminders.sql` needs two Vault secrets first (see the note at the top of the file) and contains this project's own Supabase address, which a new project must change; `0018_journal.sql` adds My Journal; `0019_consult_guide_opening_sections.sql` adds optional Abbreviations and Clinical considerations columns on consult guides; `0020_reminder_job_access.sql` lets the reminder job read the calendar.
7. Open **Project Settings** → **API** (may be called **API Keys** or **Data API**). Keep this tab open: you need the **Project URL** and the **anon public** key (newer projects may call it the **publishable** key).

## 2. Put the site online (Vercel)

1. Go to https://vercel.com and sign up with GitHub.
2. Click **Add New…** → **Project**, find **Otobrain**, click **Import**.
3. Open **Environment Variables** and add two:
   - `NEXT_PUBLIC_SUPABASE_URL` = the Project URL from Supabase
   - `NEXT_PUBLIC_SUPABASE_ANON_KEY` = the anon (publishable) key from Supabase
4. Click **Deploy**. When it finishes, copy your site address (something like `https://otobrain-xxxx.vercel.app`).

## 3. Connect logins to your site address

Back in Supabase, open **Authentication** → **URL Configuration**:

- **Site URL**: your Vercel address
- **Redirect URLs**: add your Vercel address followed by `/auth/confirm`, e.g. `https://otobrain-xxxx.vercel.app/auth/confirm`

Save.

## 4. Create your account and make yourself admin

1. Open your site, click **Create an account**, and sign up.
2. Click the link in the confirmation email, then sign in.
3. In Supabase **SQL Editor**, run this once with your email:

   ```sql
   update public.profiles set role = 'admin'
   where id = (select id from auth.users where email = 'you@example.com');
   ```

4. Reload the site. You will see **+ New** buttons on every library page and **Import chapters** on the curriculum.

## 5. Optional, later

- **Your own domain**: in Vercel open the project → **Settings** → **Domains**. Then update the two Supabase URLs from step 3.
- **Email for other users**: Supabase's built-in email is limited to a few messages per hour, which is fine for you alone. Before inviting others, set up a sending service under **Authentication** → **Emails** → **SMTP settings**.
- **Backups**: check what your Supabase plan includes before other people rely on the site.

## Adding content

- **Curriculum** → **Import chapters**: pick a book, paste the table of contents one chapter per line as `number | title | subspecialty | subsite`, and import.
- **Pathology, Consult guides, Radiology, Basic science** → **+ New**: each form starts with the section template. Start each section with `##` and put one point per line. Tick **Published** when an entry is ready for others to see; until then it is a draft only you can see.
- **This week in Otolaryngology** → **+ New post**: choose a category, who can see it, and optionally a publish time.

Never enter patient names, record numbers, dates of birth or other identifiers anywhere on the site.
