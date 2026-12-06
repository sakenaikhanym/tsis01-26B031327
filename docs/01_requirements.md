# Requirements baseline

Full list with IDs: `docs/requirements.csv` (9 FR, 7 NFR, 7 US, 8 AC).

## Target audience
Classmates and teachers at KBTU, recruiters, and Kazakh-, Russian- and English-speaking visitors.

## User goals
Quickly learn who the owner is, what they study, what they have done and how to reach them, in the visitor's own language.

## Scope
One responsive static page with eight sections (intro, education, subjects, activities, projects, plans, contact, privacy), three languages (kk, ru, en), hosted on InfinityFree over HTTPS.

## Constraints
Free hosting and free `*.freedev.app` subdomain only; no purchases; individual work; deadline 2026-12-06 23:59 (UTC+5); static files only (no server code, no login).

## Risks
- Time: short schedule. Mitigation: static site, one dictionary for all texts.
- Mistranslation, especially Kazakh. Mitigation: self-review and review by a second person.
- Oversharing personal data. Mitigation: classification in `02_content_privacy.md`.
- Hosting outage or unreachable IPs on InfinityFree. Mitigation: keep a local backup and the repository copy.

## Exclusions
No authentication, no backend, no contact form storing data, no analytics, no private photos.

## Backlog and iterations
- Iteration 1: FR-01..FR-05, FR-08, NFR-01..NFR-05, US-01..US-05 (core site, language switching, privacy).
- Iteration 2: FR-06, FR-07, FR-09, NFR-06, NFR-07, US-06, US-07 (projects, plans, persistence, polish).
- What changed after each supervision checkpoint: see `08_checkpoints.md` (to be filled only with what really happened).
