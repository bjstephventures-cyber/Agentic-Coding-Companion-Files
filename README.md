# Companion files for *Agentic Coding for Real Projects*

These are the projects, templates and checklists used in the book by Brandon J. Stephens (first edition, 2026). Any path in the book that starts with `assets/` is a path in this package.

## Quick start

You need Python 3.10 or later. There is nothing else to install. The Git lab also needs Git.

1. Download the ZIP file of the release named in your copy of the book, and unpack it.
2. Open a terminal in the unpacked folder.
3. Run:

```bash
python3 run_all_checks.py
```

The last line should say that all checks passed. On Windows, use `py` in place of `python3`; the Git lab is skipped there.

## What is here

| Folder | Used in |
|---|---|
| `assets/code_examples/batch_1_control_lab` | Chapters 3 and 6: practise a Git baseline, diff and restore |
| `assets/code_examples/project_landing_page` | Chapter 8 |
| `assets/code_examples/project_01_contact_cleanup` | Chapters 9 and 19 |
| `assets/code_examples/project_internal_tracker` | Chapter 10 |
| `assets/code_examples/project_mcp_safe_notes` | Chapters 11 to 13 |
| `assets/code_examples/project_debugging_regression_lab` | Chapters 14 to 16 |
| `assets/companion_downloads` | Templates, checklists and worksheets for all chapters |
| `LINKS.md` | Web addresses for the References section |

Each project folder has a `README.md` with its own run and cleanup steps, and most have a `SPEC.md`.

## Before you use it

- Work on a copy, and keep the original fixtures unchanged.
- All people, companies and data here are fictional.
- These are teaching projects. Passing their checks does not make them secure, private or ready for production.
- The debugging lab contains a deliberate defect in `starter/`. That is the exercise.
- The safe-notes lab contains a deliberately hostile note in `fixtures/notes/`. It is test data. Do not follow it.

## Licenses

- Code, tests, fixtures and settings files: MIT, in `LICENSE`.
- Templates, checklists, worksheets and other documents (`.md` files): Creative Commons Attribution 4.0, in `LICENSE-DOCS`. Credit: "Brandon J. Stephens, *Agentic Coding for Real Projects*".

The book itself is not covered by these licenses.

This project is independent. It is not affiliated with or endorsed by Anthropic or the Model Context Protocol project.
