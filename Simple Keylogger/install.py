#!/usr/bin/env python3
"""
Installation script for Simple Keylogger
Educational Project - Use Ethically and Responsibly

This script helps set up the keylogger project with proper dependencies.
"""

import os
import sys
import subprocess
import platform

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python 3.7 or higher is required.")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
    return True

def install_dependencies():
    """Install required Python packages"""
    print("\n📦 Installing dependencies...")
    
    try:
        # Install from requirements.txt
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def install_optional_dependencies():
    """Install optional dependencies for enhanced functionality"""
    print("\n📦 Installing optional dependencies...")
    
    optional_packages = [
        "psutil",  # For process information
        "pywin32",  # For Windows-specific features
        "keyboard"  # For emergency stop functionality
    ]
    
    for package in optional_packages:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✅ {package} installed successfully!")
        except subprocess.CalledProcessError:
            print(f"⚠️  {package} installation failed (optional)")

def create_directories():
    """Create necessary directories"""
    print("\n📁 Creating directories...")
    
    directories = ["logs"]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✅ Created directory: {directory}")
        else:
            print(f"📁 Directory already exists: {directory}")

def check_permissions():
    """Check and set up permissions"""
    print("\n🔐 Checking permissions...")
    
    # Check if running as administrator on Windows
    if platform.system() == "Windows":
        try:
            import ctypes
            is_admin = ctypes.windll.shell32.IsUserAnAdmin()
            if is_admin:
                print("✅ Running as administrator")
            else:
                print("⚠️  Not running as administrator")
                print("   Some features may not work properly")
                print("   Consider running as administrator for full functionality")
        except:
            print("⚠️  Could not check administrator status")
    
    # Create permission file
    from config import get_permission_file_path
    permission_file = get_permission_file_path()
    
    if os.path.exists(permission_file):
        print("✅ Permission file already exists")
    else:
        print("📝 Permission file will be created when you first run the keylogger")

def run_tests():
    """Run basic tests to verify installation"""
    print("\n🧪 Running basic tests...")
    
    try:
        # Test imports
        import config
        import utils
        print("✅ Module imports successful")
        
        # Test keylogger import
        import keylogger
        print("✅ Keylogger module loaded")
        
        # Run test script
        subprocess.check_call([sys.executable, "test_keylogger.py"])
        print("✅ All tests passed!")
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except subprocess.CalledProcessError as e:
        print(f"❌ Test error: {e}")
        return False
    
    return True

def print_usage_instructions():
    """Print usage instructions"""
    print("\n" + "="*60)
    print("🎯 SIMPLE KEYLOGGER INSTALLATION COMPLETE")
    print("="*60)
    print("\n📝 Usage Instructions:")
    print("1. Basic usage:")
    print("   python keylogger.py")
    print("\n2. Custom log file:")
    print("   python keylogger.py --log-file my_log.txt")
    print("\n3. Add to startup (Windows):")
    print("   python keylogger.py --startup")
    print("\n4. Run tests:")
    print("   python test_keylogger.py")
    print("\n5. Demo mode:")
    print("   python test_keylogger.py --demo")
    print("\n⚠️  ETHICAL CONSIDERATIONS:")
    print("- This tool is for EDUCATIONAL PURPOSES ONLY")
    print("- NEVER use without explicit permission")
    print("- NEVER use for malicious purposes")
    print("- RESPECT privacy and legal boundaries")
    print("\n🛑 Emergency stop: Ctrl+Alt+K")
    print("⏹️  Normal stop: Ctrl+C")
    print("="*60)

def main():
    """Main installation function"""
    print("🚀 Installing Simple Keylogger")
    print("Educational Project - Use Ethically and Responsibly")
    print("="*60)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Installation failed due to dependency issues")
        sys.exit(1)
    
    # Install optional dependencies
    install_optional_dependencies()
    
    # Create directories
    create_directories()
    
    # Check permissions
    check_permissions()
    
    # Run tests
    if not run_tests():
        print("❌ Installation failed due to test failures")
        sys.exit(1)
    
    # Print usage instructions
    print_usage_instructions()
    
    print("\n✅ Installation completed successfully!")
    print("You can now run the keylogger using: python keylogger.py")

if __name__ == "__main__":
    main() 