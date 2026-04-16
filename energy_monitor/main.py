"""
Energy Consumption Monitoring Desktop Application
Main entry point - Green Computing Dashboard

This application monitors system resource usage (CPU, RAM, disk) in real-time
and estimates power consumption using numerical integration with Simpson's Rule.

Features:
- Real-time system monitoring using psutil
- Power consumption estimation based on resource metrics
- Simpson's Rule numerical integration for accurate energy calculation
- Dynamic graphing with matplotlib
- Energy-saving suggestions and alerts
- CSV data export capability
- Dark mode UI support

Author: Energy Monitoring Team
Date: 2024
"""

import tkinter as tk
import sys
import threading
from controller import EnergyMonitorController
from ui import EnergyMonitorGUI


class EnergyMonitorApp:
    """Main application class"""
    
    def __init__(self, root):
        """
        Initialize the application
        
        Args:
            root: tk.Tk - Root window
        """
        self.root = root
        self.controller = None
        self.gui = None
        
        self.initialize_app()
    
    def initialize_app(self):
        """Initialize all application components"""
        try:
            # Create controller
            self.controller = EnergyMonitorController(sampling_interval=2)
            
            # Create GUI
            self.gui = EnergyMonitorGUI(self.root, self.controller)
            
            # Start monitoring in background
            self.controller.start_monitoring()
            
            # Handle window close
            self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
            
            print("✓ Energy Monitor Application Started")
            print("✓ Monitoring system resources...")
        
        except Exception as e:
            print(f"✗ Error initializing application: {e}")
            sys.exit(1)
    
    def on_closing(self):
        """Handle application closing"""
        print("\n✓ Shutting down Energy Monitor...")
        
        # Stop monitoring
        if self.controller:
            self.controller.stop_monitoring()
        
        # Close window
        self.root.quit()
        print("✓ Application closed")


def main():
    """Main application entry point"""
    # Create root window
    root = tk.Tk()
    
    # Initialize app
    app = EnergyMonitorApp(root)
    
    # Run application
    root.mainloop()


if __name__ == "__main__":
    main()
