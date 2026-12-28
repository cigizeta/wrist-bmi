# Site cleanup

GitHub Pages publishes every file in the folder it serves. Served from the root, the site would
expose the note, the script and Claude's files, so the site gets a folder of its own.

## Claude's steps

1. Create `docs/index.html` from the root's `index.html`, with these changes: `--` replaces the en
   dashes, the links to the note and to `fit.py` point to GitHub, the style follows
   `https://cigizeta.github.io/`, and the footer shows the date of publication.
2. Create an empty `docs/.nojekyll`, so that GitHub publishes the folder as it is.
3. Create `fit.py` at the root, unchanged from `tmp/`.
4. Link `README.md` to the calculator.
5. Update `CLAUDE.md` to the new layout.

## Developer's steps

1. Delete `tmp/` and the root's `index.html`.
2. Open `docs/index.html` in a browser and try the calculator.
3. Run `fit.py` and paste its output; Claude compares it with `README.md` and `docs/index.html`.
4. Choose the e-mail address that Git records in commits.
5. After the final commit and push, set Pages to deploy from `main`, `/docs`, then check that the
   calculator and the page's links work, and that `/README.md` and `/CLAUDE.md` return 404.
