---
id: 3
date: 2026-12-06
tool: Claude (claude.ai chat)
model: Claude Sonnet 5.5
stage: testing
---
## Prompt summary
After the second GitHub commit the author wrote "дальше" and the assistant gave a checklist of manual tests.

## Exact prompt
"дальше"

## Complete response
"Теперь **тесты**. Открой сайт `https://26b031327.freedev.app` в приватном окне, лучше сначала на телефоне. Пройди пункты и ответь одним сообщением в формате «1 ок, 2 ок, 3 не ок: что не так»." The list: (1) RU switches all text; (2) KK in Contact keeps position; (3) Education shows KBTU, major and school; (4) no phone or address; (5) no horizontal scroll on phone; (6) language kept after reload; (7) skip link on Tab; (8) HTTPS lock; (9) EN, RU, KK titles; (10) all links open; (11) alt text (assistant checks); (12) two browsers; (13) storage blocked (assistant checks); (14) Kazakh letters on phone; (15) secrets search (assistant checks). Then: "Затем один раз покажи сайт другому человеку ... и спроси: «Всё понятно? Что-то не нравится или не работает?»", and a question whether the design stays as it is.

Later the assistant ran the automated checks itself in a scripted Chromium browser: language, title and `lang` for kk/ru/en, persistence after reload, skip link, alt text, storage blocked (no errors), no `http://` references, and a repository text search for secrets (none found).

## Output used
`docs/tests.csv` (17 tests) and `docs/04_testing.md`.

## Problems found
The automated run showed the whole page worked; the author's screenshots showed the navigation wrapping on desktop (test T-16).

## Changes made
Header layout fixed (see `docs/05_ai_review.md` R-02, R-04).

## Verification sources
The author's manual results and screenshots; the scripted browser output.
