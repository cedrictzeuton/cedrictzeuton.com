# cedrictzeuton.com — Independent Static Site

This is your self-contained, zero-lock-in website combining the editorial architecture of `nickvelten.nl` with your `cedrictzeuton.com` visual identity, real studio photos, and full business content.

## Important Before Switching DNS Away From Lovable
Right now, `index.html` references your 6 high-resolution photos hosted at `https://cedrictzeuton.com/__l5e/assets-v1/...`.
Before pointing `cedrictzeuton.com` DNS away from Lovable to Cloudflare Pages / Netlify / Vercel / GitHub Pages:
1. Download the 6 image files from those URLs into a local `assets/` folder next to `index.html` (or upload them via the built-in **Editor**).
2. Update the image URLs in `DEFAULT_SITE_DATA` (or via `site-data.json`) to `./assets/<filename>` so zero assets depend on Lovable.

## Managing Content with Gemini
1. Open `index.html` and click **Editor** in the top bar or footer.
2. Edit any text, switch between your 6 studio portraits, or export `site-data.json` / download a fresh `index.html`.
