@echo off
echo.
echo ========================================
echo  PUBG Performance Optimizer v3.0
echo  Gaming Edition - Installer
echo ========================================
echo.
echo Installing PUBG Performance Optimizer...
echo.

REM Create installation directory
if not exist "%PROGRAMFILES%\PUBG Performance Optimizer" (
    mkdir "%PROGRAMFILES%\PUBG Performance Optimizer"
)

REM Copy executable
copy "PUBG_Performance_Optimizer.exe" "%PROGRAMFILES%\PUBG Performance Optimizer\" >nul
copy "config.json" "%PROGRAMFILES%\PUBG Performance Optimizer\" >nul 2>nul
copy "README.md" "%PROGRAMFILES%\PUBG Performance Optimizer\" >nul 2>nul

REM Create desktop shortcut
echo Creating desktop shortcut...
powershell "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%USERPROFILE%\Desktop\PUBG Performance Optimizer.lnk'); $Shortcut.TargetPath = '%PROGRAMFILES%\PUBG Performance Optimizer\PUBG_Performance_Optimizer.exe'; $Shortcut.IconLocation = '%PROGRAMFILES%\PUBG Performance Optimizer\PUBG_Performance_Optimizer.exe'; $Shortcut.Save()"

REM Create start menu shortcut
if not exist "%APPDATA%\Microsoft\Windows\Start Menu\Programs\PUBG Performance Optimizer" (
    mkdir "%APPDATA%\Microsoft\Windows\Start Menu\Programs\PUBG Performance Optimizer"
)
powershell "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%APPDATA%\Microsoft\Windows\Start Menu\Programs\PUBG Performance Optimizer\PUBG Performance Optimizer.lnk'); $Shortcut.TargetPath = '%PROGRAMFILES%\PUBG Performance Optimizer\PUBG_Performance_Optimizer.exe'; $Shortcut.IconLocation = '%PROGRAMFILES%\PUBG Performance Optimizer\PUBG_Performance_Optimizer.exe'; $Shortcut.Save()"

echo.
echo ✅ Installation completed successfully!
echo.
echo Desktop shortcut created: PUBG Performance Optimizer
echo Start Menu shortcut created: PUBG Performance Optimizer
echo.
echo You can now run PUBG Performance Optimizer from:
echo - Desktop shortcut
echo - Start Menu
echo - %PROGRAMFILES%\PUBG Performance Optimizer\
echo.
pause
