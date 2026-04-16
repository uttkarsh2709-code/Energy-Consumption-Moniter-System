"""
Energy Monitor - Setup & Installation Script
Automated setup for the Energy Consumption Monitoring Application

This script:
1. Checks Python version
2. Creates virtual environment (optional)
3. Installs dependencies
4. Validates installation
5. Runs tests
6. Launches application

Run: python setup.py
"""

import os
import sys
import subprocess
import platform


class Setup:
    """Installation and setup automation"""
    
    def __init__(self):
        self.platform = platform.system()
        self.python_version = sys.version_info
        self.venv_path = None
    
    def print_header(self, text):
        """Print formatted header"""
        print("\n" + "="*70)
        print(f"  {text}")
        print("="*70)
    
    def print_success(self, text):
        """Print success message"""
        print(f"  ✓ {text}")
    
    def print_error(self, text):
        """Print error message"""
        print(f"  ✗ {text}")
    
    def print_info(self, text):
        """Print info message"""
        print(f"  ℹ {text}")
    
    def check_python_version(self):
        """Verify Python version is 3.7+"""
        self.print_header("Step 1: Checking Python Version")
        
        version_str = f"{self.python_version.major}.{self.python_version.minor}"
        
        if self.python_version.major >= 3 and self.python_version.minor >= 7:
            self.print_success(f"Python {version_str} (Required: 3.7+)")
            return True
        else:
            self.print_error(f"Python {version_str} (Required: 3.7+)")
            self.print_info("Download Python 3.9+ from python.org")
            return False
    
    def create_virtual_environment(self):
        """Create virtual environment (optional)"""
        self.print_header("Step 2: Virtual Environment Setup")
        
        response = input("  Create virtual environment? (recommended) [y/n]: ").strip().lower()
        
        if response == 'y':
            venv_name = "venv"
            
            try:
                if os.path.exists(venv_name):
                    self.print_info(f"Virtual environment '{venv_name}' already exists")
                else:
                    self.print_info(f"Creating virtual environment...")
                    subprocess.run([sys.executable, "-m", "venv", venv_name], check=True)
                    self.print_success(f"Virtual environment created: {venv_name}/")
                
                self.venv_path = venv_name
                return True
            
            except Exception as e:
                self.print_error(f"Failed to create virtual environment: {e}")
                return False
        else:
            self.print_info("Skipping virtual environment (using system Python)")
            return True
    
    def install_dependencies(self):
        """Install required packages"""
        self.print_header("Step 3: Installing Dependencies")
        
        packages = [
            "psutil>=5.9.0",
            "matplotlib>=3.5.0",
            "numpy>=1.21.0"
        ]
        
        try:
            pip_cmd = [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"]
            
            self.print_info("Installing packages from requirements.txt...")
            self.print_info("This may take 2-5 minutes...")
            
            process = subprocess.run(pip_cmd, capture_output=False, text=True)
            
            if process.returncode == 0:
                self.print_success("All dependencies installed successfully")
                return True
            else:
                self.print_error("Dependency installation failed")
                return False
        
        except Exception as e:
            self.print_error(f"Installation error: {e}")
            return False
    
    def validate_installation(self):
        """Verify all packages are installed"""
        self.print_header("Step 4: Validating Installation")
        
        packages = {
            "psutil": "System monitoring",
            "matplotlib": "Graph visualization",
            "numpy": "Numerical computation"
        }
        
        all_valid = True
        
        for package, description in packages.items():
            try:
                __import__(package)
                self.print_success(f"{package} ({description})")
            except ImportError:
                self.print_error(f"{package} ({description})")
                all_valid = False
        
        if all_valid:
            self.print_success("All packages validated!")
        
        return all_valid
    
    def run_tests(self):
        """Run Simpson's Rule tests"""
        self.print_header("Step 5: Running Simpson's Rule Tests")
        
        response = input("  Run Simpson's Rule validation? [y/n]: ").strip().lower()
        
        if response == 'y':
            try:
                self.print_info("Running test suite...")
                subprocess.run([sys.executable, "test_simpsons_rule.py"], check=True)
                self.print_success("Tests completed successfully")
                return True
            except Exception as e:
                self.print_error(f"Test execution failed: {e}")
                return False
        else:
            self.print_info("Skipping tests")
            return True
    
    def launch_application(self):
        """Launch the energy monitor"""
        self.print_header("Step 6: Ready to Launch!")
        
        self.print_info("Setup completed successfully!")
        print()
        print("  Next steps:")
        print("  1. Main application:      python main.py")
        print("  2. Run examples:          python examples.py")
        print("  3. Read documentation:    README.md")
        print()
        
        response = input("  Launch Energy Monitor now? [y/n]: ").strip().lower()
        
        if response == 'y':
            try:
                self.print_info("Starting Energy Monitor...")
                subprocess.run([sys.executable, "main.py"])
                return True
            except Exception as e:
                self.print_error(f"Failed to launch application: {e}")
                return False
        else:
            self.print_info("You can launch later with: python main.py")
            return True
    
    def run(self):
        """Execute setup process"""
        print("\n" + "="*70)
        print("  Energy Consumption Monitor - Setup & Installation")
        print("="*70)
        print(f"\n  Platform: {self.platform}")
        print(f"  Python: {self.python_version.major}.{self.python_version.minor}.{self.python_version.micro}")
        print(f"  Working Directory: {os.getcwd()}")
        
        # Step 1: Check Python
        if not self.check_python_version():
            self.print_header("Setup Failed")
            print("Please install Python 3.7 or higher")
            return False
        
        # Step 2: Virtual environment
        self.create_virtual_environment()
        
        # Step 3: Install dependencies
        if not self.install_dependencies():
            self.print_header("Setup Failed")
            return False
        
        # Step 4: Validate
        if not self.validate_installation():
            self.print_header("Validation Failed")
            return False
        
        # Step 5: Tests
        self.run_tests()
        
        # Step 6: Launch
        self.launch_application()
        
        self.print_header("Setup Complete!")
        self.print_success("Energy Monitor is ready to use!")
        
        return True


def main():
    """Main entry point"""
    try:
        setup = Setup()
        success = setup.run()
        
        sys.exit(0 if success else 1)
    
    except KeyboardInterrupt:
        print("\n\nSetup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\nFatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
