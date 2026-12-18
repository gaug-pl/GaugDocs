# Gaug documentation

- The site is the top level of this folder: `index.html`, `style.css`, `site.js`, `404.html`, `search.json`, `syntax/`, `v1/`, `v1.0.1/` (and `downloads/` once you add installers). Upload the whole folder to your host as it is. Links are relative, so it also works in a GitHub project repo (`user.github.io/repo/`).
- Preview: run `python -m http.server 8000` in this folder and open http://localhost:8000/ (opening the HTML files directly with file:// won't follow folder links).
- `source/` and this README can stay in the repo or be left out.
- URLs: `/` and `/syntax/` are general. Each version has its own tree: `/v1.0.1/`, `/v1.0.1/types/`, `/v1/`, `/v1/types/`, and so on.

## Editing

`source/` regenerates the pages in this folder: `python source/build.py`.

Every page is a plain HTML fragment — no lists to edit, files are auto-discovered:

- `source/pages/NN-slug.html` — pages shared by every version. The `NN-` prefix sets the navigation order; the rest of the filename is the URL (`04-control-flow.html` → `/v1.0.1/control-flow/`). The page title comes from its `<h1>`.
- `source/general/slug.html` — pages outside the versions (like `syntax.html`). Home is always first.
- `source/start.html` — the overview fragment that feeds the Home page and the bottom of each version's Overview page.
- `source/content/<version>/<slug>.html` — per-version pages. A file whose slug matches a shared page replaces that page for that version only; any other name adds a version-only page. `index.html` replaces the version Overview, `installation.html` replaces the generated Installation page. Version-only pages sort after the shared ones, by filename.

Versions, labels and the v1 notice banner are listed at the top of `source/build.py`. Delete the `note` for v1 once its pages are real. In fragments, `@V@` expands to the latest version id (used by the Syntax page links).
- The gray icon is temporary: replace the inline SVG in `build.py` (`logo`, `icon`).

## Installers (the Installation page)

Each version has an Installation page (`/v1.0.1/installation/`, `/v1/installation/`).

1. Put the files in `source/downloads/<version>/` (for example `source/downloads/v1.0.1/gaug-1.0.1-windows-x64.zip`).
2. Run `python source/build.py`. The files are copied to `downloads/<version>/`, grouped by system, and listed with size and SHA-256.
3. Upload the changed files again.

The system is detected from the file name (`win`, `linux`, `mac`) or extension (`.exe`, `.msi`, `.dmg`, `.pkg`, `.deb`, `.rpm`, `.AppImage`, `.tar.gz`, `.zip`, `.7z`). Anything else is listed under Other. To override a file's group, give it a label or add a note, edit `source/downloads/installs.json`:

    {"v1.0.1": {"gaug-setup.exe": {"platform": "Windows", "label": "Installer", "note": "Recommended"}}, "v1": {}}

A version with no files shows "not available yet". Check your host's file-size limits for large installers.
