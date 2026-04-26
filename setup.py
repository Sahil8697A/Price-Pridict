"""
Automated Setup Script
Run this file to set up the project automatically
"""

import os
import sys
import subprocess

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def check_python_version():
    """Check if Python version is compatible"""
    print_header("Checking Python Version")
    
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Error: Python 3.8 or higher is required!")
        return False
    
    print("✅ Python version is compatible!")
    return True

def create_directories():
    """Create necessary directories"""
    print_header("Creating Directory Structure")
    
    directories = [
        'data/raw',
        'data/processed',
        'models/saved_models',
        'models/product_images',
        'src',
        'notebooks'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✅ Created: {directory}")
    
    return True

def install_dependencies():
    """Install required packages"""
    print_header("Installing Dependencies")
    
    print("This may take a few minutes...")
    
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "--upgrade", "pip"
        ])
        print("✅ pip upgraded")
        
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ All dependencies installed!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def verify_installation():
    """Verify all packages are installed correctly"""
    print_header("Verifying Installation")
    
    required_packages = [
        'numpy',
        'pandas',
        'sklearn',
        'cv2',
        'matplotlib',
        'joblib'
    ]
    
    all_installed = True
    
    for package in required_packages:
        try:
            if package == 'cv2':
                __import__('cv2')
            elif package == 'sklearn':
                __import__('sklearn')
            else:
                __import__(package)
            print(f"✅ {package} installed")
        except ImportError:
            print(f"❌ {package} NOT installed")
            all_installed = False
    
    return all_installed

def train_initial_model():
    """Train the initial model"""
    print_header("Training Initial Model")
    
    print("Would you like to train the model now? (y/n): ", end='')
    choice = input().strip().lower()
    
    if choice == 'y':
        try:
            print("\nTraining model... This may take a minute...")
            subprocess.check_call([sys.executable, "src/model_training.py"])
            print("✅ Model trained successfully!")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ Error training model: {e}")
            return False
    else:
        print("⚠️  Model training skipped. Run 'python src/model_training.py' later.")
        return True

def main():
    """Main setup function"""
    print_header("Product Price Predictor - Setup")
    print("This script will set up your environment automatically.")
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create directories
    if not create_directories():
        print("❌ Failed to create directories")
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Failed to install dependencies")
        print("Try manually: pip install -r requirements.txt")
        sys.exit(1)
    
    # Verify installation
    if not verify_installation():
        print("⚠️  Some packages may not be installed correctly")
        print("Try: pip install --upgrade -r requirements.txt")
    
    # Train model
    train_initial_model()
    
    # Final message
    print_header("Setup Complete!")
    print("""
🎉 Your environment is ready!

Next steps:
1. If you skipped training, run: python src/model_training.py
2. Start the application: python app.py
3. Read README.md for detailed instructions

Enjoy predicting prices! 🚀
    """)

if __name__ == "__main__":
    main()