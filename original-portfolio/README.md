# AI autoseph · GoHighLevel portfolio

Static, client-facing portfolio for Youssef. Includes the animated landing page, five sample-data GoHighLevel workflow demos, the free website offer, and existing booking and contact links.

## Work, credentials and progress

[Open the project and credential index](PROFILE.md) · [View the client-facing page source](dist/work/index.html)

## Local preview

Run `python -m http.server 8000 --directory dist` and open http://localhost:8000/. The site does not require credentials, environment variables or a backend. Demo interactions do not submit live customer data.

## Source and checks

- `dist/`: complete, ready-to-serve site (HTML, CSS, JavaScript, screenshots, portrait and vendored Three.js).
- `portfolio.py` regenerates the landing page from `portfolio-contact.json` and `dist/product/sources.json`. It requires Python and Pillow. After editing settings, run `python portfolio.py`.
- `node tests/demos.test.cjs` checks the five browser-free workflow simulations.
- Other Python scripts preserve the project's earlier source templates; they are not required for deployment.
- Screenshot attributions are in `dist/product/sources.json`. Three.js licensing is in `dist/vendor/three/LICENSE`.
- `vercel.json` serves the committed `dist/` as a static site; publishing does not need a build command or npm installation. Use an OOTB Vercel plan eligible for the site's commercial purpose.

No previous hosting configuration or Git history is included in this export.
