# ToDo POS 1.1.0

**Operational, maintainer-tested application — public preview, under active feature development.**

ToDo POS is an offline-first Windows point-of-sale and inventory management application designed for small retailers in Morocco. It aims to make checkout, stock management and day-to-day retail operations accessible on ordinary computers without a constant internet connection.

[Arabic quick start / دليل عربي](README_1_1_AR.md) · [French manual](docs/USER_GUIDE_FR.md) · [Technical architecture](docs/TECHNICAL_ARCHITECTURE.md) · [Validation](VALIDATION.md) · [Changelog](CHANGELOG.md)

## What the project covers

- Keyboard-oriented checkout, barcode scanning and products without barcodes.
- Stock movements, returns, purchasing, suppliers, customers and credit.
- Pack/carton pricing, promotions and traceable transactions.
- Local SQLite storage, backups and catalogue import/export.
- Arabic, French and English interface support; Windows printing and optional peripherals.

The maintainer has used and tested the working application. Development now focuses on adding and improving features, not on establishing basic functionality. This does not establish compatibility with every device, fiscal certification or broad third-party adoption.

## Quick start from source (Windows)

Install Python 3.10 or newer with Tkinter. In PowerShell, run:

```powershell
git clone https://github.com/hmasprod-a11y/todo-pos.git
cd todo-pos
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:TODO_DB_PATH = Join-Path $env:TEMP ("todo-pos-test-" + [guid]::NewGuid() + ".db")
.\.venv\Scripts\python.exe ToDo.pyw
```

On a fresh database, select **Administrateur** (username `admin`, initial PIN `1234`); change the PIN immediately. This example creates an isolated database. Do not point an experimental version at your live shop database. For existing installations, read the [backup/restore guide](docs/BACKUP_RESTORE.md) and [installation instructions](docs/INSTALLATION_WINDOWS.md) first.

## Windows build and testing

GitHub Actions builds and tests the project. To run the regression suite locally:

```powershell
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -B tests/ui_smoke.py
```

Use [Actions](https://github.com/hmasprod-a11y/todo-pos/actions) to inspect build results. A successful Windows workflow can produce a `ToDo-POS-1.1.0-Windows` artifact with a portable executable, importer, installer, corresponding project source, dependency notices and SHA-256 checksums. Artifact availability is time-limited. Unpack the complete portable directory; an exported source ZIP is not a Windows installer.

The planned public preview is `v1.1.0-beta`. It is **not yet a published release**. See the [draft release notes and release gates](docs/RELEASE_NOTES_v1.1.0-beta.md). Check the exact release commit, artifact provenance, physical scanner/printer/cash drawer and backup/restore before real shop use.

## Repository layout

| Path | Purpose |
| --- | --- |
| `ToDo.pyw`, `todo/` | Runnable application |
| `tests/` | Regression, UI and performance tests |
| `docs/` | User guides, architecture and release documentation |
| `tools/`, `packaging/` | Build, release and demo tools |
| `baseline/`, `overrides/` | Historical material, not used to assemble current builds |

## Contributing and support

Feedback from retailers, testers and developers is welcome. Please use [GitHub Issues](https://github.com/hmasprod-a11y/todo-pos/issues) for non-sensitive bugs and proposals, and read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. For security issues, follow [SECURITY.md](SECURITY.md). Never upload real shop databases, customer records, credentials or unredacted diagnostics.

## License

The original ToDo POS source code is offered under the GNU General Public License v3.0 only (GPL-3.0-only); see [LICENSE](LICENSE). Third-party components retain their own licenses. Historical archives, external assets, trademarks and bundled dependency notices must be checked separately before redistribution; the [dependency and provenance review](docs/THIRD_PARTY_NOTICES.md) records the remaining checks. The public source license does not grant rights to private shop data or third-party marks.

Commercial use is permitted under the GPL terms. Local Free/Pro features and the application terms do not restrict rights granted by the source license.
