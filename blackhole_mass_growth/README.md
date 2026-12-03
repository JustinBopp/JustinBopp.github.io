# Stellar Collapse Project Website

This folder powers the unlisted page at `/blackhole_mass_growth/`. It is not linked from the main
website. Every HTML page also includes `noindex`, but the material is not password protected.
Anyone who has the URL can open it.

## Page Map

- `index.html`: project hub
- `project-guide/index.html`: phases, learning goals, and schedule
- `background/index.html`: expandable physics reference
- `data/index.html`: model descriptions and download links
- `python/index.html`: planned assignments and future script links
- `styles.css`: styles used only by these pages

## Public Data Names

Keep these names consistent in the ZIP filename, the top-level folder inside the ZIP, and the Data page.

| Original source directory | Public folder and ZIP name |
| --- | --- |
| `HE16H_onethird_new` | `turb1spin1` |
| `HE16H_onethird_spin0` | `turb1spin0` |
| `HE16H_turb0` | `turb0spin1` |
| `HE16H_turb0spin0` | `turb0spin0` |

Each archive belongs in `downloads/data/`. When opened, it should contain exactly one top-level
folder with the public name. Do not ZIP the original directory and then only rename the ZIP file;
that leaves the old name inside the download.

## Replacing a Data Archive

1. Copy the updated source directory to a temporary location.
2. Rename that temporary copy using the public name in the table above.
3. ZIP the renamed folder.
4. Replace the matching file in `downloads/data/`.
5. Open the ZIP once and verify the top-level folder name and the presence of `run/`, `run2/`,
   `parameters.txt`, and `tbounce.dat`.
6. If the model description changed, update its card in `data/index.html`.

## Adding Python Scripts

1. Put the `.py` file in `downloads/python/`.
2. Open `python/index.html`.
3. Find the matching assignment card.
4. Replace its `Coming soon` paragraph with this link, changing `FILENAME.py`:

```html
<a class="button" href="/blackhole_mass_growth/downloads/python/FILENAME.py" download>
  Download Script
</a>
```

For an all-scripts download, create `collapse_project_scripts.zip` in `downloads/python/` and add
another button near the empty-state block at the top of `python/index.html`.

## Editing Content

Every HTML file contains comments immediately above its repeatable sections. Copy a complete card,
phase, or expandable `<details>` block rather than rebuilding the markup from scratch. Keep all links
inside this project rooted at `/blackhole_mass_growth/` so they work consistently from every subpage.
