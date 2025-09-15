#!/usr/bin/env python3
"""
Build script to create executable for PUBG Performance Optimizer
This script uses PyInstaller to create a standalone .exe file
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def install_pyinstaller():
    """Install PyInstaller if not already installed"""
    try:
        import PyInstaller
        print("✅ PyInstaller is already installed")
        return True
    except ImportError:
        print("📦 Installing PyInstaller...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
            print("✅ PyInstaller installed successfully")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install PyInstaller: {e}")
            return False

def create_spec_file():
    """Create PyInstaller spec file for advanced configuration"""
    spec_content = '''# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['cpu_monitor_app.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('config.json', '.'),
        ('pubg_icon.ico', '.'),
    ],
    hiddenimports=[
        'psutil',
        'matplotlib',
        'matplotlib.backends.backend_tkagg',
        'matplotlib.backends._backend_agg',
        'matplotlib.figure',
        'matplotlib.pyplot',
        'numpy',
        'numpy._core',
        'numpy._core._multiarray_umath',
        'numpy._core._multiarray_tests',
        'numpy.core._multiarray_umath',
        'numpy.random._common',
        'numpy.random.bit_generator',
        'numpy.random._bounded_integers',
        'numpy.random.mtrand',
        'numpy.random._mt19937',
        'numpy.random._pcg64',
        'numpy.random._philox',
        'numpy.random._sfc64',
        'PIL',
        'PIL._tkinter_finder',
        'tkinter',
        'tkinter.ttk',
        'tkinter.messagebox',
        'tkinter.filedialog',
        'collections',
        'threading',
        'subprocess',
        'json',
        'datetime',
        'pathlib',
        'tempfile',
        'glob',
        'platform',
        'webbrowser',
        'time',
        'os',
        'sys',
        'shutil',
        'random',
        're',
        'queue',
        'socket',
        'ssl',
        'urllib',
        'urllib.request',
        'http',
        'http.client'
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        'test',
        'tests',
        'testing',
        'unittest',
        'pdb',
        'pydoc',
        'doctest',
        'difflib'
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='PUBG_Performance_Optimizer',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Set to False for windowed app
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='pubg_icon.ico',  # PUBG custom icon
    version_file=None,
)
'''
    
    with open('PUBG_Performance_Optimizer.spec', 'w', encoding='utf-8') as f:
        f.write(spec_content)
    print("✅ Created PyInstaller spec file")

def create_version_info():
    """Create version info file for the executable"""
    version_info = '''# UTF-8
#
# For more details about fixed file info 'ffi' see:
# http://msdn.microsoft.com/en-us/library/ms646997.aspx
VSVersionInfo(
  ffi=FixedFileInfo(
    filevers=(3,0,0,0),
    prodvers=(3,0,0,0),
    mask=0x3f,
    flags=0x0,
    OS=0x40004,
    fileType=0x1,
    subtype=0x0,
    date=(0, 0)
    ),
  kids=[
    StringFileInfo(
      [
      StringTable(
        u'040904B0',
        [StringStruct(u'CompanyName', u'Ahmed Elnakieb'),
        StringStruct(u'FileDescription', u'PUBG Performance Optimizer - Gaming Edition'),
        StringStruct(u'FileVersion', u'3.0.0.0'),
        StringStruct(u'InternalName', u'PUBG_Performance_Optimizer'),
        StringStruct(u'LegalCopyright', u'© 2024 Ahmed Elnakieb. All rights reserved.'),
        StringStruct(u'OriginalFilename', u'PUBG_Performance_Optimizer.exe'),
        StringStruct(u'ProductName', u'PUBG Performance Optimizer'),
        StringStruct(u'ProductVersion', u'3.0.0.0')])
      ]), 
    VarFileInfo([VarStruct(u'Translation', [1033, 1200])])
  ]
)
'''
    
    with open('version_info.txt', 'w', encoding='utf-8') as f:
        f.write(version_info)
    print("✅ Created version info file")

def build_executable():
    """Build the executable using PyInstaller"""
    print("🔨 Building executable...")
    
    # Build command - simplified when using spec file
    cmd = [
        'pyinstaller',
        '--clean',
        '--noconfirm',
        'PUBG_Performance_Optimizer.spec'
    ]
    
    try:
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print("✅ Executable built successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed with error: {e}")
        print(f"Error output: {e.stderr}")
        return False
    except FileNotFoundError:
        print("❌ PyInstaller not found. Please install it first.")
        return False

def copy_additional_files():
    """Copy additional files to dist folder"""
    print("📂 Copying additional files to dist folder...")
    
    files_to_copy = [
        'config.json',
        'pubg_icon.ico',
        'install.bat',
        'run_portable.bat'
    ]
    
    for file in files_to_copy:
        if os.path.exists(file):
            try:
                shutil.copy2(file, os.path.join('dist', file))
                print(f"✅ Copied {file} to dist folder")
            except Exception as e:
                print(f"❌ Failed to copy {file}: {e}")
        else:
            print(f"⚠️  {file} not found, skipping...")

def main():
    """Main build function"""
    print("🎮 PUBG Performance Optimizer - Build Script")
    print("=" * 50)
    
    # Install PyInstaller if needed
    if not install_pyinstaller():
        print("❌ Failed to install PyInstaller. Cannot proceed with build.")
        return 1
    
    # Create spec file
    create_spec_file()
    
    # Create version info
    create_version_info()
    
    # Build the executable
    if not build_executable():
        print("❌ Build process failed.")
        return 1
    
    # Copy additional files
    copy_additional_files()
    
    print("\n🎉 Build completed successfully!")
    print("📁 Executable location: dist/PUBG_Performance_Optimizer.exe")
    print("💡 To run the application, double-click the executable or use run_portable.bat")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())