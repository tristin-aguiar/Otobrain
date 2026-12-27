# Otobrain

An otolaryngology residency site: a shared learning library (curriculum, pathology, consult guides, radiology, basic science), a weekly post feed (This week in Otolaryngology) and private tools: calendar, flashcards and a journal.

- **Setup:** see [SETUP.md](SETUP.md)
- **Current state:** see [docs/HANDOFF.md](docs/HANDOFF.md)
- **Working on the code with an AI assistant:** see [AGENTS.md](AGENTS.md)
- **Stack:** Next.js (App Router) on Vercel, Supabase for the database, logins and file storage
- **Database:** `supabase/migrations/`, run in order in the Supabase SQL editor
- **Security:** row-level security in the database keeps each user's notes, progress and files private; only admins can edit shared content

## Version 1
- Login, night mode, account page (name, program, PGY)
- Curriculum: three textbooks, chapter import, per-chapter status, scheduled date, pre-reading checklist, private PDF upload, reading notes, progress per book
- Pathology, consult guides, radiology, basic science: grouped by anatomical subsite (consult guides by urgency), filters, admin editor with templates, drafts, private notes
- This week in Otolaryngology: categories, pinned post, program-only posts, scheduled publishing, private notes

## Added since
Search, calendar with reminders, shared program events, flashcards with Anki export, and a private journal.

## Planned
The AI Intern (case log, briefings and debriefs), research tracker, radiology image uploads.

Rule for all content: no patient identifiers.
