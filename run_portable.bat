@echo off
title PUBG Performance Optimizer v3.0 - Gaming Edition

echo.
echo ========================================
echo  🎮 PUBG Performance Optimizer v3.0
echo  Gaming Edition - Portable Launcher
echo ========================================
echo.
echo Starting PUBG Performance Optimizer...
echo.

REM Check if executable exists
if not exist "PUBG_Performance_Optimizer.exe" (
    echo ❌ Error: PUBG_Performance_Optimizer.exe not found!
    echo Please make sure all files are in the same folder.
    echo.
    pause
    exit /b 1
)

REM Run the optimizer
echo ✅ Launching PUBG Performance Optimizer...
start "" "PUBG_Performance_Optimizer.exe"

REM Optional: Keep console open for debugging
REM echo.
REM echo Application launched successfully!
REM echo You can close this window now.
REM pause

exit /b 0
