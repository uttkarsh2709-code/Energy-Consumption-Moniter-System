"""
Energy Consumption Calculator Module
Implements Simpson's Rule for numerical integration to calculate energy consumption
Green Computing Principles: Estimating power from CPU and memory utilization
"""

import numpy as np


class EnergyCalculator:
    """
    Calculates power consumption and energy usage using numerical integration
    Based on Green Computing principles where power ~ CPU_usage + Memory_usage
    """
    
    # Energy coefficients (in watts per percentage)
    # These are estimation values typical for modern systems
    CPU_POWER_COEFFICIENT = 50  # Base CPU power consumption in watts
    MEMORY_POWER_COEFFICIENT = 3  # Memory power consumption in watts
    DISK_POWER_COEFFICIENT = 5  # Disk power consumption in watts
    BASE_SYSTEM_POWER = 40  # Idle system power in watts
    
    def __init__(self):
        """Initialize the energy calculator"""
        self.total_energy = 0.0  # Total energy in Wh (Watt-hours)
        self.power_samples = []  # Store power measurements
        self.time_samples = []  # Store time points in seconds
    
    def estimate_instantaneous_power(self, cpu_percent, memory_percent, disk_percent=0):
        """
        Estimate instantaneous power consumption based on resource usage
        
        Physics/Green Computing Model:
        Power = Base Power + CPU_coeff * CPU% + Memory_coeff * Memory% + Disk_coeff * Disk%
        
        Args:
            cpu_percent: float - CPU usage percentage (0-100)
            memory_percent: float - Memory usage percentage (0-100)
            disk_percent: float - Disk usage percentage (0-100)
        
        Returns: float - Estimated power in watts
        """
        # Linear approximation: power scales with resource utilization
        cpu_power = (cpu_percent / 100) * self.CPU_POWER_COEFFICIENT
        memory_power = (memory_percent / 100) * self.MEMORY_POWER_COEFFICIENT
        disk_power = (disk_percent / 100) * self.DISK_POWER_COEFFICIENT
        
        total_power = self.BASE_SYSTEM_POWER + cpu_power + memory_power + disk_power
        return total_power
    
    def add_sample(self, cpu_percent, memory_percent, time_seconds, disk_percent=0):
        """
        Add a power consumption sample
        
        Args:
            cpu_percent: float - CPU usage percentage
            memory_percent: float - Memory usage percentage
            time_seconds: float - Time point in seconds (from start)
            disk_percent: float - Disk usage percentage
        """
        power = self.estimate_instantaneous_power(cpu_percent, memory_percent, disk_percent)
        self.power_samples.append(power)
        self.time_samples.append(time_seconds)
    
    def simpsons_rule_integration(self, y_values, time_intervals):
        """
        Apply Simpson's Rule for numerical integration
        
        Simpson's Rule Formula:
        ∫f(x)dx ≈ (h/3) * [f(x₀) + 4*f(x₁) + 2*f(x₂) + 4*f(x₃) + ... + f(xₙ)]
        
        Where:
        - h is the interval width (uniform spacing)
        - The coefficients alternate: 1, 4, 2, 4, 2, ..., 4, 1
        - n must be even for standard Simpson's Rule
        
        Args:
            y_values: list/array - Function values (power in watts)
            time_intervals: list/array - Time points in seconds
        
        Returns: float - Integrated energy in Watt-hours
        """
        n = len(y_values)
        
        # Handle edge cases
        if n < 2:
            return 0.0
        elif n == 2:
            # Trapezoidal rule for 2 points
            h = (time_intervals[1] - time_intervals[0]) / 3600  # Convert to hours
            return h * (y_values[0] + y_values[1]) / 2
        
        # Convert y_values to numpy array for efficient computation
        y = np.array(y_values)
        t = np.array(time_intervals)
        
        # Calculate interval widths (assuming approximately uniform spacing)
        intervals = np.diff(t)
        avg_interval = np.mean(intervals)
        h = avg_interval / 3600  # Convert seconds to hours
        
        # If we have an odd number of points, use Simpson's 3/8 rule for last segment
        if n % 2 == 0:
            # Even number of points - standard Simpson's Rule
            # Coefficients: [1, 4, 2, 4, 2, ..., 4, 1]
            coefficients = np.ones(n)
            coefficients[1:-1:2] = 4  # Odd indices get coefficient 4
            coefficients[2:-1:2] = 2  # Even indices (except first and last) get coefficient 2
            
            energy = (h / 3) * np.sum(coefficients * y)
        else:
            # Odd number of points (even number of intervals)
            # Apply Simpson's Rule for first n-1 points, then trapezoidal for last interval
            coefficients = np.ones(n - 1)
            coefficients[1:-1:2] = 4  # Odd indices get coefficient 4
            coefficients[2:-1:2] = 2  # Even indices (except first and last) get coefficient 2
            
            energy = (h / 3) * np.sum(coefficients * y[:-1])
            # Add last trapezoid
            energy += h * (y[-2] + y[-1]) / 2
        
        return energy
    
    def calculate_total_energy(self):
        """
        Calculate total energy consumed using Simpson's Rule integration
        
        Returns: float - Total energy in Watt-hours (Wh)
        """
        if len(self.power_samples) < 2:
            return 0.0
        
        # Use Simpson's Rule to integrate power over time
        energy_wh = self.simpsons_rule_integration(self.power_samples, self.time_samples)
        self.total_energy = energy_wh
        return energy_wh
    
    def get_average_power(self):
        """
        Get average power consumption
        
        Returns: float - Average power in watts
        """
        if not self.power_samples:
            return 0.0
        return np.mean(self.power_samples)
    
    def get_peak_power(self):
        """
        Get peak (maximum) power consumption
        
        Returns: float - Peak power in watts
        """
        if not self.power_samples:
            return 0.0
        return np.max(self.power_samples)
    
    def get_min_power(self):
        """
        Get minimum power consumption
        
        Returns: float - Minimum power in watts
        """
        if not self.power_samples:
            return 0.0
        return np.min(self.power_samples)
    
    def reset(self):
        """Reset all data - useful for starting a new monitoring session"""
        self.power_samples = []
        self.time_samples = []
        self.total_energy = 0.0
    
    def get_statistics(self):
        """
        Get comprehensive energy statistics
        
        Returns: dict with various statistics
        """
        return {
            'total_energy_wh': self.total_energy,
            'average_power_w': self.get_average_power(),
            'peak_power_w': self.get_peak_power(),
            'min_power_w': self.get_min_power(),
            'samples_count': len(self.power_samples),
            'time_duration_s': self.time_samples[-1] - self.time_samples[0] if self.time_samples else 0
        }
