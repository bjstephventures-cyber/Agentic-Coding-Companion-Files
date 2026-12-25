# Credible Landing Page Project

This is a fictional, dependency-free static landing page used by Chapter 8.

## Purpose

Teach a controlled agentic build using an explicit brief, semantic HTML, responsive CSS, inspectable links, and deterministic acceptance checks.

## Run locally

```bash
cd assets/code_examples/project_landing_page
python3 -m http.server 8000 --bind 127.0.0.1
```

Open `http://127.0.0.1:8000/` in a browser. Stop the server with `Ctrl+C`.

## Run tests

```bash
python3 -m unittest discover -s tests -v
```

The tests verify structural requirements. They do not replace browser, accessibility, content, or design review.

## Cleanup

Stop the server with `Ctrl+C`. The project writes no files.

## Boundaries

- No analytics, form processing, tracking pixels, third-party scripts, or external fonts.
- The example company and claims are fictional.
- The email address is a placeholder and must be replaced before real use.
