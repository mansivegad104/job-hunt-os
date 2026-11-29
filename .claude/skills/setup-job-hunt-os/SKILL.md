---
name: setup-job-hunt-os
description: One-time setup of Job Hunt OS for a new person. Creates their private approval board, stores their resume data on it, fills config/settings.md and schedules the daily run. Use when someone says "set up job hunt os", "set this up for me", or the board in config/settings.md isn't theirs.
---

# Set up Job Hunt OS for a new user

1. **Get the resumes.** Ask for 1–3 resume variants (e.g. Frontend / Backend), as uploads or Google Drive links.
   Read them in full.
2. **Build `resume_data.json`** in the format in the docstring of `scripts/resume_gen.py`. Copy every bullet
   verbatim; don't improve anything at this stage. Also write `profile.md`: target titles, seniority, years,
   hard skills, domains, 3–5 quantified standout proofs, education, past companies, location and work type.
3. **Ask for search preferences**: locations, titles, freelance scope, exclusions, and the daily time plus
   timezone. Fill `config/settings.md` from `examples/settings.example.md`.
4. **Publish the board.** Publish `board/index.html` as a new private Artifact with
   `capabilities: {"db": {}, "user": {}, "assets": {}}` and the files `resume_data.json` and `profile.md`.
   Put the board URL in `config/settings.md` as `BOARD_URL`.
   The resume data lives only on the private board, so never commit it to the repo.
5. **Commit and push** `config/settings.md` to the user's fork, only if they asked you to.
6. **Schedule the run.** Create a scheduled task that starts a fresh session each day at their time
   (`CRON_TZ=<tz> <min> <hour> * * *`). Its prompt: clone `https://github.com/<their-user>/job-hunt-os`, read
   `CLAUDE.md`, and run the `job-hunt-os` skill. Turn on push notifications if they want them.
7. **Run once now** to check that the board fills, then send them the board link.
