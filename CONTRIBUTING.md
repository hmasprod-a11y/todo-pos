# Contributing to ToDo POS

ToDo POS is an experimental offline retail application. Contributions in Arabic, French or English are welcome.

## Before starting

1. Check existing issues and open one for substantial changes.
2. Fork the repository and work on a focused branch from `main`.
3. Use Python 3.10+ with Tkinter and install `requirements.txt` in a virtual environment.
4. Use a clean, isolated database with synthetic data. Never copy real shop/customer data into the repo, screenshots or CI artifacts.

## Development and checks

- Keep business logic in services and UI in screens where practical.
- Preserve existing retail rules, localization, database compatibility and user data.
- For financial/stock changes add a regression test. For schema changes add migration and rollback coverage.
- Run `python -B -m unittest discover -s tests -v`; for UI changes also run `python -B tests/ui_smoke.py` and the relevant layout/integration tests on Windows.
- Record the exact OS/Python version and test results; identify physical peripherals you could not test.

Submit a small pull request describing the problem, fix, evidence and known limitations. Do not commit credentials, signing keys, packaged binaries or private data. For security-sensitive reports, follow [SECURITY.md](SECURITY.md).

By submitting original code for inclusion, confirm you have the right to contribute it under the project's GPL-3.0-only license. Identify any third-party code or assets and their compatible licenses before inclusion.
