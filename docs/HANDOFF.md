# Otobrain handoff

State of the product on 29 December 2026, for anyone, human or assistant, picking up the work. Rules for making changes are in [AGENTS.md](../AGENTS.md).

## What it is

A private, login-only website for otolaryngology residents: a shared library (consult guides, pathology, basic science, radiology, curriculum), flashcards, a weekly post feed, a calendar, and a journal. Tristin starts residency in July 2027 and is the only user today.

The next large piece is the **AI Intern**, a voice-first case coach inside Otobrain (see the end of this file). None of it is built yet.

## Where things live

| Piece | Where |
|---|---|
| Code | `tristin-aguiar/otobrain` on GitHub (public) |
| Hosting | Vercel project `otobrain`. Merging to `main` deploys to https://otobrain.vercel.app |
| Database, logins, files | Supabase project `epoyfkqchlwvbsrklork` |
| Reminders | Supabase Edge Function `send-reminders`, run every minute by `pg_cron` |

Stack: Next.js 15 (App Router), React 19, TypeScript, plain CSS in `src/app/globals.css`, Supabase.

## Running it locally

Create `.env.local` (git ignores it) with two values from Supabase, under Project Settings > API Keys:

```
NEXT_PUBLIC_SUPABASE_URL=https://epoyfkqchlwvbsrklork.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=<publishable key>
```

A local copy talks to the live database, so anything saved there is real. Every page except login needs an account.

Reminder secrets are separate: the cron secret and push private key are in Supabase Vault, and `RESEND_API_KEY` and `REMINDER_FROM` are Edge Function secrets. The site itself needs none of them.

## Map of the code

| Path | What it holds |
|---|---|
| `src/app/(site)/` | Main pages. `[section]` serves pathology, consult guides, radiology and basic science |
| `src/app/(journal)/` | My Journal, in its own route group so saved items show up without a reload |
| `src/lib/*-actions.ts` | Server actions: every write goes through these |
| `src/lib/library.ts` | Section definitions and templates for the library |
| `src/lib/supabase/` | Database clients. They act as the signed-in user, so row-level security applies |
| `src/middleware.ts` | Sends signed-out visitors to login |
| `src/workers/transcribe.worker.ts` | Voice to text on the user's own device (Whisper). Audio goes to no speech service |
| `supabase/migrations/` | Full database history, `0001` to `0020`. `0001` to `0019` are applied to the live database. `0020` is not applied until Tristin approves it; reminders do not send without it |
| `supabase/functions/send-reminders/` | Email and phone reminders |
| `content/` | Source files that build the library content |

Supabase's own migration list starts at `0008`, because `0001` to `0007` were run by hand. They are applied; do not run them again.

## What is live

| Feature | Notes |
|---|---|
| Library, search, curriculum | Search uses the `search_site` database function |
| Home | Week in review and a small expandable calendar |
| Calendar | Private entries (cases, to-dos, notes, dates), agenda view, quick add, reminders, private link for phone calendars |
| Program events | Admins share didactics and materials with everyone |
| Flashcards | `/study`, spaced repetition with FSRS, Anki export |
| My Journal | Admin only. Plan, reflections with voice, fitness and book logs |

## Content

| Section | In the database | Published |
|---|---|---|
| Consult guides | 90 | 6 |
| Pathology | 45 | 0 |
| Basic science | 10 | 0 |
| Flashcards | 552 | 0 |
| Curriculum chapters | 453 | n/a |
| Radiology | 0 | 0 |

The database is the source of truth. The consult guides exist only there, not in this repo.

Consult guides keep the same 12 sections. A newer guide may also start with **Abbreviations and keywords** (collapsed on the page) and **Clinical considerations at a glance**. In-text citations use the pathology style `[1]`, `[1][2]`, and jump to the numbered Key references list. Search already reads every consult-guide column, so the new abbreviation and keyword text is searchable once migration `0019` is applied. Guides written in the older format still import and display.

Pathology entries follow an 11-section format that Tristin approved, using `content/larynx-pilot/v2/uvfp.json` as the model. Source files by area:

| Area | Where the source files are |
|---|---|
| Larynx | `main`, in `content/larynx-pilot/` |
| Ear, head and neck, thyroid | Pull request 14, not merged |
| Nose and sinuses | Branch `claude/project-thread-rnylb5`, no pull request |

Do not delete those branches until their files are on `main`.

## Unfinished and known problems

- All 45 pathology entries, 10 basic science topics and 552 cards are waiting for Tristin's review.
- Opening a consult guide in the editor and saving it used to collapse each formatted section into one comma-joined line (the page then showed `.,- ` between bullets). That save path is fixed. A guide that was already saved that way stays collapsed until its original Markdown is imported again with Update, or the line breaks are restored in the editor. Do not change live guide rows without Tristin's approval.
- The peritonsillar, retropharyngeal and parapharyngeal abscess guides are unpublished and tagged Routine. The urgency needs a clinical decision from Tristin.
- Some cancer staging tables and three BPPV guideline numbers still need checking against the original sources.
- Basic science topics still use the older, shorter format.
- Vercel preview sites have crashed at startup, probably because the two Supabase variables are not set for the Preview environment. Production is fine.
- Calendar and journal reminders have not been sending, because the job had no access to its tables. `0020` plus a redeploy of `send-reminders` fixes it.
- Reminder emails need a Resend account and a verified domain. Phone notifications do not.
- Recording and voice to text have not been confirmed on a real iPhone.
- Calendar occasionally shows a saved item only after a reload. The journal avoids this by not sharing `(site)/loading.tsx`.

## Decisions already made

- Shared content is edited by admins only; everything personal is private to its owner.
- Verification for now is Tristin plus automated source checks. Faculty review comes later.
- Journal recaps are built from logged data, without AI.
- The Intern lives inside Otobrain, by invitation only, and only Tristin grants access.
- Supabase holds the Intern's data. It tracks cases only, de-identified, using ACGME Case Log fields.
- Residents rate themselves on autonomy, performance and complexity. Attendings do not rate.

## The AI Intern

Three loops: a spoken briefing before a case, a spoken debrief after it, and past lessons brought back before the next similar case. Target: running by 1 July 2027.

Planned order: access table and typed case log in January, a connector so an assistant can read and save Otobrain data in February, debriefs and lessons in March, briefings in April, weekly review and a security audit in May, rehearsal in June.

The biggest unknown is voice in the car. The plan assumed Claude's voice mode with a custom connector, but as of 21 December that did not work on iPhone. Whichever assistant is used, test it in a car before building on it.

Tristin holds the full specification, roadmap and research privately and can share them.
