# NewMaaBhagwati ReadyMade Store website

Information website for NewMaaBhagwati ReadyMade Store, a readymade clothing shop in Birgunj, Nepal (since 2003).

**Live site:** https://gaurav11k-dev.github.io/newmaabhagwati-store/

## Files

| Path | What it is |
| --- | --- |
| `index.html` | The whole website: HTML, CSS and a little JavaScript in one file |
| `store-logo.jpg` | Web-sized copy (600px) of the store's logo, used by the site |
| `source/store-logo-original.png` | The store's original logo, full size (1600px), for printing |
| `source/GOOGLE_PROFILE_DETAILS.txt` | Business details used for the Google Business Profile |
| `source/redrawn-logo/` | An alternative flat redraw of the logo (not used on the site): `seal.svg`, PNG exports, and `make_seal.py`, which generates the SVG |

## Updating the site

Edit `index.html`, then commit and push to `main`. GitHub Pages republishes in about a minute.

To regenerate the redrawn seal: `python3 source/redrawn-logo/make_seal.py <output-folder> <output-folder>`.
That writes `seal.svg` to the first folder and the SVG symbols used for the PNG exports to the second.
