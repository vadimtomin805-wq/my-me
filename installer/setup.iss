#define AppName "NEXUS Messenger"
#define AppVersion "1.0.0"
#define AppPublisher "NEXUS Project"
#define AppExeName "NEXUS.exe"

[Setup]
AppId={{B8E72B42-8D31-4C4A-9C2A-4E7E4D0F1A91}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher={#AppPublisher}
DefaultDirName={autopf}\NEXUS Messenger
DefaultGroupName={#AppName}
DisableProgramGroupPage=yes
LicenseFile=..\LICENSE.txt
OutputDir=..\output
OutputBaseFilename=NEXUS-Setup
SetupIconFile=..\assets\app.ico
UninstallDisplayIcon={app}\{#AppExeName}
ArchitecturesInstallIn64BitMode=x64
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
CloseApplications=yes
RestartApplications=no

[Languages]
Name: "russian"; MessagesFile: "compiler:Languages\Russian.isl"

[Tasks]
Name: "desktopicon"; Description: "Создать ярлык на рабочем столе"; GroupDescription: "Дополнительные задачи:"; Flags: checkedonce

[Files]
Source: "..\dist\NEXUS.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\NEXUS Messenger"; Filename: "{app}\{#AppExeName}"
Name: "{autodesktop}\NEXUS Messenger"; Filename: "{app}\{#AppExeName}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExeName}"; Description: "Запустить NEXUS Messenger"; Flags: postinstall nowait skipifsilent
