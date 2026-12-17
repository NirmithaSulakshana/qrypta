; QRYPTA installer script (Inno Setup 6).
; Build the app first (see scripts/build.ps1), then compile this file.
; The version can be passed on the command line:  iscc /DAppVersion=1.2.3 installer\qrypta.iss

#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif
#define AppName "QRYPTA"
#define AppExe "QRYPTA.exe"

[Setup]
; AppId uniquely identifies the app for upgrades/uninstall. NEVER change it.
AppId={{62BA04BC-30DE-4D1F-BFA5-A3D03CE4B690}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=Nirmitha Sulakshana
AppPublisherURL=https://github.com/NirmithaSulakshana/qrypta
AppSupportURL=https://github.com/NirmithaSulakshana/qrypta/issues
AppUpdatesURL=https://github.com/NirmithaSulakshana/qrypta/releases
DefaultDirName={autopf}\{#AppName}
DefaultGroupName={#AppName}
DisableProgramGroupPage=yes
OutputDir=..\dist-installer
OutputBaseFilename=QRYPTA-Setup-{#AppVersion}
SetupIconFile=..\assets\icon.ico
UninstallDisplayIcon={app}\{#AppExe}
LicenseFile=..\LICENSE
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
; Install for the current user without admin rights (helps on locked-down PCs).
; The wizard lets users choose "for all users" if they have admin rights.
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a &desktop shortcut"; Flags: unchecked

[Files]
Source: "..\dist\QRYPTA\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\{#AppName}"; Filename: "{app}\{#AppExe}"
Name: "{group}\Uninstall {#AppName}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExe}"; Description: "Launch {#AppName}"; Flags: nowait postinstall skipifsilent
