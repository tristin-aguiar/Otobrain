# Working on Otobrain

Rules for every coding assistant on this repo. Claude Code reads them through `CLAUDE.md`; Grok Build reads this file directly. Read [docs/HANDOFF.md](docs/HANDOFF.md) before your first change: it covers how the product fits together, what is live and what is unfinished.

Tristin owns Otobrain, is its only admin, and does not write code. Explain changes in plain language.

## Commands

```
npm ci
npm run dev      # needs .env.local, see docs/HANDOFF.md
npx tsc --noEmit
npm run lint
npm run build
```

There are no automated tests and no CI beyond Vercel's build. Run the type check, lint and build before opening a pull request.

## Rules

- **Merging to `main` publishes the live site.** Never push to `main`. Open a pull request, and merge only when Tristin says so.
- **The database is live and there is only one.** Never apply a migration, or change or delete data, without Tristin's approval for that change.
- **This repo is public.** Never commit keys, exported user data, journal or calendar contents, or business plans.
- **No patient identifiers anywhere**: not in code, content, sample data, screenshots or commit messages.
- **Clinical content stays a draft** (`published = false`) until Tristin publishes it. Never publish an entry, guide or flashcard. Cite real sources only, and mark a line that needs checking instead of guessing.
- Row-level security is the only thing separating one user's private data from another's. Every new table needs it enabled, with policies, in the same migration.

## Sharing the repo between assistants

- Start each branch from the latest `main`, named `claude/<topic>` or `grok/<topic>`. Do not push to the other assistant's branches.
- One task, one assistant. Before starting, check open pull requests and issues for overlap, and open an issue or a draft pull request to claim the work.
- Only one open pull request at a time may add a migration. Take the next free number after checking `main` and open pull requests.
- Never edit a migration that is already on `main`. Add a new one.
- When a change alters how the product works, what is live or what is unfinished, update `docs/HANDOFF.md` in the same pull request. It is the shared memory between assistants, since neither can see the other's chats.
