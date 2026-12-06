# Agent instructions

## Scope
Static trilingual personal website for Aikhanym Saken (KBTU). Files live in `src/`. No backend, no authentication, no analytics, no third-party scripts, fonts or images.

## Commands
- Serve locally: `cd src && python3 -m http.server 8000`
- Check placeholders: `sh tools/check_placeholders.sh`
- Tag release: `git tag v1.0 && git push origin v1.0`; SHA: `git rev-parse v1.0`

## Conventions
- Semantic HTML; text lives in `src/js/i18n.js`, never hard-coded in `index.html` except English fallback.
- Keys must be identical in `kk`, `ru`, `en`.
- Required markers: `data-testid="lang-kk|lang-ru|lang-en"`, `data-testid="menu"`, `data-section` for intro, education, subjects, activities, projects, plans, contact, privacy.
- Every image has alt text; UTF-8; all URLs HTTPS; no horizontal scroll at 375 px.
- Never invent facts about the author; unknown details stay as placeholders until the author supplies them.

## Acceptance criteria
See `docs/requirements.csv` (AC-01..AC-08) and `docs/tests.csv`.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
