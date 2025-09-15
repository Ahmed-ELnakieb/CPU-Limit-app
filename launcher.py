#!/usr/bin/env python3
"""
CPU Monitor & Limiter - Application Launcher
Handles dependency installation and application startup
"""

import sys
import subprocess
import importlib
import os

def check_and_install_dependencies():
    """Check for required packages and install if missing"""
    required_packages = {
        'psutil': 'psutil==5.9.6',
        'matplotlib': 'matplotlib==3.8.2',
        'numpy': 'numpy==1.24.3',
        'PIL': 'Pillow==10.1.0'
    }
    
    missing_packages = []
    
    for package, pip_name in required_packages.items():
        try:
            importlib.import_module(package)
            print(f"✓ {package} is installed")
        except ImportError:
            print(f"✗ {package} is missing")
            missing_packages.append(pip_name)
    
    if missing_packages:
        print(f"\nInstalling missing packages: {', '.join(missing_packages)}")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_packages)
            print("✓ All dependencies installed successfully!")
        except subprocess.CalledProcessError as e:
            print(f"✗ Failed to install dependencies: {e}")
            print("Please install manually using: pip install -r requirements.txt")
            return False
    
    return True

def check_admin_privileges():
    """Check if running with administrator privileges (Windows)"""
    if sys.platform == "win32":
        try:
            import ctypes
            return ctypes.windll.shell32.IsUserAnAdmin()
        except:
            return False
    return True

def main():
    """Main launcher function"""
    print("CPU Monitor & Limiter Pro - Launcher")
    print("=" * 40)
    
    # Check admin privileges
    if not check_admin_privileges():
        print("⚠️  Warning: Running without administrator privileges.")
        print("   Some CPU limiting features may not work properly.")
        print("   Consider running as administrator for full functionality.\n")
    
    # Check and install dependencies
    if not check_and_install_dependencies():
        input("Press Enter to exit...")
        return
    
    print("\n🚀 Starting CPU Monitor & Limiter Pro...")
    
    try:
        # Import and run the main application
        from cpu_monitor_app import main as app_main
        app_main()
    except ImportError as e:
        print(f"✗ Failed to import application: {e}")
        print("Make sure cpu_monitor_app.py is in the same directory.")
    except Exception as e:
        print(f"✗ Application error: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()