<h1 align="center">QRYPTA</h1>

<p align="center">
  A modern, lightweight desktop app for creating styled QR codes on Windows.<br>
  Type a web address or any text, pick a design, and save it as PNG or JPG.
</p>

<p align="center">
  <a href="https://github.com/NirmithaSulakshana/qrypta/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/NirmithaSulakshana/qrypta/actions/workflows/ci.yml/badge.svg"></a>
  <a href="https://github.com/NirmithaSulakshana/qrypta/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/NirmithaSulakshana/qrypta"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-blue.svg"></a>
  <img alt="Platform: Windows" src="https://img.shields.io/badge/platform-Windows-0078D6">
</p>

![QRYPTA design templates](assets/templates.png)

## Features

- **10 design templates** - rounded, dots, bars and gradient styles
- **Custom colours** and an optional **centre logo**
- **Live preview** that updates as you choose
- **Export** to PNG or JPG (1024 x 1024)
- **Fully offline** - nothing you type ever leaves your computer
- Simple installer with Start Menu entry and uninstaller

## Download and install

1. Open the [**Releases page**](https://github.com/NirmithaSulakshana/qrypta/releases/latest).
2. Download `QRYPTA-Setup-x.y.z.exe`.
3. Run it and follow the setup wizard.

> **Windows SmartScreen warning:** the installer is not code-signed yet, so
> Windows may show "Windows protected your PC". Click **More info**, then
> **Run anyway**. Each release lists a SHA-256 checksum (`SHA256SUMS.txt`) so
> you can verify the download:
> `Get-FileHash .\QRYPTA-Setup-x.y.z.exe -Algorithm SHA256`

## How to use

1. Enter a web address or any text.
2. Choose a design template.
3. (Optional) change the colours or add a centre logo.
4. Click **Generate QR Code**, then **Download / Save**.

**Tip:** always scan a QR code with a phone before printing it. Adding a logo
or using a dark background with light modules can make scanning harder on some
devices.

## Run from source

Requires Python 3.9 or newer.

```powershell
git clone https://github.com/NirmithaSulakshana/qrypta.git
cd qrypta
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m qrypta
```

## Build the installer yourself

1. Install [Inno Setup 6](https://jrsoftware.org/isinfo.php).
2. From the repository root run:

   ```powershell
   .\scripts\build.ps1
   ```

3. The app folder is created in `dist\QRYPTA` and the installer in `dist-installer\`.

Releases are built automatically: pushing a tag such as `v1.0.0` runs the
GitHub Actions workflow in `.github/workflows/release.yml`.

## Project layout

| Path | Purpose |
|---|---|
| `src/qrypta/engine.py` | QR generation (no GUI code, fully tested) |
| `src/qrypta/templates.py` | Design template definitions |
| `src/qrypta/gui.py` | Tkinter user interface |
| `tests/` | Automated tests |
| `installer/qrypta.iss` | Inno Setup wizard script |
| `scripts/build.ps1` | One-command local build |
| `.github/workflows/` | CI and release automation |

## Adding a template

Add one line to `TEMPLATES` in `src/qrypta/templates.py` and open a pull
request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Contributing

Issues and pull requests are welcome. Please read
[CONTRIBUTING.md](CONTRIBUTING.md) first.

## License

Released under the [MIT License](LICENSE).
