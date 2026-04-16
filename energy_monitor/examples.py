"""
Energy Monitor - Complete Usage Examples and Documentation

This file contains comprehensive examples of how to use the Energy Monitor
application both through the GUI and programmatically.
"""

# ============================================================================
# EXAMPLE 1: Basic GUI Usage (Most Common)
# ============================================================================

"""
Simply run the application:
    python main.py

The GUI will:
1. Open a window showing real-time metrics
2. Start collecting system data automatically
3. Display live CPU, RAM, and Power graphs
4. Show energy-saving suggestions
5. Alert on high resource usage

No code needed - just watch and interact!
"""


# ============================================================================
# EXAMPLE 2: Command-Line Monitoring (Extended Session)
# ============================================================================

def example_extended_monitoring():
    """
    Run extended monitoring session and export data for analysis
    """
    from controller import EnergyMonitorController
    import time
    
    # Create controller
    print("Starting energy monitor...")
    controller = EnergyMonitorController(sampling_interval=2)
    
    # Start monitoring
    controller.start_monitoring()
    
    # Monitor for 5 minutes
    print("Monitoring for 5 minutes... (collecting 150 samples)")
    time.sleep(300)
    
    # Stop monitoring
    controller.stop_monitoring()
    
    # Get statistics
    stats = controller.get_statistics()
    print(f"\n=== Monitoring Report ===")
    print(f"Total samples: {stats['total_samples']}")
    print(f"Avg CPU:       {stats['cpu_avg']:.1f}%")
    print(f"Avg Memory:    {stats['memory_avg']:.1f}%")
    print(f"Avg Power:     {stats['power_avg']:.1f}W")
    print(f"Peak Power:    {stats['power_max']:.1f}W")
    
    # Export data
    controller.export_data('energy_session.csv')
    print(f"\nData exported to 'energy_session.csv'")


# ============================================================================
# EXAMPLE 3: Real-Time Power Monitoring Loop
# ============================================================================

def example_live_monitoring():
    """
    Get real-time power information in a continuous loop
    """
    from controller import EnergyMonitorController
    import time
    
    controller = EnergyMonitorController(sampling_interval=1)
    controller.start_monitoring()
    
    # Wait for data to accumulate
    time.sleep(5)
    
    # Print stats every 10 seconds
    try:
        for i in range(6):  # 60 seconds total
            stats = controller.get_current_stats()
            if stats:
                print(f"\n[{i*10}s] Power: {stats['power']:.1f}W | "
                      f"CPU: {stats['cpu']:.1f}% | "
                      f"RAM: {stats['memory']:.1f}% | "
                      f"Score: {stats['energy_score']:.0f}/100")
            time.sleep(10)
    finally:
        controller.stop_monitoring()


# ============================================================================
# EXAMPLE 4: Finding Power-Hungry Processes
# ============================================================================

def example_identify_power_hogs():
    """
    Identify and list processes consuming the most power
    """
    from controller import EnergyMonitorController
    from monitor import SystemMonitor
    import time
    
    monitor = SystemMonitor()
    
    print("=== Top Power-Consuming Processes ===\n")
    print(f"{'Process':<30} {'CPU%':>8} {'MEM%':>8} {'Est. Power (W)':>15}")
    print("-" * 65)
    
    for _ in range(5):  # Check 5 times
        processes = monitor.get_top_processes(n=5)
        for proc in processes:
            cpu = proc.get('cpu_percent', 0)
            mem = proc.get('memory_percent', 0)
            name = proc.get('name', 'Unknown')[:28]
            
            # Rough power estimate
            est_power = (cpu * 0.5 + mem * 0.03)
            
            print(f"{name:<30} {cpu:>7.1f}% {mem:>7.1f}% {est_power:>14.1f}W")
        
        print()
        time.sleep(5)


# ============================================================================
# EXAMPLE 5: Comparing Power Usage of Different Applications
# ============================================================================

def example_application_power_comparison():
    """
    Compare power consumption with different applications
    
    Steps:
    1. Run this script
    2. Keep task idle when asked
    3. Then open various applications when prompted
    """
    from controller import EnergyMonitorController
    import time
    import sys
    
    def measure_power(duration, description):
        """Measure average power for duration"""
        from controller import EnergyMonitorController
        import time
        
        controller = EnergyMonitorController(sampling_interval=1)
        controller.start_monitoring()
        time.sleep(5)  # Stabilize
        
        power_readings = []
        start = time.time()
        
        while time.time() - start < duration:
            stats = controller.get_current_stats()
            if stats:
                power_readings.append(stats['power'])
            time.sleep(1)
        
        controller.stop_monitoring()
        
        avg_power = sum(power_readings) / len(power_readings) if power_readings else 0
        print(f"{description:<30} | Avg: {avg_power:>7.1f}W | "
              f"Peak: {max(power_readings) if power_readings else 0:>7.1f}W")
        
        return avg_power
    
    print("=== Application Power Consumption Benchmark ===\n")
    
    input("Press Enter when idle... ")
    idle = measure_power(30, "Idle Desktop")
    
    input("\nOpen Chrome browser, Press Enter... ")
    chrome = measure_power(30, "Chrome (10 tabs)")
    
    input("\nOpen VS Code, Press Enter... ")
    vscode = measure_power(30, "VS Code")
    
    print("\n=== Summary ===")
    print(f"Idle baseline:    {idle:.1f}W")
    print(f"Chrome overhead:  {chrome - idle:+.1f}W")
    print(f"VS Code overhead: {vscode - idle:+.1f}W")
    print(f"\nTo save 1 Wh: Close apps for {idle / 2}+ hours")


# ============================================================================
# EXAMPLE 6: Custom Alert Thresholds
# ============================================================================

def example_custom_alerts():
    """
    Set custom alert thresholds for stricter monitoring
    """
    from controller import EnergyMonitorController
    import time
    
    controller = EnergyMonitorController(sampling_interval=2)
    
    # Set custom thresholds (more strict than defaults)
    controller.set_alert_threshold('cpu_warning', 50)      # Warning at 50% (was 70%)
    controller.set_alert_threshold('power_warning', 60)    # Warning at 60W (was 80W)
    
    print("=== Monitoring with Custom Thresholds ===\n")
    print("Thresholds:")
    print("  CPU Warning:   50% (normal: 70%)")
    print("  Power Warning: 60W (normal: 80W)\n")
    
    controller.start_monitoring()
    
    try:
        for i in range(30):  # Monitor for 30 seconds
            time.sleep(1)
            stats = controller.get_current_stats()
            if stats:
                print(f"CPU: {stats['cpu']:>6.1f}% | "
                      f"Power: {stats['power']:>7.1f}W | "
                      f"Alerts: {stats.get('alert_severity', 'normal'):>8}")
    finally:
        controller.stop_monitoring()


# ============================================================================
# EXAMPLE 7: Energy Efficiency Scoring
# ============================================================================

def example_energy_scoring():
    """
    Understand and track energy efficiency scores
    """
    from controller import EnergyMonitorController
    from alerts import AlertManager
    import time
    
    controller = EnergyMonitorController(sampling_interval=1)
    alert_mgr = AlertManager()
    
    print("=== Energy Efficiency Score Tracking ===\n")
    print("Score Interpretation:")
    print("  90-100: 🌱 Excellent - Minimal consumption")
    print("   75-89: 🌿 Good - Efficient")
    print("   60-74: ⚡ Fair - Could improve")
    print("   40-59: 🔶 Poor - High consumption")
    print("    0-39: 🔴 Critical - Excessive\n")
    
    controller.start_monitoring()
    time.sleep(5)  # Wait for initial data
    
    try:
        for i in range(10):
            stats = controller.get_current_stats()
            if stats:
                score = stats['energy_score']
                desc = stats['energy_score_desc']
                print(f"Time {i*5}s: Score {score:>6.1f}/100 - {desc}")
            time.sleep(5)
    finally:
        controller.stop_monitoring()


# ============================================================================
# EXAMPLE 8: Simpson's Rule Integration Demonstration
# ============================================================================

def example_simpsons_integration():
    """
    Demonstrate Simpson's Rule numerical integration
    """
    from energy_calculator import EnergyCalculator
    import numpy as np
    
    calc = EnergyCalculator()
    
    print("=== Simpson's Rule Energy Integration ===\n")
    
    # Example 1: Constant power
    print("Scenario 1: Constant 100W for 10 seconds")
    power1 = [100.0] * 6
    time1 = [0, 2, 4, 6, 8, 10]
    energy1 = calc.simpsons_rule_integration(power1, time1)
    print(f"  Energy: {energy1:.6f} Wh")
    print(f"  Expected: ~0.0278 Wh (100W × 10s ÷ 3600s/h)\n")
    
    # Example 2: Variable power
    print("Scenario 2: Variable power (sine wave)")
    time2 = np.linspace(0, 20, 11)
    power2 = 100 + 30 * np.sin(np.pi * time2 / 20)
    energy2 = calc.simpsons_rule_integration(power2.tolist(), time2.tolist())
    print(f"  Energy: {energy2:.6f} Wh")
    print(f"  Expected: ~0.556 Wh\n")
    
    # Example 3: Real monitoring
    print("Scenario 3: 60-second real monitoring pattern")
    time3 = list(range(0, 61, 2))
    power3 = []
    for t in time3:
        if t < 20:
            p = 50 + t * 2.5  # Ramp up
        elif t < 40:
            p = 100 - (t - 20) * 2.5  # Ramp down
        else:
            p = 50  # Idle
        power3.append(p)
    
    energy3 = calc.simpsons_rule_integration(power3, time3)
    print(f"  Energy: {energy3:.6f} Wh")
    print(f"  Average Power: {sum(power3) / len(power3):.1f}W")
    print(f"  Duration: 60 seconds = 0.0167 hours")
    print(f"  Estimated: {sum(power3) / len(power3) * 0.0167:.6f} Wh")


# ============================================================================
# EXAMPLE 9: CSV Data Analysis
# ============================================================================

def example_csv_analysis():
    """
    Analyze exported CSV data with pandas
    
    First export data: python main.py → Export Data → save.csv
    Then run this example
    """
    try:
        import pandas as pd
        import numpy as np
    except ImportError:
        print("Install pandas: pip install pandas")
        return
    
    # Load the CSV file
    df = pd.read_csv('energy_session.csv')
    
    print("=== CSV Data Analysis ===\n")
    print(f"Records: {len(df)}")
    print(f"Duration: {df['Timestamp'].iloc[-1]}")
    
    print("\n=== Power Statistics (Watts) ===")
    print(f"Mean:   {df['Power (W)'].mean():.2f}W")
    print(f"Median: {df['Power (W)'].median():.2f}W")
    print(f"Std:    {df['Power (W)'].std():.2f}W")
    print(f"Min:    {df['Power (W)'].min():.2f}W")
    print(f"Max:    {df['Power (W)'].max():.2f}W")
    
    print("\n=== CPU Statistics (%) ===")
    print(f"Mean:   {df['CPU (%)'].mean():.2f}%")
    print(f"Max:    {df['CPU (%)'].max():.2f}%")
    
    # Calculate total energy (using simple average)
    duration_hours = len(df) * 2 / 3600  # Assuming 2-second intervals
    avg_power = df['Power (W)'].mean()
    total_energy = avg_power * duration_hours
    print(f"\n=== Energy Estimates ===")
    print(f"Duration: {duration_hours:.3f} hours")
    print(f"Total Energy (simple avg): {total_energy:.3f} Wh")


# ============================================================================
# EXAMPLE 10: Performance Testing
# ============================================================================

def example_performance_test():
    """
    Test application performance and resource usage
    """
    from controller import EnergyMonitorController
    import time
    import psutil
    
    print("=== Performance Testing (10 minutes) ===\n")
    
    process = psutil.Process()
    
    controller = EnergyMonitorController(sampling_interval=2)
    controller.start_monitoring()
    
    initial_memory = process.memory_info().rss / 1024 / 1024  # MB
    
    try:
        for minute in range(10):
            time.sleep(60)
            current_memory = process.memory_info().rss / 1024 / 1024
            cpu_percent = process.cpu_percent(interval=1)
            samples = len(controller.data_collector.timestamps)
            
            print(f"Minute {minute + 1}: "
                  f"Memory {current_memory:.1f}MB (+{current_memory - initial_memory:.1f}MB) | "
                  f"CPU {cpu_percent:.1f}% | "
                  f"Samples: {samples}")
    
    finally:
        controller.stop_monitoring()
        
        print("\n=== Performance Summary ===")
        final_memory = process.memory_info().rss / 1024 / 1024
        print(f"Memory growth: {initial_memory:.1f}MB → {final_memory:.1f}MB "
              f"(+{final_memory - initial_memory:.1f}MB)")


# ============================================================================
# EXAMPLE 11: Green Computing Tips
# ============================================================================

def example_green_computing_tips():
    """
    Display Green Computing optimization strategies
    """
    print("=== Green Computing Optimization Tips ===\n")
    
    tips = {
        "Reduce CPU Usage": [
            "• Close unnecessary applications",
            "• Disable background tasks in Windows settings",
            "• Stop auto-update services",
            "• Reduce browser tabs (each tab uses CPU)",
            "• Disable browser plugins",
        ],
        "Reduce Memory Usage": [
            "• Limit browser tabs",
            "• Use lightweight applications",
            "• Close video/audio applications",
            "• Monitor for memory leaks",
            "• Increase virtual memory if needed",
        ],
        "Reduce Power Consumption": [
            "• Reduce screen brightness (biggest impact)",
            "• Enable power saver mode",
            "• Use sleep timers for screen/disk",
            "• Disable USB devices when not in use",
            "• Use SSD instead of HDD",
        ],
        "Monitor & Optimize": [
            "• Run energy monitor regularly",
            "• Track power usage with CSV export",
            "• Identify heavy processes",
            "• Set alerts for anomalies",
            "• Compare before/after changes",
        ]
    }
    
    for category, strategies in tips.items():
        print(f"📌 {category}")
        for strategy in strategies:
            print(f"  {strategy}")
        print()


# ============================================================================
# EXAMPLE 12: Running Multiple Tests
# ============================================================================

def example_run_all_examples():
    """
    Menu-driven interface to run example demonstrations
    """
    examples = {
        "1": ("Extended Monitoring (5 min)", example_extended_monitoring),
        "2": ("Live Monitoring Loop", example_live_monitoring),
        "3": ("Identify Power-Hogs", example_identify_power_hogs),
        "4": ("Custom Alert Thresholds", example_custom_alerts),
        "5": ("Energy Efficiency Scoring", example_energy_scoring),
        "6": ("Simpson's Rule Demo", example_simpsons_integration),
        "7": ("Green Computing Tips", example_green_computing_tips),
    }
    
    print("\n=== Energy Monitor Examples ===\n")
    for key, (name, _) in examples.items():
        print(f"{key}. {name}")
    print("0. Exit")
    
    choice = input("\nSelect example (0-7): ")
    
    if choice in examples:
        print(f"\n>>> Running: {examples[choice][0]} <<<\n")
        examples[choice][1]()
    else:
        print("Invalid choice")


if __name__ == "__main__":
    # Run the example menu
    example_run_all_examples()
