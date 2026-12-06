# Deployment and launch

## Hosting platforms (all must use HTTPS)
- InfinityFree free hosting, free subdomain `26b031327.freedev.app`, files uploaded with the InfinityFree File Manager (Upload & Unzip into `htdocs`).
- GitHub (public repository) https://github.com/sakenaikhanym/tsis01-26B031327

## Public URL
https://26b031327.freedev.app

## Release tag
`v1.0`. The full 40-character commit SHA of the tag (`git rev-parse v1.0`) is entered in the submission form; it cannot be written inside the files of the commit it identifies.

## Launch date
2026-12-06

## Screenshots
- `docs/evidence/deploy_desktop_kk.png`, `deploy_desktop_en.png`, `deploy_desktop_ru_education.png`, `deploy_desktop_ru_projects.png` (desktop, three languages)
- `docs/evidence/deploy_mobile_ru.png` (iPhone)
- `docs/evidence/infinityfree_htdocs.png` (files in htdocs)
- `docs/evidence/github_two_commits.png` (repository)

## Checks on hosted site
All three languages, navigation, links, assets and mobile layout were checked on the hosted site (see T-01..T-14 in `docs/tests.csv`).

## Hosting limitations
- Creating the hosting account first failed with a DNS error from InfinityFree and worked after retrying.
- Free hosting may be briefly unreachable; the browser can show an old cached version after an upload (clear site data or use a private window).
- The site relies on JavaScript for Kazakh and Russian text.
