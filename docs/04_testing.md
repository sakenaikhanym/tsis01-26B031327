# Testing, security and quality

Traceability: every acceptance criterion (AC-01..AC-08) in `docs/requirements.csv` is mapped to at least one test in `docs/tests.csv` (17 tests: 16 PASS, 1 FAIL that was fixed and re-tested). Dates: 2026-12-06.

## Automated checks
Run by the AI assistant with a scripted Chromium browser (Playwright) against the site served locally:
- language switching kk / ru / en changes `<html lang>`, page title and meta description (T-01, T-09);
- the chosen language survives a reload (T-06);
- the skip link is the first element reached with Tab (T-07);
- no horizontal scroll at 375 px; header stays on one row at 1024, 1280 and 1440 px (T-05, T-17);
- the avatar image has alt text in all languages (T-11);
- the site still works when localStorage is blocked (T-13);
- no `http://` reference in HTML or JS (T-08);
- text search of the repository for passwords, keys, tokens, phone numbers (T-15);
- colour contrast calculated for all text and background pairs (see `docs/05_ai_review.md`).

## Manual user testing
- The author tested the deployed site at https://26b031327.freedev.app in Safari on macOS and Safari on iPhone: language buttons, navigation, links, mobile layout, Kazakh and Cyrillic letters (T-01..T-05, T-10, T-12, T-14).
- A classmate also opened the deployed site and looked at it (user test with another person). The author did not write down their comments, so no specific feedback or defects from this test are reported.

## Defects and corrections
| Defect | Found by | Correction |
| --- | --- | --- |
| Muted text on pink cards had contrast 4.42:1 (needs 4.5:1) | contrast calculation by the AI assistant | text colour darkened to #7a5463, now 5.27:1 |
| Navigation wrapped to a second row in Kazakh and Russian on desktop (T-16) | author's screenshots of the deployed site | first fix did not help (still two rows at 1280 px), second fix worked: smaller non-uppercase links, wider container, menu button below 1100 px (T-17) |
| Old design shown in the normal browser window after upload | author | browser cache, not a site error; confirmed by opening a private window, cache cleared |

## HTTPS, input validation, secrets, authentication, failure handling, backup
- HTTPS: the site is served by InfinityFree over HTTPS; no `http://` assets.
- Input validation: the site has no forms or user input, so there is nothing to validate.
- Secrets: none in the repository; hosting and GitHub passwords are not stored anywhere in the project (T-15).
- Authentication: not used (`has_auth: false`); no private content.
- Failure handling: storage errors are caught (T-13); without JavaScript the page shows only English fallback text (known limitation).
- Backup: full source in the public GitHub repository and a local copy on the author's computer.
