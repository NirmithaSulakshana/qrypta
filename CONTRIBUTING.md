# Contributing to QRYPTA

Thanks for helping! Bug reports, new templates and fixes are all welcome.

## Set up

```powershell
git clone https://github.com/NirmithaSulakshana/qrypta.git
cd qrypta
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
```

## Everyday commands

```powershell
.\.venv\Scripts\python.exe -m qrypta          # run the app
.\.venv\Scripts\python.exe -m pytest          # run tests
.\.venv\Scripts\python.exe -m ruff check .    # lint
```

## Adding a design template

1. Open `src/qrypta/templates.py`.
2. Add one line to `TEMPLATES` (shape, colour style, colours).
3. Run the tests: every template is tested automatically.
4. Scan the result with a phone before opening the pull request. Dark
   backgrounds with light modules can fail on some scanners.

## Pull requests

- Keep each pull request focused on one change.
- Add or update tests where it makes sense.
- Add a line under **Unreleased** in `CHANGELOG.md`.

## Releasing (maintainer)

1. Update `__version__` in `src/qrypta/__init__.py` and `CHANGELOG.md`.
2. Commit, then tag and push: `git tag v1.1.0` and `git push origin v1.1.0`.
3. GitHub Actions builds the installer and publishes the release.
