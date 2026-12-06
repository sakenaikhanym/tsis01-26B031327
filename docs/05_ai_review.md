# AI workflow and agentic review

## Context given to the agent
The agent (Claude, claude.ai) had the assignment PDF, the submission guide, the template, the requirements (`docs/requirements.csv`), the repository layout and the full source of `src/`. It was asked to review the code against requirements, accessibility, security and maintainability. Findings were verified by calculation (contrast ratios) and by measuring the page in a real browser (header height).

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Darken the muted text colour: contrast on soft pink cards was 4.42:1, below the 4.5:1 WCAG AA minimum | accepted | Verified by calculation; new colour #7a5463 gives 5.27:1 and 6.2:1 | src/css/style.css, ai/exchange-06.md |
| R-02 | Keep the navigation on one row on desktop (it wrapped in Kazakh and Russian) | accepted | Author's screenshots showed two rows | docs/evidence/deploy_desktop_kk.png, T-16, T-17 |
| R-03 | Document that the site needs JavaScript for Kazakh and Russian text (10 text elements are empty without JS) | accepted | Cheapest honest option for a static site; listed in submission.json and README | submission.json known_limitations, T-13 |
| R-04 | Fix the wrapping by making the nav font smaller (0.78 rem) | corrected | Measured header height was still 90 px at 1280 px, so the fix was incomplete; corrected by removing uppercase, widening the container to 1280 px and moving to the menu button below 1100 px | src/css/style.css, T-17 |
| R-05 | Render the text on the server (PHP) so the page also works without JavaScript | rejected | Adds server code and risk on free hosting, and the deadline is the same day; the limitation is documented instead | docs/03_design.md decision 2, submission.json |

## Notes
The agent also produced the first version of the site, the diagrams and the documents from the author's requirements. The author reviewed the site visually on the deployed URL and requested the pink visual style and later the removal of the arch-shaped avatar frame.
