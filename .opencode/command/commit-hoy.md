---
description: Stages all modified files and creates a commit with the current date as the message.
agent: build
---
## Usage

```bash
opencode commit-hoy
```

Or from the opencode TUI, type `commit-hoy` in the command palette or press `ctrl+p` and search for the command.

## What it does

1. Runs `git add -A` to stage all modified and deleted files in the repository.
2. Runs `git commit -m "$(date +'%Y-%m-%d %H:%M:%S')"` to create a commit with the current date and time (format: `YYYY-MM-DD HH:MM:SS`).

## Implementation

This command executes the following bash snippet:

```bash
git add -A && git commit -m "$(date +'%Y-%m-%d %H:%M:%S')"
```

## Customization

To change the date format in the commit message, edit the `date` command in the implementation section:

- `%Y-%m-%d` → `2026-12-11` (date only)
- `%Y-%m-%d %H:%M:%S` → `2026-12-11 10:30:00` (date and time, default)
- `%x` → locale's appropriate date representation (e.g., `12/11/26`)

---

*Custom command created for the opencode repository at `/home/jpastor/dev/opencode`.*