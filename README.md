# My Weekly Planner

A zero-dependency, Markdown-based personal productivity system.  
Plan every day. Review every week. Track what matters.

---

## Quick Start

```bash
# Tell the planner which editor to use (add to your ~/.bashrc or ~/.zshrc)
export EDITOR=vim   # or: nano, code, subl, etc.

# Create today's plan files
python3 planner.py today

# Create this week's review file (run on Friday or Sunday)
python3 planner.py week-review

# Show help
python3 planner.py --help
```

Requires Python 3.6+ and no third-party packages.

---

## How It Works

`python3 planner.py today` does three things:
1. Creates `personal/YYYY/WNN/YYYY-MM-DD-Weekday.md` from the personal template
2. Creates `work/YYYY/WNN/YYYY-MM-DD-Weekday.md` from the work template
3. Opens each file in your `$EDITOR`

If a file already exists it is **never overwritten** — safe to run multiple times.

---

## Folder Structure

```
My-Weekly-Planner/
├── planner.py              Entry-point script (Python 3)
├── templates/
│   ├── daily-personal.md   Template for personal days
│   ├── daily-work.md       Template for work days
│   └── weekly-review.md    Template for weekly reviews
├── personal/               Committed to git (your personal plans)
│   └── YYYY/WNN/
│       ├── YYYY-MM-DD-Weekday.md
│       └── review-WNN.md
└── work/                   Git-IGNORED (stays private on your machine)
    └── YYYY/WNN/
        └── YYYY-MM-DD-Weekday.md
```

---

## Privacy Model

| Folder       | Git-tracked | What goes here                                   |
|--------------|-------------|--------------------------------------------------|
| `personal/`  | Yes         | Reflections, habits, personal goals              |
| `work/`      | No          | Employer-sensitive info, never leaves machine    |
| `templates/` | Yes         | Shared structure, no sensitive data              |

---

## Daily Personal Plan

Each day file has five sections:

1. **Top 3 Priorities** — the only three things that *must* get done
2. **Time Blocks** — 06:00–21:00 schedule (edit to match your routine)
3. **Task List** — Must Do / Should Do / Nice to Do
4. **Notes & Thoughts** — freeform capture
5. **End-of-Day Reflection** — what got done, blockers, energy rating, tomorrow's #1 task

## Daily Work Plan

Mirror of the personal plan but developer-shaped:

1. **Top 3 Priorities**
2. **Standup / Sync Notes** — Yesterday / Today / Blockers
3. **Time Blocks** — 09:00–17:30 with deep-work blocks and PR review slots
4. **Task List** — In Progress / Tickets / PR Reviews / Meetings
5. **Technical Notes** — architecture decisions, links, debugging notes
6. **End-of-Day Reflection**

## Weekly Review

Run every Sunday evening or Friday afternoon:

1. Wins this week
2. What didn't get done + root causes
3. Lessons learned
4. Goals for next week (personal + work)
5. Habit tracker table — exercise, deep work, reading, sleep, etc.
6. Energy & focus ratings per day
7. Free journal

---

## Template Tokens

Templates use these placeholders, replaced automatically by `planner.py`:

| Token            | Example value   |
|------------------|-----------------|
| `{{DATE}}`       | `2026-05-02`    |
| `{{WEEKDAY}}`    | `Saturday`      |
| `{{YEAR}}`       | `2026`          |
| `{{WEEK}}`       | `18`            |
| `{{WEEK_START}}` | `2026-04-27`    |
| `{{WEEK_END}}`   | `2026-05-03`    |

Edit templates freely — they're plain Markdown files.

---

## Tips for Maximum Productivity

- Run `python3 planner.py today` **before** checking email or Slack every morning.
- Fill **Top 3 Priorities** first — these three are the only things that *must* get done.
- Treat time blocks as commitments, not suggestions. Protect deep-work blocks ruthlessly.
- The end-of-day reflection takes 5 minutes and compounds massively over time.
- Run `python3 planner.py week-review` every Sunday evening.
- Commit your personal folder weekly:
  ```bash
  git add personal/ && git commit -m "plans: week WNN"
  ```

---

## Requirements

- Python 3.6+ (stdlib only — no pip install needed)
- Any text editor set as `$EDITOR`
