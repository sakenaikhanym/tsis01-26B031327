---
id: 4
date: 2026-12-06
tool: Claude (claude.ai chat)
model: Claude Sonnet 5.5
stage: debugging
---
## Prompt summary
The new design showed only in a private window; the assistant explained the cache.

## Exact prompt
"почему только в приватном он виден? в частном доступе в телефоне"

## Complete response
"Это не проблема сайта, это кэш. Обычное окно Safari запомнило старые файлы (`style.css`, `app.js`) и показывает их, пока не истечёт срок хранения. Приватное окно кэша не имеет и сразу берёт свежие файлы с сервера. Проверяющий откроет сайт в чистом браузере, как и приватное окно, так что для него всё уже правильно. Чтобы у тебя в обычном окне тоже был новый вид, очисти данные только этого сайта." Then step-by-step instructions for Safari on Mac (Safari > Settings > Privacy > Manage Website Data, delete `freedev`) and on iPhone (Settings > Safari > Advanced > Website Data), and a fallback: test in a private window.

Earlier in the same debugging thread the assistant checked the author's File Manager screenshot: `index.html` 4.9 KB, dated 18:17 local time, matching the new file size, so the files on the host were new.

## Output used
The cache explanation and the private-window test method.

## Problems found
Before this, the author thought the upload had failed; also the hosting account creation had failed once with a DNS error (retry fixed it).

## Changes made
No code change; the author tested in a private window and cleared site data.

## Verification sources
The author opened the site in a private window (new version) and in the normal window (old version); `docs/evidence/infinityfree_htdocs.png`.
