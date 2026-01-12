"""
Setup and Installation Helper Script
Checks dependencies and system requirements
"""

import sys
import subprocess
import platform


def check_python_version():
    """Check if Python version is compatible"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python 3.8+ required. Current version: {version.major}.{version.minor}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
    return True


def check_platform():
    """Check operating system"""
    print("\nChecking platform...")
    os_name = platform.system()
    print(f"Operating System: {os_name}")
    
    if os_name != "Windows":
        print("⚠️  Warning: Some features (volume/brightness control) work best on Windows")
    else:
        print("✅ Windows detected - full functionality available")
    
    return True


def install_requirements():
    """Install required packages"""
    print("\nInstalling requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {e}")
        return False


def check_camera():
    """Check if camera is available"""
    print("\nChecking camera availability...")
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✅ Camera detected and accessible")
            cap.release()
            return True
        else:
            print("❌ Camera not accessible")
            return False
    except ImportError:
        print("⚠️  OpenCV not installed yet - will check after installation")
        return True


def main():
    """Main setup function"""
    print("=" * 60)
    print("Hand Gesture Control System - Setup")
    print("=" * 60)
    
    checks = []
    
    # Check Python version
    checks.append(check_python_version())
    
    # Check platform
    checks.append(check_platform())
    
    # Ask user if they want to install requirements
    print("\n" + "=" * 60)
    response = input("Install requirements now? (y/n): ").lower()
    
    if response == 'y':
        checks.append(install_requirements())
        
        # Check camera after installation
        checks.append(check_camera())
    
    # Summary
    print("\n" + "=" * 60)
    print("Setup Summary")
    print("=" * 60)
    
    if all(checks):
        print("✅ Setup completed successfully!")
        print("\nYou can now run the application with:")
        print("    python main.py")
    else:
        print("⚠️  Setup completed with warnings")
        print("Please resolve the issues above before running the application")
    
    print("\nFor help, see README.md")
    print("=" * 60)


if __name__ == "__main__":
    main()
