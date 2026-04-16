"""
Data Collection Module
Collects system metrics and energy data at fixed time intervals
"""

from datetime import datetime
from collections import deque


class DataCollector:
    """
    Collects historical system and energy data
    Stores data in arrays/lists with configurable size limits
    """
    
    def __init__(self, max_samples=3600):
        """
        Initialize the data collector
        
        Args:
            max_samples: int - Maximum number of samples to keep (default: 3600 for 1 hour at 1Hz)
        """
        self.max_samples = max_samples
        
        # Store data in deques for efficient FIFO operations
        self.timestamps = deque(maxlen=max_samples)
        self.cpu_usage = deque(maxlen=max_samples)
        self.memory_usage = deque(maxlen=max_samples)
        self.disk_usage = deque(maxlen=max_samples)
        self.power_consumption = deque(maxlen=max_samples)
        
        # Store process data
        self.top_processes = deque(maxlen=max_samples)
    
    def add_data_point(self, timestamp, cpu, memory, disk, power, processes=None):
        """
        Add a complete data point
        
        Args:
            timestamp: datetime - Timestamp of measurement
            cpu: float - CPU usage percentage
            memory: float - Memory usage percentage
            disk: float - Disk usage percentage
            power: float - Estimated power consumption in watts
            processes: list - Top processes information
        """
        self.timestamps.append(timestamp)
        self.cpu_usage.append(cpu)
        self.memory_usage.append(memory)
        self.disk_usage.append(disk)
        self.power_consumption.append(power)
        
        if processes:
            self.top_processes.append(processes)
    
    def get_all_data(self):
        """
        Get all collected data as lists
        
        Returns: dict with all data arrays
        """
        return {
            'timestamps': list(self.timestamps),
            'cpu_usage': list(self.cpu_usage),
            'memory_usage': list(self.memory_usage),
            'disk_usage': list(self.disk_usage),
            'power_consumption': list(self.power_consumption),
            'top_processes': list(self.top_processes) if self.top_processes else []
        }
    
    def get_recent_data(self, minutes=5):
        """
        Get data from the last N minutes
        
        Args:
            minutes: int - Number of minutes to retrieve
        
        Returns: dict with filtered data
        """
        if not self.timestamps:
            return None
        
        from datetime import timedelta
        cutoff_time = datetime.now() - timedelta(minutes=minutes)
        
        recent_data = {
            'timestamps': [],
            'cpu_usage': [],
            'memory_usage': [],
            'disk_usage': [],
            'power_consumption': []
        }
        
        for i, ts in enumerate(self.timestamps):
            if ts >= cutoff_time:
                recent_data['timestamps'].append(ts)
                recent_data['cpu_usage'].append(self.cpu_usage[i])
                recent_data['memory_usage'].append(self.memory_usage[i])
                recent_data['disk_usage'].append(self.disk_usage[i])
                recent_data['power_consumption'].append(self.power_consumption[i])
        
        return recent_data
    
    def get_statistics(self):
        """
        Get statistics about collected data
        
        Returns: dict with statistical information
        """
        if not self.cpu_usage:
            return None
        
        import statistics as stats
        
        return {
            'total_samples': len(self.cpu_usage),
            'cpu_avg': stats.mean(self.cpu_usage),
            'cpu_max': max(self.cpu_usage),
            'memory_avg': stats.mean(self.memory_usage),
            'memory_max': max(self.memory_usage),
            'power_avg': stats.mean(self.power_consumption),
            'power_max': max(self.power_consumption),
            'duration_seconds': (self.timestamps[-1] - self.timestamps[0]).total_seconds() if len(self.timestamps) > 1 else 0
        }
    
    def export_to_csv(self, filename):
        """
        Export collected data to CSV file
        
        Args:
            filename: str - Output CSV file path
        
        Returns: bool - True if export successful, False otherwise
        """
        try:
            import csv
            
            with open(filename, 'w', newline='') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow(['Timestamp', 'CPU (%)', 'Memory (%)', 'Disk (%)', 'Power (W)'])
                
                for i, ts in enumerate(self.timestamps):
                    writer.writerow([
                        ts.strftime('%Y-%m-%d %H:%M:%S'),
                        round(self.cpu_usage[i], 2),
                        round(self.memory_usage[i], 2),
                        round(self.disk_usage[i], 2),
                        round(self.power_consumption[i], 2)
                    ])
            
            return True
        except Exception as e:
            print(f"Error exporting data to CSV: {e}")
            return False
    
    def clear_data(self):
        """Clear all collected data"""
        self.timestamps.clear()
        self.cpu_usage.clear()
        self.memory_usage.clear()
        self.disk_usage.clear()
        self.power_consumption.clear()
        self.top_processes.clear()
    
    def get_average_power_last_n_seconds(self, seconds=60):
        """
        Get average power consumption from last N seconds
        
        Args:
            seconds: int - Number of seconds to average
        
        Returns: float - Average power in watts
        """
        if not self.timestamps:
            return 0.0
        
        from datetime import timedelta
        cutoff_time = datetime.now() - timedelta(seconds=seconds)
        
        power_values = []
        for i, ts in enumerate(self.timestamps):
            if ts >= cutoff_time:
                power_values.append(self.power_consumption[i])
        
        if power_values:
            return sum(power_values) / len(power_values)
        return 0.0
