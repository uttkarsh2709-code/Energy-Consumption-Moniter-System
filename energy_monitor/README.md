# Energy Consumption Monitoring Desktop Application

A comprehensive Python-based desktop application for real-time system resource monitoring and energy consumption estimation using Green Computing principles.

## Overview

This application monitors CPU, RAM, and disk usage in real-time and estimates power consumption by applying **Simpson's Rule** for accurate numerical integration. It provides a modern GUI dashboard with dynamic graphs, energy-saving suggestions, and performance alerts.

### Key Features

✨ **Real-Time Monitoring**
- Live CPU, RAM, and disk usage tracking
- Top 5 energy-consuming processes identification
- Real-time power consumption estimation

📊 **Advanced Calculations**
- Simpson's Rule numerical integration for accurate energy consumption calculation
- Power estimation based on system resource utilization
- Statistical analysis (average, peak, minimum power)

🎨 **Interactive Dashboard**
- Modern tkinter GUI with light/dark mode support
- Real-time updating metrics with progress bars
- Multiple graph visualizations
- Energy efficiency scoring system

💾 **Data Management**
- Collect data at fixed intervals
- Store up to 3600 samples (1 hour at 1Hz sampling)
- Export data to CSV format
- Historical trend analysis

⚠️ **Alerts & Optimization**
- Customizable threshold-based alerts
- Energy-saving suggestions for high resource usage
- Identification of power-hungry processes
- Energy efficiency score calculation

## Technical Architecture

### Modular Design

```
energy_monitor/
├── main.py                 # Application entry point
├── controller.py           # Main orchestrator
├── monitor.py             # System resource monitoring
├── energy_calculator.py   # Power calculation with Simpson's Rule
├── data_collector.py      # Data collection and storage
├── alerts.py              # Alerts and optimization suggestions
├── ui.py                  # Tkinter GUI interface
└── requirements.txt       # Dependencies
```

### Component Description

| Module | Purpose |
|--------|---------|
| **monitor.py** | Uses psutil to collect CPU, RAM, disk metrics and process information |
| **energy_calculator.py** | Implements Simpson's Rule integration; estimates power from resource usage |
| **data_collector.py** | Stores time-series data in deques; provides statistical analysis |
| **alerts.py** | Manages threshold-based alerts and generates energy-saving recommendations |
| **ui.py** | Full tkinter GUI with matplotlib graphs and real-time updates |
| **controller.py** | Coordinates all components; manages monitoring thread |

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Step 1: Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
cd energy_monitor
pip install -r requirements.txt
```

**Required Packages:**
- `psutil>=5.9.0` - System and process monitoring
- `matplotlib>=3.5.0` - Graphing and visualization
- `numpy>=1.21.0` - Numerical computations

### Step 3: Run the Application

```bash
python main.py
```

The application window will open and immediately begin monitoring system resources.

## Usage

### Dashboard Overview

The main window displays three key areas:

1. **Left Panel - Metrics & Statistics**
   - Current CPU, Memory, and Disk usage with progress bars
   - Real-time power consumption display
   - Energy statistics (total energy, average/peak power)
   - Energy efficiency score (0-100)
   - Top 5 energy-consuming processes
   - Active alerts and warnings

2. **Right Panel - Visualizations**
   - **Power Consumption Tab**: Line graph showing power usage over time
   - **Resource Usage Tab**: Multi-line graph with CPU, Memory, Disk trends
   - **Energy Tips Tab**: Dynamic energy-saving suggestions

### Controls

| Button | Function |
|--------|----------|
| **Toggle Dark Mode** | Switch between light and dark UI themes |
| **Export Data** | Save collected metrics to CSV file |
| **Reset Data** | Clear all monitoring data and start fresh |

### Understanding Energy Metrics

- **Power Consumption (Watts)**: Estimated instantaneous power draw based on resource utilization
- **Total Energy (Watt-hours)**: Cumulative energy consumption calculated via Simpson's Rule
- **Energy Score**: 0-100 rating where higher = more efficient (green computing)

```
Score Interpretation:
  90-100  🌱 Excellent - Minimal energy consumption
   75-89  🌿 Good - Efficient energy usage
   60-74  ⚡ Fair - Could optimize more
   40-59  🔶 Poor - High resource consumption
    0-39  🔴 Critical - Excessive energy usage
```

## Simpson's Rule Implementation

The application uses **Simpson's Rule** for numerical integration to calculate total energy consumed from power samples.

### Mathematical Formula

Simpson's Rule approximates the integral:

```
∫f(x)dx ≈ (h/3) × [f(x₀) + 4f(x₁) + 2f(x₂) + 4f(x₃) + ... + f(xₙ)]
```

Where:
- `h` = interval width (time gap between samples)
- Coefficients alternate: 1, 4, 2, 4, 2, ..., 4, 1
- `n` must be even for standard Simpson's Rule

### Application in Energy Monitoring

The power consumption function P(t) is sampled at discrete time intervals. Simpson's Rule calculates:

```
Total Energy = ∫P(t)dt (from t₀ to tₙ)
           ≈ Energy in Watt-hours
```

**Example Calculation:**
- Sampling Interval: 2 seconds
- Power samples (W): [50, 52, 51, 48, 50]
- Time points (h): [0, 0.00056, 0.00111, 0.00167, 0.00222]

```python
# Simpson's Rule calculation
h = 0.00056 hours
Energy = (h/3) × [50 + 4×52 + 2×51 + 4×48 + 50]
       ≈ 0.00269 Wh
```

### Code Reference

See [energy_calculator.py](energy_calculator.py#L76-L120) for the complete implementation:
```python
def simpsons_rule_integration(self, y_values, time_intervals):
    """Apply Simpson's Rule for numerical integration"""
    # Coefficients: [1, 4, 2, 4, 2, ..., 4, 1]
    # ...calculation logic...
```

## Green Computing Features

### Power Estimation Model

The application estimates power consumption based on resource utilization:

```
Power (W) = Base Power + CPU_coeff×CPU% + Memory_coeff×Memory% + Disk_coeff×Disk%

Where:
  Base Power         = 40W  (idle system)
  CPU Coefficient    = 50W  (max CPU contribution)
  Memory Coefficient = 3W   (max memory contribution)
  Disk Coefficient   = 5W   (max disk contribution)
```

### Energy Efficiency Score

The score (0-100) reflects power efficiency:
- Weighted calculation: CPU(25%) + Memory(25%) + Power(50%)
- Higher scores indicate lower energy consumption
- Useful for tracking energy-saving efforts over time

### Optimization Suggestions

The application provides context-aware recommendations:

**High CPU Usage:**
- Close unnecessary applications and browser tabs
- Disable background tasks and automatic updates
- Check for runaway processes

**High Memory Usage:**
- Restart applications to clear memory
- Reduce open browser tabs
- Monitor for memory leaks

**High Power Consumption:**
- Reduce screen brightness
- Disable GPU acceleration if not needed
- Enable power saver mode

## Data Export

### CSV Export Format

Export monitored data for further analysis:

```
Timestamp,CPU (%),Memory (%),Disk (%),Power (W)
2024-01-15 10:30:45,25.5,45.2,62.1,75.8
2024-01-15 10:30:47,26.1,45.1,62.1,76.2
...
```

**Export Steps:**
1. Click "Export Data" button
2. Choose file location and name
3. Data saved in CSV format

## Performance Tips

### For More Accurate Energy Estimates

1. **Calibrate Power Coefficients**: Adjust CPU_POWER_COEFFICIENT, MEMORY_POWER_COEFFICIENT in [energy_calculator.py](energy_calculator.py#L16-L19) based on your system specifications

2. **Reduce Sampling Interval**: Change `sampling_interval=2` to `1` in [main.py](main.py) for finer granularity (impacts CPU usage)

3. **Extend Collection Period**: Modify `max_samples=3600` in [controller.py](controller.py#L26) to store more history

### Resource Usage

- **Memory**: ~50-100 MB for GUI and monitoring
- **CPU**: <1% per sampling thread
- **Storage**: ~1KB per sample when exported

## Customization

### Adjusting Alert Thresholds

Edit alert thresholds in [alerts.py](alerts.py#L18-L26):

```python
DEFAULT_THRESHOLDS = {
    'cpu_warning': 70,
    'cpu_critical': 90,
    'memory_warning': 75,
    'memory_critical': 90,
    'power_warning': 80,
    'power_critical': 120
}
```

### Custom UI Colors

Modify color schemes in [ui.py](ui.py#L26-L45):

```python
LIGHT_COLORS = {
    'bg': '#f0f0f0',
    'accent': '#2196F3',
    # ...
}
```

## Troubleshooting

### Application Won't Launch

**Issue**: ImportError for psutil, matplotlib, or numpy

**Solution**:
```bash
pip install --upgrade psutil matplotlib numpy
```

### GUI Shows Blank Graphs

**Issue**: Matplotlib not rendering properly

**Solution**:
```bash
pip install --upgrade matplotlib
python -m tkinter  # Test tkinter installation
```

### High CPU Usage During Monitoring

**Issue**: Monitoring thread consuming excessive resources

**Solution**:
- Increase `sampling_interval` in main.py (e.g., 5 seconds)
- Reduce visible graph update frequency
- Monitor fewer processes

### Data Not Collecting

**Issue**: Empty metrics display

**Solution**:
- Wait 5+ seconds for initial data accumulation
- Check console for error messages
- Verify psutil permissions (may need admin access on some systems)

## Advanced Usage

### Batch Monitoring Mode

For extended monitoring without GUI:

```python
from controller import EnergyMonitorController
import time

controller = EnergyMonitorController(sampling_interval=5)
controller.start_monitoring()

# Monitor for 1 hour
time.sleep(3600)

controller.stop_monitoring()
controller.export_data('energy_data.csv')
```

### Real-Time Power Analysis

```python
stats = controller.get_current_stats()
print(f"Current Power: {stats['power']:.1f}W")
print(f"Energy Score: {stats['energy_score']:.1f}/100")
```

## Future Enhancements

Potential features for future versions:

- [ ] GPU monitoring and power estimation
- [ ] Network I/O monitoring
- [ ] Energy cost calculation ($/kWh)
- [ ] Predictive energy modeling
- [ ] Integration with system power monitoring tools
- [ ] Mobile app companion
- [ ] Cloud data synchronization
- [ ] AI-based optimization suggestions

## License

This project is provided as-is for educational and personal use.

## Support & Documentation

### Key Files to Explore

- [Simpson's Rule Implementation](energy_calculator.py#L76-L120)
- [Power Estimation Model](energy_calculator.py#L40-L58)
- [Alert Thresholds](alerts.py#L18-L26)
- [UI Customization](ui.py#L26-L45)

### Learning Resources

- **Simpson's Rule**: https://en.wikipedia.org/wiki/Simpson%27s_rule
- **Green Computing**: https://en.wikipedia.org/wiki/Green_computing
- **psutil Documentation**: https://psutil.readthedocs.io/
- **Tkinter Guide**: https://docs.python.org/3/library/tkinter.html

---

**Status**: ✓ Production Ready  
**Version**: 1.0  
**Last Updated**: January 2024
