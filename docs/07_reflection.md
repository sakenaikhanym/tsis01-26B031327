# Reflection (400-600 words)

## From first prompt to launch
My first message to the AI assistant contained only the assignment files: the Teams screenshot, the lecture PDF, the submission guide and the template. The first answer was a plain summary of what the assignment required and a plan. The assistant read the "tomorrow" in the Teams screenshot as the real deadline, but it was already the due date, so I corrected it and we worked in short steps within a single day.

The first version of the website was a neutral white page with a purple accent and placeholder text for every personal detail. I then gave the assistant my real information: major, school, subjects, projects, internship, plans and the public university email. I did not like the first design, so we changed it twice. The second version had blush gradients, sparkles, hearts and an arch-shaped avatar frame, and I said it looked cheap and not like the pink examples I had shown. The final version is calmer: flat blush colours, white cards, a serif italic heading font, a round monogram, and the site always stays light even when my Mac is in dark mode.

Other things changed on the way. Creating the hosting account first failed with a DNS error and worked after I tried again. After uploading, my normal browser still showed the old design while a private window showed the new one; this turned out to be browser cache. The navigation wrapped to two rows in Kazakh and Russian on my laptop screen; the first fix did not solve it, and the second one did.

## What I verified
I tested the deployed site at https://26b031327.freedev.app on my Mac and on my iPhone: language switching between Kazakh, Russian and English, links, the mobile layout and the Kazakh letters. A classmate also opened the site. The assistant ran automated checks in a real browser: language and page title change, language kept after reload, skip link, no sideways scroll at 375 px, alt text, blocked storage and no insecure links. It also calculated colour contrast and found one pair below the required ratio, which was fixed. The results are in docs/tests.csv, with 16 passes and one failure that was fixed and re-tested.

## Remaining limitations
Kazakh and Russian text is inserted by JavaScript, so a visitor without JavaScript sees only English fallback text. I chose to document this instead of adding server code on free hosting. I tested manually only in Safari; Firefox and desktop Chrome were checked only by the automatic Chromium run. No teacher checkpoints took place before submission. The avatar is a monogram and not a photo, because I decided not to publish private photos.

## Next improvement
I would give each language its own static page, so the text is visible without JavaScript and search engines can read all three versions. I would also add a real portrait only if I am comfortable publishing it, a link to my blog, and a short project page for each of my projects with screenshots.
