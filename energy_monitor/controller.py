"""
Main Application Controller
Orchestrates the energy monitoring application components
"""

import threading
import time
from monitor import SystemMonitor
from energy_calculator import EnergyCalculator
from data_collector import DataCollector
from alerts import AlertManager


class EnergyMonitorController:
    """
    Main controller that coordinates all components
    Manages monitoring, calculations, and data collection
    """
    
    def __init__(self, sampling_interval=2):
        """
        Initialize the controller
        
        Args:
            sampling_interval: int - Time between samples in seconds
        """
        self.sampling_interval = sampling_interval
        
        # Initialize components
        self.monitor = SystemMonitor()
        self.energy_calculator = EnergyCalculator()
        self.data_collector = DataCollector(max_samples=3600)  # 1 hour at 1Hz
        self.alert_manager = AlertManager()
        
        # Monitoring state
        self.is_monitoring = False
        self.monitoring_thread = None
        self.start_time = None
        self.elapsed_time = 0
    
    def start_monitoring(self):
        """Start the monitoring thread"""
        if not self.is_monitoring:
            self.is_monitoring = True
            self.start_time = time.time()
            self.monitoring_thread = threading.Thread(target=self._monitoring_loop, daemon=True)
            self.monitoring_thread.start()
    
    def stop_monitoring(self):
        """Stop the monitoring thread"""
        self.is_monitoring = False
        if self.monitoring_thread:
            self.monitoring_thread.join(timeout=5)
    
    def _monitoring_loop(self):
        """Main monitoring loop - runs in separate thread"""
        while self.is_monitoring:
            try:
                # Get all system metrics
                metrics = self.monitor.get_all_metrics()
                
                # Calculate elapsed time
                self.elapsed_time = time.time() - self.start_time
                
                # Get resource usage
                cpu = metrics['cpu_percent']
                memory = metrics['memory']['percent']
                disk = metrics['disk']['percent']
                
                # Add sample to energy calculator
                self.energy_calculator.add_sample(
                    cpu, memory, self.elapsed_time, disk
                )
                
                # Create estimated power
                power = self.energy_calculator.estimate_instantaneous_power(
                    cpu, memory, disk
                )
                
                # Collect data
                self.data_collector.add_data_point(
                    metrics['timestamp'],
                    cpu,
                    memory,
                    disk,
                    power,
                    metrics['top_processes']
                )
                
                # Small delay between samples
                time.sleep(self.sampling_interval)
            
            except Exception as e:
                print(f"Error in monitoring loop: {e}")
                time.sleep(1)
    
    def get_current_stats(self):
        """
        Get current statistics for display
        
        Returns: dict with current metrics and calculations
        """
        if not self.data_collector.timestamps:
            return None
        
        data = self.data_collector.get_all_data()
        
        if not data['power_consumption']:
            return None
        
        # Get latest values
        cpu = data['cpu_usage'][-1] if data['cpu_usage'] else 0
        memory = data['memory_usage'][-1] if data['memory_usage'] else 0
        disk = data['disk_usage'][-1] if data['disk_usage'] else 0
        power = data['power_consumption'][-1] if data['power_consumption'] else 0
        
        # Calculate energy using Simpson's Rule
        total_energy = self.energy_calculator.calculate_total_energy()
        
        # Get statistics
        stats_dict = self.energy_calculator.get_statistics()
        
        # Check alerts
        alerts = self.alert_manager.check_alerts(cpu, memory, power)
        
        # Calculate energy score
        energy_score = self.alert_manager.calculate_energy_saving_score(
            cpu, memory, power
        )
        
        # Get top energy consumers
        processes = self.alert_manager.get_top_energy_consumers(
            data['top_processes'][-1] if data['top_processes'] else []
        )
        
        return {
            'cpu': cpu,
            'memory': memory,
            'disk': disk,
            'power': power,
            'total_energy': total_energy,
            'avg_power': stats_dict['average_power_w'],
            'peak_power': stats_dict['peak_power_w'],
            'min_power': stats_dict['min_power_w'],
            'energy_score': energy_score,
            'energy_score_desc': self.alert_manager.get_score_description(energy_score),
            'alerts': alerts['alerts'],
            'alert_severity': alerts['severity'],
            'top_processes': processes,
            'elapsed_time': self.elapsed_time,
            'samples': stats_dict['samples_count']
        }
    
    def get_historical_data(self):
        """
        Get historical data for graphing
        
        Returns: dict with time series data
        """
        return self.data_collector.get_all_data()
    
    def get_suggestions(self):
        """
        Get energy-saving suggestions based on current usage
        
        Returns: list of suggestion strings
        """
        stats = self.get_current_stats()
        if not stats:
            return ["Starting monitoring... No suggestions yet"]
        
        return self.alert_manager.get_suggestions(
            stats['cpu'],
            stats['memory'],
            stats['power']
        )
    
    def export_data(self, filename):
        """
        Export collected data to CSV
        
        Args:
            filename: str - Output file path
        
        Returns: bool - Success status
        """
        return self.data_collector.export_to_csv(filename)
    
    def reset_data(self):
        """Reset all collected data"""
        self.data_collector.clear_data()
        self.energy_calculator.reset()
        self.start_time = time.time()
        self.elapsed_time = 0
    
    def set_alert_threshold(self, metric, value):
        """
        Set custom alert threshold
        
        Args:
            metric: str - Metric name
            value: float - Threshold value
        """
        self.alert_manager.set_threshold(metric, value)
    
    def get_statistics(self):
        """Get comprehensive statistics"""
        return self.data_collector.get_statistics()
