# Maintaining the docs site

`python source/build.py` (run from the repo root) regenerates the site at the top level of the repo: `index.html`, `style.css`, `site.js`, `partials.js`, `search.json`, `syntax/`, `v1/`, `404.html`, and `downloads/`. Everything at the root except `source/`, `.git`, and this README is generated output; edit only files under `source/`.

- Preview: run `python -m http.server 8000` in the repo root and open http://localhost:8000/. Opening the HTML files directly with `file://` works for pages but folder links need the server.
- URLs: `/` and `/syntax/` are general. Each version has its own tree: `/v1/`, `/v1/types/`, and so on.

## Editing

Every page is a plain HTML fragment. Files are auto-discovered; there are no lists to edit.

- `source/pages/NN-slug.html` — pages shared by every version. The `NN-` prefix sets the navigation order; the rest of the filename is the URL (`04-control-flow.html` → `/v1/control-flow/`). The page title comes from its `<h1>`.
- `source/general/slug.html` — pages outside the versions (Home is always first, then files alphabetically; add an `NN-` prefix to control order). Examples: `embedding.html`, `operators.html`, `syntax.html`.
- `source/start.html` — the overview fragment that feeds the Home page and the bottom of each version's Overview page.
- `source/content/<version>/<slug>.html` — per-version pages. A file whose slug matches a shared page replaces that page for that version only; any other name adds a version-only page. `index.html` replaces the version Overview, `installation.html` replaces the generated Installation page. Version-only pages sort after the shared ones, by filename.

Versions, labels, and the v1 notice banner are listed at the top of `source/build.py`. In fragments, `@V@` expands to the latest version id (used by links that should point at the newest docs). Header and nav markup are not in the pages: `build.py` emits empty `#hdr`/`#nav` placeholders and `site.js` renders them from the generated `partials.js`, so edit `site.js`/`style.css` under `source/` for layout changes.

- The gray icon is temporary: replace the inline SVG in `build.py` (`logo`, `icon`).

## Installers (the Installation page)

Each version has an Installation page (`/v1/installation/`).

1. Put the files in `source/downloads/<version>/` (for example `source/downloads/v1/gaug-1.0.0-windows-x64.zip`).
2. Run `python source/build.py`. The files are copied to `downloads/<version>/`, grouped by system, and listed with size and SHA-256.
3. Upload the changed files again.

The system is detected from the file name (`win`, `linux`, `mac`) or extension (`.exe`, `.msi`, `.dmg`, `.pkg`, `.deb`, `.rpm`, `.AppImage`, `.tar.gz`, `.zip`, `.7z`). Anything else is listed under Other. To override a file's group, give it a label or add a note, edit `source/downloads/installs.json`:

    {"v1": {"gaug-setup.exe": {"platform": "Windows", "label": "Installer", "note": "Recommended"}}}

A version with no files shows "not available yet". Check your host's file-size limits for large installers.
