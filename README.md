# Job Hunt OS: daily jobs and freelance gigs, approved from your phone

Every morning a Claude Code cloud session:

1. finds **fresh full-time roles** and **freelance/contract projects** that fit your resumes,
2. scores each one honestly (title/level, skills, domain, logistics; anything under 0.55 is hidden),
3. writes a **tailored one-page PDF resume** for each (it rewords and reorders your real experience; it never makes anything up),
4. drafts a **150–200 character LinkedIn note** (jobs) or a **proposal** (freelance),
5. puts everything on your **private approval board**, where you tap **Approve / Ask for changes / Reject**.

Nothing is ever applied to or sent for you. The last step is always yours.

Built by [Yash Daga](https://github.com/yashdaga03) with Claude Code.

## How it works

```
scheduled task (daily, your time)
  └─ fresh cloud session clones this repo → runs the job-hunt-os skill
       ├─ reads config/settings.md + your private board (resume data, profile)
       ├─ handles yesterday's "Ask for changes" first
       ├─ searches jobs + freelance → scores → tailors → renders PDFs
       └─ writes new cards to your board  ──►  you approve on your phone
```

| Piece | Where |
|---|---|
| Pipeline instructions | `.claude/skills/job-hunt-os/SKILL.md` |
| One-time setup | `.claude/skills/setup-job-hunt-os/SKILL.md` |
| Your search criteria | `config/settings.md` |
| Resume → PDF | `scripts/resume_gen.py`, `scripts/resume_pdf.js` |
| Approval board UI | `board/index.html` (published as a private claude.ai Artifact) |
| Your resume data | **on your private board only**, never in this repo |

## Use it yourself

1. Fork this repo.
2. Open [claude.ai/code](https://claude.ai/code) (web or the Claude app on your phone), start a session on your fork.
3. Say **"set up job hunt os"** and attach your resumes. Claude builds your private board, fills
   `config/settings.md`, and schedules the daily run at the time you choose.
4. Each morning: open the board from the notification, then approve, request changes, or reject.

Run it any time from your phone: open a session on the repo and say **"run the job hunt"**.

## Notes

- Without extra connectors it searches with web search, so scores may be based on search snippets
  (each card says so). Connecting **Apify** in claude.ai connectors enables a LinkedIn
  24-hour feed and better contact discovery (about $0.30–0.50 per run).
- The board is private to you. Sharing this repo shares the engine, not your data.
