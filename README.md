# staburagsdziks.lv

Static website for DzĪKS "Staburags" (apartment owners' cooperative, Rīga).
No build tools or frameworks: plain HTML, CSS and a little JS, ready for GitHub Pages or any web host.

- `index.html` — Latvian (main)
- `en/index.html` — English
- `build.py` — both pages are generated from this one file. Edit facts/texts there, then run `python3 build.py`.
- `assets/` — styles, script, self-hosted fonts (Schibsted Grotesk + Inter, SIL OFL), favicon.

## Still needed from the cooperative
1. **E-mail address**: set `"email"` in `build.py` (the old site hides it). Once it's set, the meter-readings button becomes "Rakstīt e-pastu" (it calls accounting until then).
2. **Photo**: put a daylight photo of one of your own buildings at `assets/photos/maja.jpg` (≥1600 px on the long side). Until then the hero shows a green address panel.
3. Check the one-line descriptions under each service in `build.py`. They were written for this site, not copied from the old one.

## Publish on GitHub Pages
Settings → Pages → Source: *Deploy from a branch* → `main` / root. Then point the domain's DNS to GitHub Pages and add a `CNAME` file containing `www.staburagsdziks.lv`.
