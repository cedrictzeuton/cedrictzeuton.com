# cedrictzeuton.com

Personal portfolio site for Cédric Olivier Tzeuton: a single static `index.html` with no build step, hosted on GitHub Pages at https://cedrictzeuton.com.

## Structure
- `index.html`: the whole site. Content lives in the `DEFAULT_SITE_DATA` object inside the page script.
- `assets/`: studio photos (self-hosted).
- `CNAME`: custom domain for GitHub Pages.

## Updating content
Edit `DEFAULT_SITE_DATA` (or the HTML) in `index.html`, commit, and push to `main`. GitHub Pages redeploys automatically within a minute or two.
