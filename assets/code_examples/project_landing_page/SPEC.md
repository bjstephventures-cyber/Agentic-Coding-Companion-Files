# Project Specification — Credible Landing Page

## User

A small operations consultancy needs a clear one-page site that explains the offer and provides one contact path.

## Outcome

A static page that can be served locally, navigated by keyboard, inspected without build tools, and reviewed against deterministic acceptance criteria.

## Required

- One descriptive page title and one H1.
- Header, navigation, main content, at least three sections, and footer.
- Skip link and visible keyboard focus styles.
- Responsive viewport metadata and one CSS media query.
- Internal navigation links that resolve to existing section IDs.
- One clearly labeled contact link.
- No external scripts, packages, fonts, trackers, or remote assets.
- A visible note that the business is fictional.

## Excluded

- Backend form handling.
- User accounts or payments.
- Analytics or advertising pixels.
- Claims of guaranteed results.
- Deployment to a public host.

## Acceptance

1. `python3 -m unittest discover -s tests -v` passes.
2. `python3 -m http.server 8000 --bind 127.0.0.1` serves `index.html` with HTTP 200.
3. A human reviews mobile and desktop layout, keyboard navigation, copy accuracy, and contact details before publication.
