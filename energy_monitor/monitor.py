"""
System Resource Monitoring Module
Monitors CPU, RAM, and disk usage using psutil
"""

import psutil
from datetime import datetime


class SystemMonitor:
    """Monitors system resource usage in real-time"""
    
    def __init__(self):
        """Initialize the system monitor"""
        self.cpu_percent = 0
        self.memory_percent = 0
        self.disk_percent = 0
        self.timestamp = None
        self.cpu_count = psutil.cpu_count()
        self.memory_total = psutil.virtual_memory().total
    
    def get_cpu_usage(self):
        """
        Get current CPU usage percentage
        Returns: float - CPU usage percentage (0-100)
        """
        self.cpu_percent = psutil.cpu_percent(interval=1)
        return self.cpu_percent
    
    def get_memory_usage(self):
        """
        Get current memory usage percentage and details
        Returns: dict with percentage and total/available memory
        """
        memory = psutil.virtual_memory()
        self.memory_percent = memory.percent
        return {
            'percent': memory.percent,
            'used': memory.used,
            'available': memory.available,
            'total': memory.total
        }
    
    def get_disk_usage(self, path='/'):
        """
        Get disk usage percentage
        Args:
            path: str - disk path to monitor (default: root)
        Returns: dict with disk usage information
        """
        disk = psutil.disk_usage(path)
        self.disk_percent = disk.percent
        return {
            'percent': disk.percent,
            'used': disk.used,
            'free': disk.free,
            'total': disk.total
        }
    
    def get_top_processes(self, n=5):
        """
        Get top N processes by CPU and memory usage
        Args:
            n: int - number of top processes to return
        Returns: list of tuples (process_name, pid, cpu%, memory%)
        """
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
            try:
                pinfo = proc.as_dict(attrs=['pid', 'name', 'cpu_percent', 'memory_percent'])
                processes.append(pinfo)
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
        
        # Sort by CPU usage and return top N
        processes_by_cpu = sorted(processes, key=lambda x: x['cpu_percent'], reverse=True)
        return processes_by_cpu[:n]
    
    def get_all_metrics(self):
        """
        Get all system metrics at once
        Returns: dict with all metrics and timestamp
        """
        self.timestamp = datetime.now()
        return {
            'timestamp': self.timestamp,
            'cpu_percent': self.get_cpu_usage(),
            'memory': self.get_memory_usage(),
            'disk': self.get_disk_usage(),
            'top_processes': self.get_top_processes(5)
        }
