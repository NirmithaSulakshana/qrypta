<#
Builds QRYPTA.exe with PyInstaller and, if Inno Setup is installed,
the installer wizard.  Run from the repository root:

    .\scripts\build.ps1

Use the Python from your virtual environment (activate it first, or run
.\.venv\Scripts\python.exe scripts\build.ps1-equivalent steps manually).
#>
$ErrorActionPreference = "Stop"

python -m pip install -e ".[build]"

# Clean old output
Remove-Item -Recurse -Force dist, build, dist-installer -ErrorAction SilentlyContinue

# Folder-mode build (faster start-up and fewer antivirus false positives than --onefile)
python -m PyInstaller --noconfirm --windowed --name QRYPTA `
    --icon assets/icon.ico `
    --add-data "assets/icon.ico;assets" `
    --paths src `
    --collect-submodules qrcode `
    packaging/entry.py

$iscc = @(
    "$env:ProgramFiles(x86)\Inno Setup 6\ISCC.exe",
    "$env:ProgramFiles\Inno Setup 6\ISCC.exe",
    "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe"
) | Where-Object { Test-Path $_ } | Select-Object -First 1

if ($iscc) {
    & $iscc installer\qrypta.iss
    Write-Host "Installer written to dist-installer\"
} else {
    Write-Warning "Inno Setup 6 not found - skipped the installer. App folder: dist\QRYPTA"
}
