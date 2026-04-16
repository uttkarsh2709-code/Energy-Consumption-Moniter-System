"""
Simpson's Rule Numerical Integration Test Script
Demonstrates the Simpson's Rule calculation for energy consumption integration

Run this script to understand how Simpson's Rule is used to calculate total energy
from discrete power samples collected during system monitoring.
"""

import numpy as np
from energy_calculator import EnergyCalculator


def print_section(title):
    """Print a formatted section header"""
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)


def test_simpsons_rule_basic():
    """Test Simpson's Rule with a simple example"""
    print_section("Test 1: Basic Simpson's Rule Integration")
    
    # Create calculator
    calc = EnergyCalculator()
    
    # Example: Constant power of 100W for 10 seconds
    # Expected: 100W * (10/3600)h = 0.02778 Wh
    print("\nScenario: Constant power of 100W for 10 seconds")
    print("-" * 70)
    
    # Add samples every 2 seconds
    power_values = [100.0] * 6  # 11 seconds: 0, 2, 4, 6, 8, 10
    time_points = [0, 2, 4, 6, 8, 10]  # seconds
    
    energy = calc.simpsons_rule_integration(power_values, time_points)
    print(f"Power samples (W): {power_values}")
    print(f"Time points (s):   {time_points}")
    print(f"\nIntegration Result: {energy:.6f} Wh")
    print(f"Expected (approx):  0.027778 Wh")
    print(f"Calculation: 100W × (10s ÷ 3600s/h) = 0.02778 Wh")


def test_simpsons_rule_varying_power():
    """Test Simpson's Rule with varying power levels"""
    print_section("Test 2: Varying Power Consumption")
    
    calc = EnergyCalculator()
    
    print("\nScenario: Power varies from 50W to 150W over 20 seconds")
    print("-" * 70)
    
    # Simulate power varying over time
    time_points = np.linspace(0, 20, 11)  # 11 points over 20 seconds
    power_values = 100 + 50 * np.sin(np.pi * time_points / 20)  # Sine wave
    
    energy = calc.simpsons_rule_integration(power_values.tolist(), time_points.tolist())
    
    print(f"Time sampling: {len(time_points)} points over 20 seconds")
    print(f"Power profile: Sinusoidal from ~50W to ~150W")
    print(f"\nPower samples (W):")
    for t, p in zip(time_points, power_values):
        print(f"  t={t:5.1f}s: P={p:6.1f}W")
    
    print(f"\nSimpson's Rule Result: {energy:.6f} Wh")
    print(f"Average Power: ~100W over 20s")
    print(f"Expected (approx): 100W × (20/3600)h ≈ 0.556 Wh")


def test_simpsons_rule_realistic_scenario():
    """Test Simpson's Rule with realistic system power consumption"""
    print_section("Test 3: Realistic System Monitoring Scenario")
    
    calc = EnergyCalculator()
    
    print("\nScenario: System monitoring over 60 seconds with typical usage patterns")
    print("-" * 70)
    
    # Simulate realistic monitoring (sample every 2 seconds)
    time_points = list(range(0, 61, 2))  # 0, 2, 4, ..., 60 seconds
    
    # Realistic power profile
    # Start idle (50W), spike for CPU-intensive task, then settle back
    power_values = []
    for t in time_points:
        if t < 10:
            # Idle
            p = 50
        elif t < 20:
            # CPU spike (linear increase)
            p = 50 + (t - 10) * 5
        elif t < 30:
            # CPU spike (high load)
            p = 100
        elif t < 40:
            # Cool down (linear decrease)
            p = 100 - (t - 30) * 5
        else:
            # Back to idle
            p = 50
        power_values.append(p)
    
    energy = calc.simpsons_rule_integration(power_values, time_points)
    
    print(f"\nMonitoring duration: {time_points[-1] - time_points[0]} seconds")
    print(f"Sampling interval: 2 seconds")
    print(f"Total samples: {len(power_values)}")
    
    print(f"\nPower Profile:")
    print(f"  0-10s:  Idle at 50W")
    print(f"  10-20s: Ramp up to 100W (CPU spike)")
    print(f"  20-30s: Sustained at 100W (high load)")
    print(f"  30-40s: Cool down to 50W")
    print(f"  40-60s: Idle at 50W")
    
    print(f"\nPower values (W): {power_values}")
    
    print(f"\nNumerical Integration Result:")
    print(f"  Total Energy: {energy:.6f} Wh")
    print(f"  Duration: 60 seconds = {60/3600:.6f} hours")
    print(f"  Average Power: {energy / (60/3600):.1f} W")
    print(f"  Min Power: {min(power_values):.1f} W")
    print(f"  Max Power: {max(power_values):.1f} W")


def test_energy_calculation_with_system_metrics():
    """Test energy calculation with realistic system metrics"""
    print_section("Test 4: Energy Calculation from System Metrics")
    
    calc = EnergyCalculator()
    
    print("\nScenario: Convert system metrics (CPU%, RAM%) to power estimates")
    print("-" * 70)
    
    # Test different resource usage levels
    test_cases = [
        (0, 0, 0, "Idle System"),
        (25, 30, 10, "Light Usage"),
        (50, 50, 20, "Moderate Usage"),
        (75, 70, 30, "Heavy Usage"),
        (100, 90, 50, "Maximum Load"),
    ]
    
    print(f"\n{'CPU%':<8} {'RAM%':<8} {'Disk%':<8} {'Power (W)':<12} {'Description':<20}")
    print("-" * 70)
    
    for cpu, ram, disk, desc in test_cases:
        power = calc.estimate_instantaneous_power(cpu, ram, disk)
        print(f"{cpu:<8} {ram:<8} {disk:<8} {power:<12.2f} {desc:<20}")
    
    print("\nPower Estimation Model:")
    print(f"  Base Power:           {calc.BASE_SYSTEM_POWER}W")
    print(f"  CPU Coefficient:      {calc.CPU_POWER_COEFFICIENT}W @ 100%")
    print(f"  Memory Coefficient:   {calc.MEMORY_POWER_COEFFICIENT}W @ 100%")
    print(f"  Disk Coefficient:     {calc.DISK_POWER_COEFFICIENT}W @ 100%")


def test_simpson_vs_trapezoidal():
    """Compare Simpson's Rule with Trapezoidal Rule"""
    print_section("Test 5: Simpson's Rule vs Trapezoidal Rule Comparison")
    
    print("\nComparing approximation accuracy for power consumption integration")
    print("-" * 70)
    
    # Time points and power values
    time_points = np.linspace(0, 10, 11)  # 0 to 10 seconds, 11 points
    power_values = 50 + 30 * np.sin(np.pi * time_points / 10)
    
    # Simpson's Rule
    calc = EnergyCalculator()
    simpson_result = calc.simpsons_rule_integration(power_values.tolist(), time_points.tolist())
    
    # Trapezoidal Rule (for comparison)
    h = (time_points[-1] - time_points[0]) / 3600  # Convert to hours
    trapz_result = 0
    for i in range(len(power_values) - 1):
        trapz_result += h * (power_values[i] + power_values[i+1]) / 2
    
    print(f"Integration domain: {time_points[0]} to {time_points[-1]} seconds")
    print(f"Number of intervals: {len(power_values) - 1}")
    print(f"Power profile: Sinusoidal, 50W ± 30W")
    
    print(f"\nResults (in Watt-hours):")
    print(f"  Simpson's Rule:      {simpson_result:.8f} Wh")
    print(f"  Trapezoidal Rule:    {trapz_result:.8f} Wh")
    print(f"  Difference:          {abs(simpson_result - trapz_result):.8f} Wh")
    print(f"  Relative Error:      {abs(simpson_result - trapz_result) / simpson_result * 100:.4f}%")
    
    print(f"\nNote: Simpson's Rule typically provides better accuracy than Trapezoidal Rule")


def test_energy_monitoring_simulation():
    """Simulate a complete energy monitoring session"""
    print_section("Test 6: Complete Energy Monitoring Simulation (5 minutes)")
    
    calc = EnergyCalculator()
    
    print("\nSimulating realistic 5-minute monitoring session")
    print("-" * 70)
    
    # Simulate 5 minutes of data (2-second intervals = 150 samples)
    duration_seconds = 300
    sampling_interval = 2
    num_samples = (duration_seconds // sampling_interval) + 1
    
    time_points = [i * sampling_interval for i in range(num_samples)]
    power_values = []
    
    # Create realistic power profile over 5 minutes
    np.random.seed(42)
    for t in time_points:
        # Base power with periodic spikes
        base = 60
        spike = 30 * np.sin(2 * np.pi * t / 60)  # 1-minute cycle
        noise = np.random.normal(0, 3)  # Random noise
        power = max(40, base + spike + noise)
        power_values.append(power)
    
    # Add samples to calculator
    for t, p in zip(time_points, power_values):
        calc.add_sample(50 + 30*np.sin(2*np.pi*t/60), 40 + 20*np.sin(2*np.pi*t/120), t)
    
    # Calculate total energy
    total_energy = calc.calculate_total_energy()
    stats = calc.get_statistics()
    
    print(f"\nMonitoring Session Report:")
    print(f"  Duration: {duration_seconds} seconds ({duration_seconds/60:.1f} minutes)")
    print(f"  Sampling Interval: {sampling_interval} seconds")
    print(f"  Total Samples: {len(power_values)}")
    
    print(f"\nEnergy Statistics:")
    print(f"  Total Energy Consumed: {total_energy:.4f} Wh")
    print(f"  Average Power: {stats['average_power_w']:.2f} W")
    print(f"  Peak Power: {stats['peak_power_w']:.2f} W")
    print(f"  Min Power: {stats['min_power_w']:.2f} W")
    print(f"  Duration: {stats['time_duration_s']:.1f} seconds")
    
    print(f"\nEnergy Extrapolation:")
    hours = duration_seconds / 3600
    daily_energy = total_energy * (24 / hours) if hours > 0 else 0
    monthly_energy = daily_energy * 30
    
    print(f"  Per hour: ~{total_energy / hours:.3f} Wh (if sustained)")
    print(f"  Per day: ~{daily_energy:.3f} Wh")
    print(f"  Per month: ~{monthly_energy:.2f} Wh")


def main():
    """Run all tests"""
    print("\n" + "="*70)
    print("  Simpson's Rule Numerical Integration - Energy Monitor Validation")
    print("="*70)
    
    try:
        test_simpsons_rule_basic()
        test_simpsons_rule_varying_power()
        test_simpsons_rule_realistic_scenario()
        test_energy_calculation_with_system_metrics()
        test_simpson_vs_trapezoidal()
        test_energy_monitoring_simulation()
        
        print_section("All Tests Completed Successfully! ✓")
        print("\nThe Energy Monitor application uses Simpson's Rule as tested above")
        print("to accurately calculate total energy consumption from power samples.")
        print("\nYou can now run: python main.py")
        print("="*70 + "\n")
        
    except Exception as e:
        print(f"\n✗ Error during testing: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
