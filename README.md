# akayamo.github.io

Public pages for Akayamo's apps, served by GitHub Pages at https://akayamo.github.io/

- `/` Akayamo home (lists the apps)
- `/asil/` Asil presentation, with `privacy/`, `support/`, `terms/`
- Languages: English (default, no prefix), Arabic (`ar/`), French (`fr/`)

Only static pages live here; app source code stays in private repositories.

To change a text, edit `_build/content.py`, then run `python3 _build/build.py` and commit the regenerated HTML.
To add an app: add its texts and a section in `_build/build.py`, its icon in `/<app>/icon.png`, and a card on the home page.
