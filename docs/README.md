# Project Documentation

To run...

1. Create & activate a virtual environment
2. `pip install -r requirements.txt`
3. `make html`
4. `python -m http.server -d build/html`
5. In browser: `http://localhost:8000`

## Dependencies

`requirements.in` pins the packages the docs use directly; `requirements.txt` is generated from it
with [pip-tools](https://pip-tools.readthedocs.io) and pins every package, including indirect ones.
Edit `requirements.in`, never `requirements.txt` by hand.

Use a Python 3.13 environment (the version `.github/workflows/docs.yml` builds with), then from this folder:

1. `pip install pip-tools`
2. To upgrade a docs package, change its pin in `requirements.in`, then regenerate:
   `pip-compile requirements.in` (indirect dependencies keep their current pins where possible)
3. To also refresh every indirect dependency to the latest compatible version:
   `pip-compile --upgrade requirements.in`

After an upgrade, build the docs and compare against the previous build (especially the API
reference, which `sphinx-autoapi` and `astroid` generate) and look for new warnings.

## To Deploy

Assume `DEST` is target.

`rsync -v --delete --recursive --progress --exclude='.git' --exclude='.gitignore' --exclude='_sources' build/html/* DEST`
