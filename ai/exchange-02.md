---
id: 2
date: 2026-12-06
tool: Claude (claude.ai chat)
model: Claude Sonnet 5.5
stage: implementation
---
## Prompt summary
Asked the assistant to do everything it could and tell her what she had to do; the assistant generated the first repository and website. Later the author supplied her real content.

## Exact prompt
Prompt A: "мы успеем ли? ты сделай все что можешь а что надо мне скажи я сделаю поэтапно"
Prompt B (the author's content, abridged here to its headings; the full text is in the chat): "1. Специальность в КБТУ: Information Systems ... 2. Прежняя школа: 7 школа имени К.Спатаева ... 3. Три пройденных предмета ... 4. Интересы ... 5. Планы ... 6. Публичная почта: aik_saken@kbtu.kz ... 7. Группа: Tue, 16 - 19. 8. Платформа вайб-кодинга: Bolt.new. 9. Обо мне ... 10. Проекты ..."

## Complete response
**To prompt A:** "Успеем, если не терять время. Всё, что связано с кодом и документами, я сделаю сам. Тебе останутся действия под твоими аккаунтами: InfinityFree, GitHub, MS Forms, реальные тесты и скриншоты. Сначала посмотрю шаблон." The assistant then unpacked the template and created: `src/index.html`, `src/css/style.css`, `src/js/i18n.js` (kk/ru/en dictionaries), `src/js/app.js` (language switching, mobile menu), an SVG avatar, `tools/check_placeholders.sh`, `docs/requirements.csv` (9 FR, 7 NFR, 7 US, 8 AC), `docs/tests.csv`, Mermaid diagrams, wireframes, and `01_requirements.md`, `02_content_privacy.md`, `03_design.md`, README, AGENTS.md, LICENSES.md and `submission.json`. It ran a browser test (language switching, eight sections, no horizontal scroll, alt text, no console errors) and delivered the repository as a zip, with a list of what the author must do and what the assistant could not invent (personal data, test results, real AI exchanges, checkpoints).

**To prompt B:** The assistant replaced every placeholder with the author's real content in three languages (kk, ru, en), added the project cards and links, set `submission.json` (group, site URL) and rebuilt two zips: `htdocs-upload.zip` for the hosting and the full repository. It reported three questions: the name spelling, which GitHub account is hers (`SsToRR` or `sakenaikhanym`), and how to word the model/blog information.

## Output used
The repository skeleton, the site, the documents and the Mermaid sources.

## Problems found
The platform "Bolt.new" given in prompt B was not true for the build: the site was made in Claude. This was corrected later (see exchange 6 and `submission.json`). The first design was not liked by the author.

## Changes made
Personal content inserted; platform corrected to Claude (claude.ai); design revised (exchange 5).

## Verification sources
Local browser test run by the assistant; the author opened the deployed site (screenshots in `docs/evidence/`).
