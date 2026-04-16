"""
Alerts and Optimization Suggestions Module
Provides eco-friendly recommendations and alerts for high resource usage
"""


class AlertManager:
    """
    Manages alerts and provides energy-saving suggestions
    Green Computing: Alert on inefficient resource usage
    """
    
    # Threshold configurations
    DEFAULT_THRESHOLDS = {
        'cpu_warning': 70,
        'cpu_critical': 90,
        'memory_warning': 75,
        'memory_critical': 90,
        'power_warning': 80,  # Watts
        'power_critical': 120  # Watts
    }
    
    # Energy-saving suggestions
    ENERGY_SAVING_TIPS = {
        'high_cpu': [
            '🔴 High CPU Usage detected!',
            '💡 Suggestion: Close unnecessary applications and browser tabs',
            '💡 Try: Disable automatic updates and background tasks',
            '💡 Check: Resource-heavy processes in Process Manager',
        ],
        'high_memory': [
            '🔴 High Memory Usage detected!',
            '💡 Suggestion: Restart your applications to clear memory',
            '💡 Try: Reduce number of open browser tabs or windows',
            '💡 Check: Memory leaks in running applications',
        ],
        'high_power': [
            '⚠️  High Power Consumption detected!',
            '💡 Suggestion: Reduce screen brightness',
            '💡 Try: Disable GPU acceleration if not needed',
            '💡 Tip: Enable power saver mode in system settings',
        ],
        'general': [
            '✅ Power Optimization Tips:',
            '💡 Use power saver mode when running on battery',
            '💡 Close unused applications to save energy',
            '💡 Reduce screen brightness slightly for power savings',
            '💡 Set shorter display timeout periods',
            '💡 Enable CPU frequency scaling in BIOS if available',
        ]
    }
    
    def __init__(self):
        """Initialize the alert manager with default thresholds"""
        self.thresholds = self.DEFAULT_THRESHOLDS.copy()
        self.active_alerts = []
    
    def set_threshold(self, metric, value):
        """
        Set custom threshold for a metric
        
        Args:
            metric: str - Metric name (e.g., 'cpu_warning')
            value: float - Threshold value
        """
        if metric in self.thresholds:
            self.thresholds[metric] = value
    
    def check_alerts(self, cpu_percent, memory_percent, power_w):
        """
        Check if any thresholds are exceeded
        
        Args:
            cpu_percent: float - CPU usage percentage
            memory_percent: float - Memory usage percentage
            power_w: float - Power consumption in watts
        
        Returns: dict with active alerts and severity
        """
        self.active_alerts = []
        severity = 'normal'  # normal, warning, critical
        
        # Check CPU
        if cpu_percent >= self.thresholds['cpu_critical']:
            self.active_alerts.append({
                'type': 'cpu',
                'severity': 'critical',
                'message': f'CRITICAL: CPU usage at {cpu_percent:.1f}%',
                'value': cpu_percent
            })
            severity = 'critical'
        elif cpu_percent >= self.thresholds['cpu_warning']:
            self.active_alerts.append({
                'type': 'cpu',
                'severity': 'warning',
                'message': f'WARNING: CPU usage at {cpu_percent:.1f}%',
                'value': cpu_percent
            })
            if severity != 'critical':
                severity = 'warning'
        
        # Check Memory
        if memory_percent >= self.thresholds['memory_critical']:
            self.active_alerts.append({
                'type': 'memory',
                'severity': 'critical',
                'message': f'CRITICAL: Memory usage at {memory_percent:.1f}%',
                'value': memory_percent
            })
            severity = 'critical'
        elif memory_percent >= self.thresholds['memory_warning']:
            self.active_alerts.append({
                'type': 'memory',
                'severity': 'warning',
                'message': f'WARNING: Memory usage at {memory_percent:.1f}%',
                'value': memory_percent
            })
            if severity != 'critical':
                severity = 'warning'
        
        # Check Power
        if power_w >= self.thresholds['power_critical']:
            self.active_alerts.append({
                'type': 'power',
                'severity': 'critical',
                'message': f'CRITICAL: Power draw at {power_w:.1f}W',
                'value': power_w
            })
            severity = 'critical'
        elif power_w >= self.thresholds['power_warning']:
            self.active_alerts.append({
                'type': 'power',
                'severity': 'warning',
                'message': f'WARNING: Power draw at {power_w:.1f}W',
                'value': power_w
            })
            if severity != 'critical':
                severity = 'warning'
        
        return {
            'alerts': self.active_alerts,
            'severity': severity,
            'count': len(self.active_alerts)
        }
    
    def get_suggestions(self, cpu_percent, memory_percent, power_w):
        """
        Get energy-saving suggestions based on current resource usage
        
        Args:
            cpu_percent: float - CPU usage percentage
            memory_percent: float - Memory usage percentage
            power_w: float - Power consumption in watts
        
        Returns: list of suggestion strings
        """
        suggestions = []
        
        if cpu_percent > self.thresholds['cpu_warning']:
            suggestions.extend(self.ENERGY_SAVING_TIPS['high_cpu'])
        
        if memory_percent > self.thresholds['memory_warning']:
            suggestions.extend(self.ENERGY_SAVING_TIPS['high_memory'])
        
        if power_w > self.thresholds['power_warning']:
            suggestions.extend(self.ENERGY_SAVING_TIPS['high_power'])
        
        # If no specific issues, provide general tips
        if not suggestions:
            suggestions = self.ENERGY_SAVING_TIPS['general']
        
        return suggestions
    
    def calculate_energy_saving_score(self, cpu_percent, memory_percent, power_w, 
                                      baseline_cpu=50, baseline_memory=50, baseline_power=80):
        """
        Calculate an energy efficiency score (0-100, higher is better)
        Green Computing metric: Lower resource usage = Higher score
        
        Args:
            cpu_percent: float - Current CPU usage
            memory_percent: float - Current memory usage
            power_w: float - Current power consumption
            baseline_cpu: float - Baseline CPU usage for comparison
            baseline_memory: float - Baseline memory usage
            baseline_power: float - Baseline power consumption
        
        Returns: float - Energy saving score (0-100)
        """
        # Calculate efficiency ratio for each metric
        cpu_efficiency = max(0, 100 - (cpu_percent / baseline_cpu) * 100)
        memory_efficiency = max(0, 100 - (memory_percent / baseline_memory) * 100)
        power_efficiency = max(0, 100 - (power_w / baseline_power) * 100)
        
        # Clamp to 0-100 range
        cpu_efficiency = min(100, max(0, cpu_efficiency))
        memory_efficiency = min(100, max(0, memory_efficiency))
        power_efficiency = min(100, max(0, power_efficiency))
        
        # Weighted average (power consumption is most important for green computing)
        score = (cpu_efficiency * 0.25 + memory_efficiency * 0.25 + power_efficiency * 0.5)
        
        return score
    
    def get_score_description(self, score):
        """
        Get a description for the energy saving score
        
        Args:
            score: float - Energy saving score (0-100)
        
        Returns: str - Description of the score
        """
        if score >= 90:
            return "🌱 Excellent - Minimal energy consumption"
        elif score >= 75:
            return "🌿 Good - Efficient energy usage"
        elif score >= 60:
            return "⚡ Fair - Could optimize more"
        elif score >= 40:
            return "🔶 Poor - High resource consumption"
        else:
            return "🔴 Critical - Excessive energy usage"
    
    def get_top_energy_consumers(self, processes, top_n=3):
        """
        Get top energy-consuming processes
        
        Args:
            processes: list - List of process information dicts
            top_n: int - Number of top processes to return
        
        Returns: list of top processes
        """
        if not processes:
            return []
        
        # Sort by combined CPU and memory usage
        sorted_processes = sorted(
            processes,
            key=lambda p: (p.get('cpu_percent', 0) + p.get('memory_percent', 0)),
            reverse=True
        )
        
        return sorted_processes[:top_n]
