@echo off
title PUBG Performance Optimizer - Build Script

echo.
echo ========================================
echo  🎮 PUBG Performance Optimizer v3.0
echo  Build Script for Windows
echo ========================================
echo.

echo 📦 Checking for Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found! Please install Python 3.7 or higher.
    echo 📍 Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python found
echo.

echo 📦 Checking for pip...
python -m pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ pip not found! Please install Python with pip.
    pause
    exit /b 1
)

echo ✅ pip found
echo.

echo 📦 Installing build requirements...
python -m pip install -r requirements_build.txt
if %errorlevel% neq 0 (
    echo ❌ Failed to install build requirements!
    echo 💡 Try running this script as Administrator
    pause
    exit /b 1
)

echo ✅ Build requirements installed
echo.

echo 🚀 Building executable...
python build_exe.py
if %errorlevel% neq 0 (
    echo ❌ Build failed!
    echo 💡 Check the error messages above
    pause
    exit /b 1
)

echo.
echo ========================================
echo  🎉 Build completed successfully!
echo ========================================
echo.
echo 📁 Executable location: dist\PUBG_Performance_Optimizer.exe
echo.
echo 🎮 To run the application:
echo    Option 1: Double-click PUBG_Performance_Optimizer.exe
echo    Option 2: Run run_portable.bat
echo    Option 3: Run install.bat (as Administrator) for full installation
echo.
echo 📋 For best performance, run as Administrator
echo.
pause