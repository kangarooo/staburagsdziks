# staburagsdziks.lv

Static website for DzĪKS "Staburags" (apartment owners' cooperative, Rīga).
No build tools or frameworks: plain HTML, CSS and a little JS, ready for GitHub Pages or any web host.

- `index.html` — Latvian (main)
- `en/index.html` — English
- `build.py` — both pages are generated from this one file. Edit facts/texts there, then run `python3 build.py`.
- `assets/` — styles, script, self-hosted fonts (Fraunces + Inter, SIL OFL), favicon.

## Design
Built around the cooperative's name: the Staburags cliff on the Daugava, the "weeping" limestone cliff flooded by the Pļaviņas reservoir in the 1960s. The hero shows W. S. Stavenhagen's 1866 engraving with spring water running down it; the story section raises the water over the engraving as you scroll; the red accent is the buoy that marks the spot today.

Historic images load from Wikimedia Commons (public domain engraving; 2026 photo CC BY-SA 4.0, credited in the footer). To self-host them, download the two URLs in `IMG` in `build.py` into `assets/history/` and change the paths.

## Still needed from the cooperative
1. **E-mail address**: set `"email"` in `build.py` (the old site hides it). Once it's set, the meter-readings button becomes "Rakstīt e-pastu" (it calls accounting until then).
2. Check the one-line descriptions under each service in `build.py`. They were written for this site, not copied from the old one.

## Publish on GitHub Pages
Settings → Pages → Source: *Deploy from a branch* → `main` / root. Then point the domain's DNS to GitHub Pages and add a `CNAME` file containing `www.staburagsdziks.lv`.
