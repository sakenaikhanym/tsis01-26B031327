# Design

## Sitemap and wireframes
`docs/diagrams/sitemap.mmd`, `docs/diagrams/wireframes.md` (desktop and mobile).

## UML diagrams
- Use case: `docs/diagrams/usecase.mmd`
- Sequence (language switch): `docs/diagrams/sequence_language.mmd`
- Component: `docs/diagrams/components.mmd`

## Architecture and page structure
Static single page: `index.html` (structure and `data-section` blocks), `css/style.css` (responsive layout, dark mode), `js/i18n.js` (kk/ru/en dictionaries), `js/app.js` (language switching, mobile menu). No build step, no server code.

## Navigation
Anchor links in a sticky header. On screens up to 640 px the links collapse into a menu button (`data-testid="menu"`); language buttons stay visible.

## Language switching
Buttons `lang-kk`, `lang-ru`, `lang-en` call `apply(lang)`, which sets `<html lang>`, `<title>`, meta description, all `data-i18n` texts, image alt text and ARIA labels. Initial language: `?lang=` parameter, then saved choice, then browser language, then English.

## Storage
Only the chosen language in `localStorage`, wrapped in try/catch so the site works when storage is blocked.

## Design decisions and trade-offs
1. One-page site instead of three separate pages per language. Pro: the visitor never loses their place, one set of files. Con: all text ships in one JS file, and crawlers see English first.
2. Client-side dictionary instead of PHP or separate HTML files. Pro: no server logic, works on free hosting, easy to keep keys identical. Con: requires JavaScript; no-JS visitors see only English fallback text.
3. No framework and no external fonts or CDNs. Pro: fast, no third-party requests, nothing to license. Con: more hand-written CSS.

## Reused components
None. See `LICENSES.md`.
