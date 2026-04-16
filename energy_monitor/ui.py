"""
GUI Module
Tkinter-based user interface for the Energy Consumption Monitoring Application
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import threading


class EnergyMonitorGUI:
    """
    Main GUI application for energy monitoring
    Displays real-time metrics, graphs, and suggestions
    """
    
    # Color scheme for light mode (default)
    LIGHT_COLORS = {
        'bg': '#f0f0f0',
        'fg': '#000000',
        'frame_bg': '#ffffff',
        'text_bg': '#ffffff',
        'accent': '#2196F3',
        'warning': '#FF9800',
        'critical': '#F44336',
        'success': '#4CAF50'
    }
    
    # Color scheme for dark mode
    DARK_COLORS = {
        'bg': '#1e1e1e',
        'fg': '#ffffff',
        'frame_bg': '#2d2d2d',
        'text_bg': '#3d3d3d',
        'accent': '#64B5F6',
        'warning': '#FFB74D',
        'critical': '#EF5350',
        'success': '#81C784'
    }
    
    def __init__(self, root, controller):
        """
        Initialize the GUI
        
        Args:
            root: tk.Tk - Root window
            controller: EnergyMonitorController - Application controller
        """
        self.root = root
        self.controller = controller
        self.dark_mode = False
        self.colors = self.LIGHT_COLORS.copy()
        
        # Setup window
        self.root.title("Energy Consumption Monitor - Green Computing Dashboard")
        self.root.geometry("1400x900")
        self.root.minsize(1000, 700)
        
        # Configure style
        self.setup_styles()
        
        # Create main UI
        self.create_widgets()
        
        # Update values periodically
        self.update_display()
    
    def setup_styles(self):
        """Setup tkinter styles"""
        self.style = ttk.Style()
        self.update_theme()
    
    def update_theme(self):
        """Update theme colors"""
        self.colors = self.DARK_COLORS if self.dark_mode else self.LIGHT_COLORS
        
        self.style.theme_use('clam')
        self.style.configure('TLabel', background=self.colors['bg'], foreground=self.colors['fg'])
        self.style.configure('TFrame', background=self.colors['bg'])
        self.style.configure('TButton', background=self.colors['frame_bg'])
        
        if self.root.winfo_exists():
            self.root.configure(bg=self.colors['bg'])
    
    def create_widgets(self):
        """Create all GUI widgets"""
        # Main container
        main_container = ttk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Top control panel
        control_frame = ttk.Frame(main_container)
        control_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Label(control_frame, text="Energy Monitor", font=("Arial", 18, "bold")).pack(side=tk.LEFT)
        
        ttk.Button(control_frame, text="Toggle Dark Mode", 
                  command=self.toggle_dark_mode).pack(side=tk.RIGHT, padx=5)
        ttk.Button(control_frame, text="Export Data", 
                  command=self.export_data).pack(side=tk.RIGHT, padx=5)
        ttk.Button(control_frame, text="Reset Data", 
                  command=self.reset_data).pack(side=tk.RIGHT, padx=5)
        
        # Paned window for layout
        paned = ttk.PanedWindow(main_container, orient=tk.HORIZONTAL)
        paned.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Left panel: Metrics
        left_frame = ttk.Frame(paned)
        paned.add(left_frame, weight=1)
        self.create_metrics_panel(left_frame)
        
        # Right panel: Graph and info
        right_frame = ttk.Frame(paned)
        paned.add(right_frame, weight=2)
        self.create_graph_panel(right_frame)
    
    def create_metrics_panel(self, parent):
        """Create the metrics display panel"""
        # Current metrics frame
        metrics_labelframe = ttk.LabelFrame(parent, text="Current Metrics", padding=10)
        metrics_labelframe.pack(fill=tk.BOTH, expand=False, pady=5)
        
        # CPU
        ttk.Label(metrics_labelframe, text="CPU Usage:", font=("Arial", 10, "bold")).pack(anchor=tk.W)
        self.cpu_label = ttk.Label(metrics_labelframe, text="0.0%", font=("Arial", 14))
        self.cpu_label.pack(anchor=tk.W, padx=20)
        self.cpu_progress = ttk.Progressbar(metrics_labelframe, length=200, mode='determinate')
        self.cpu_progress.pack(anchor=tk.W, padx=20, fill=tk.X, pady=(0, 10))
        
        # Memory
        ttk.Label(metrics_labelframe, text="Memory Usage:", font=("Arial", 10, "bold")).pack(anchor=tk.W)
        self.memory_label = ttk.Label(metrics_labelframe, text="0.0%", font=("Arial", 14))
        self.memory_label.pack(anchor=tk.W, padx=20)
        self.memory_progress = ttk.Progressbar(metrics_labelframe, length=200, mode='determinate')
        self.memory_progress.pack(anchor=tk.W, padx=20, fill=tk.X, pady=(0, 10))
        
        # Disk
        ttk.Label(metrics_labelframe, text="Disk Usage:", font=("Arial", 10, "bold")).pack(anchor=tk.W)
        self.disk_label = ttk.Label(metrics_labelframe, text="0.0%", font=("Arial", 14))
        self.disk_label.pack(anchor=tk.W, padx=20)
        self.disk_progress = ttk.Progressbar(metrics_labelframe, length=200, mode='determinate')
        self.disk_progress.pack(anchor=tk.W, padx=20, fill=tk.X, pady=(0, 10))
        
        # Power consumption
        ttk.Label(metrics_labelframe, text="Power Consumption:", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(10, 0))
        self.power_label = ttk.Label(metrics_labelframe, text="0.0 W", font=("Arial", 14, "bold"))
        self.power_label.pack(anchor=tk.W, padx=20)
        
        # Energy stats frame
        energy_labelframe = ttk.LabelFrame(parent, text="Energy Statistics", padding=10)
        energy_labelframe.pack(fill=tk.BOTH, expand=False, pady=5)
        
        ttk.Label(energy_labelframe, text="Total Energy:", font=("Arial", 10, "bold")).pack(anchor=tk.W)
        self.total_energy_label = ttk.Label(energy_labelframe, text="0.0 Wh", font=("Arial", 12))
        self.total_energy_label.pack(anchor=tk.W, padx=20)
        
        ttk.Label(energy_labelframe, text="Avg Power:", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(10, 0))
        self.avg_power_label = ttk.Label(energy_labelframe, text="0.0 W", font=("Arial", 12))
        self.avg_power_label.pack(anchor=tk.W, padx=20)
        
        ttk.Label(energy_labelframe, text="Peak Power:", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(10, 0))
        self.peak_power_label = ttk.Label(energy_labelframe, text="0.0 W", font=("Arial", 12))
        self.peak_power_label.pack(anchor=tk.W, padx=20)
        
        # Energy score frame
        score_labelframe = ttk.LabelFrame(parent, text="Energy Efficiency Score", padding=10)
        score_labelframe.pack(fill=tk.BOTH, expand=False, pady=5)
        
        self.score_label = ttk.Label(score_labelframe, text="--", font=("Arial", 16, "bold"))
        self.score_label.pack(anchor=tk.CENTER, pady=10)
        
        self.score_desc_label = ttk.Label(score_labelframe, text="Calculating...", font=("Arial", 10))
        self.score_desc_label.pack(anchor=tk.CENTER)
        
        # Top processes frame
        processes_labelframe = ttk.LabelFrame(parent, text="Top Processes", padding=10)
        processes_labelframe.pack(fill=tk.BOTH, expand=True, pady=5)
        
        self.processes_text = scrolledtext.ScrolledText(processes_labelframe, height=10, width=40, 
                                                        bg=self.colors['text_bg'], 
                                                        fg=self.colors['fg'],
                                                        font=("Courier", 9))
        self.processes_text.pack(fill=tk.BOTH, expand=True)
        
        # Alerts frame
        alerts_labelframe = ttk.LabelFrame(parent, text="Alerts", padding=10)
        alerts_labelframe.pack(fill=tk.BOTH, expand=True, pady=5)
        
        self.alerts_text = scrolledtext.ScrolledText(alerts_labelframe, height=6, width=40,
                                                     bg=self.colors['text_bg'],
                                                     fg=self.colors['fg'],
                                                     font=("Courier", 9))
        self.alerts_text.pack(fill=tk.BOTH, expand=True)
    
    def create_graph_panel(self, parent):
        """Create the graph and suggestions panel"""
        # Notebook for tabs
        notebook = ttk.Notebook(parent)
        notebook.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Power consumption graph tab
        power_tab = ttk.Frame(notebook)
        notebook.add(power_tab, text="Power Consumption")
        self.create_power_graph(power_tab)
        
        # Resource usage graph tab
        resource_tab = ttk.Frame(notebook)
        notebook.add(resource_tab, text="Resource Usage")
        self.create_resource_graph(resource_tab)
        
        # Suggestions tab
        suggestions_tab = ttk.Frame(notebook)
        notebook.add(suggestions_tab, text="Energy Tips")
        self.create_suggestions_panel(suggestions_tab)
    
    def create_power_graph(self, parent):
        """Create power consumption graph"""
        self.power_figure = Figure(figsize=(8, 5), dpi=100)
        self.power_axis = self.power_figure.add_subplot(111)
        
        canvas = FigureCanvasTkAgg(self.power_figure, master=parent)
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        self.power_canvas = canvas
    
    def create_resource_graph(self, parent):
        """Create resource usage graph"""
        self.resource_figure = Figure(figsize=(8, 5), dpi=100)
        self.resource_axis = self.resource_figure.add_subplot(111)
        
        canvas = FigureCanvasTkAgg(self.resource_figure, master=parent)
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        self.resource_canvas = canvas
    
    def create_suggestions_panel(self, parent):
        """Create energy-saving suggestions panel"""
        self.suggestions_text = scrolledtext.ScrolledText(parent, 
                                                         bg=self.colors['text_bg'],
                                                         fg=self.colors['fg'],
                                                         font=("Arial", 10),
                                                         wrap=tk.WORD)
        self.suggestions_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def update_display(self):
        """Update all display elements periodically"""
        try:
            # Get current data
            stats = self.controller.get_current_stats()
            
            if stats:
                # Update metrics
                self.update_metrics(stats)
                
                # Update graphs
                self.update_graphs()
                
                # Update suggestions
                self.update_suggestions()
        
        except Exception as e:
            print(f"Error updating display: {e}")
        
        # Schedule next update
        self.root.after(1000, self.update_display)
    
    def update_metrics(self, stats):
        """Update metric displays"""
        # CPU
        cpu = stats['cpu']
        self.cpu_label.config(text=f"{cpu:.1f}%")
        self.cpu_progress['value'] = cpu
        
        # Memory
        memory = stats['memory']
        self.memory_label.config(text=f"{memory:.1f}%")
        self.memory_progress['value'] = memory
        
        # Disk
        disk = stats['disk']
        self.disk_label.config(text=f"{disk:.1f}%")
        self.disk_progress['value'] = disk
        
        # Power
        power = stats['power']
        self.power_label.config(text=f"{power:.1f} W")
        
        # Energy stats
        self.total_energy_label.config(text=f"{stats.get('total_energy', 0):.2f} Wh")
        self.avg_power_label.config(text=f"{stats.get('avg_power', 0):.1f} W")
        self.peak_power_label.config(text=f"{stats.get('peak_power', 0):.1f} W")
        
        # Energy score
        score = stats.get('energy_score', 0)
        desc = stats.get('energy_score_desc', 'N/A')
        self.score_label.config(text=f"{score:.1f}/100")
        self.score_desc_label.config(text=desc)
        
        # Alerts
        self.update_alerts_display(stats.get('alerts', []))
        
        # Top processes
        self.update_processes_display(stats.get('top_processes', []))
    
    def update_alerts_display(self, alerts):
        """Update alerts display"""
        self.alerts_text.config(state=tk.NORMAL)
        self.alerts_text.delete(1.0, tk.END)
        
        if alerts:
            for alert in alerts:
                severity = alert.get('severity', 'info')
                message = alert.get('message', '')
                self.alerts_text.insert(tk.END, f"[{severity.upper()}] {message}\n")
        else:
            self.alerts_text.insert(tk.END, "✓ All systems normal")
        
        self.alerts_text.config(state=tk.DISABLED)
    
    def update_processes_display(self, processes):
        """Update top processes display"""
        self.processes_text.config(state=tk.NORMAL)
        self.processes_text.delete(1.0, tk.END)
        
        if processes:
            header = f"{'Process':<25} {'CPU%':>8} {'MEM%':>8}\n"
            self.processes_text.insert(tk.END, header)
            self.processes_text.insert(tk.END, "-" * 42 + "\n")
            
            for proc in processes[:5]:
                name = proc.get('name', 'Unknown')[:24]
                cpu = proc.get('cpu_percent', 0)
                mem = proc.get('memory_percent', 0)
                self.processes_text.insert(tk.END, f"{name:<25} {cpu:>7.1f}% {mem:>7.1f}%\n")
        
        self.processes_text.config(state=tk.DISABLED)
    
    def update_graphs(self):
        """Update graph displays"""
        data = self.controller.get_historical_data()
        
        if data and len(data['timestamps']) > 1:
            # Update power consumption graph
            self.power_axis.clear()
            times = [(t - data['timestamps'][0]).total_seconds() / 60 for t in data['timestamps']]
            self.power_axis.plot(times, data['power_consumption'], linewidth=2, color=self.colors['accent'])
            self.power_axis.fill_between(times, data['power_consumption'], alpha=0.3, color=self.colors['accent'])
            self.power_axis.set_xlabel('Time (minutes)')
            self.power_axis.set_ylabel('Power (W)')
            self.power_axis.set_title('Power Consumption Over Time')
            self.power_axis.grid(True, alpha=0.3)
            self.power_figure.tight_layout()
            self.power_canvas.draw()
            
            # Update resource usage graph
            self.resource_axis.clear()
            self.resource_axis.plot(times, data['cpu_usage'], label='CPU', linewidth=2)
            self.resource_axis.plot(times, data['memory_usage'], label='Memory', linewidth=2)
            self.resource_axis.plot(times, data['disk_usage'], label='Disk', linewidth=2)
            self.resource_axis.set_xlabel('Time (minutes)')
            self.resource_axis.set_ylabel('Usage (%)')
            self.resource_axis.set_title('Resource Usage Over Time')
            self.resource_axis.legend()
            self.resource_axis.grid(True, alpha=0.3)
            self.resource_figure.tight_layout()
            self.resource_canvas.draw()
    
    def update_suggestions(self):
        """Update energy-saving suggestions"""
        suggestions = self.controller.get_suggestions()
        
        self.suggestions_text.config(state=tk.NORMAL)
        self.suggestions_text.delete(1.0, tk.END)
        
        for suggestion in suggestions:
            self.suggestions_text.insert(tk.END, suggestion + "\n\n")
        
        self.suggestions_text.config(state=tk.DISABLED)
    
    def toggle_dark_mode(self):
        """Toggle between light and dark mode"""
        self.dark_mode = not self.dark_mode
        self.update_theme()
        
        # Recreate widgets to apply new theme
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.create_widgets()
    
    def export_data(self):
        """Export data to CSV"""
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if filename:
            if self.controller.export_data(filename):
                messagebox.showinfo("Success", f"Data exported to {filename}")
            else:
                messagebox.showerror("Error", "Failed to export data")
    
    def reset_data(self):
        """Reset collected data"""
        if messagebox.askyesno("Confirm", "Reset all collected data?"):
            self.controller.reset_data()
            messagebox.showinfo("Success", "Data reset successfully")
