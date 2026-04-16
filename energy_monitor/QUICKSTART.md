# Quick Start Guide - Energy Consumption Monitor

## Installation (Under 5 minutes)

### Step 1: Prerequisites
- Python 3.7+ installed
- pip available in terminal

### Step 2: Install Dependencies

Open terminal/command prompt in the `energy_monitor` folder:

```bash
# Windows
pip install -r requirements.txt

# macOS/Linux
pip3 install -r requirements.txt
```

### Step 3: Run the Application

```bash
# Windows
python main.py

# macOS/Linux
python3 main.py
```

✓ Application should open immediately

---

## First Run Walkthrough

### Initial Startup (First 10 seconds)

1. **GUI Opens**: Main dashboard window appears
2. **Monitoring Starts**: Background thread begins collecting system metrics
3. **Graphs Initialize**: Empty graphs and data fields appear
4. **Data Accumulates**: After 5-10 seconds, first data points appear

### What You'll See

```
LEFT PANEL                          RIGHT PANEL
┌─────────────────────┐           ┌───────────────────────┐
│ Current Metrics     │           │ Power Consumption Tab │
│ ├─ CPU: 25.5% ████ │           │ └─ Line graph starts  │
│ ├─ RAM: 45.2% ████ │           │   populating          │
│ ├─ Disk: 62.1% ███ │           │                       │
│ └─ Power: 75.8 W   │           │ Resource Usage Tab    │
│                     │           │ └─ Multi-line graph   │
│ Energy Stats        │           │   (CPU, RAM, Disk)    │
│ ├─ Total: 0.02 Wh  │           │                       │
│ ├─ Avg: 75.2 W     │           │ Energy Tips Tab       │
│ └─ Peak: 85.4 W    │           │ └─ Suggestions shown  │
│                     │           │                       │
│ Energy Score: 75/100│           └───────────────────────┘
│ 🌿 Good             │
│                     │
│ Top Processes       │
│ └─ Application list │
│                     │
│ Alerts              │
│ └─ Status messages  │
└─────────────────────┘
```

---

## Key Features Overview

### 📊 Real-Time Monitoring
- **Auto-updating metrics** every second
- **Live progress bars** for system resources
- **Process list** shows top 5 energy consumers

### 💡 Energy Insights
- **Power estimation** based on system usage
- **Simpson's Rule integration** for accurate energy calculation
- **Energy efficiency score** (0-100)
- **Trend graphs** with historical data

### ⚠️ Alerts & Suggestions
- **Automatic thresholds** for CPU, RAM, Power
- **Color-coded warnings** (yellow=warning, red=critical)
- **Energy-saving tips** based on current usage patterns
- **Context-aware recommendations**

### 💾 Data Management
- **CSV export**: Save monitoring data for analysis
- **1-hour storage**: Up to 3600 data points
- **Reset capability**: Clear data and start fresh

### 🎨 UI Customization
- **Dark mode toggle**: Eye-friendly dark theme
- **Responsive design**: Resizable windows and panels
- **Color-coded indicators**: Green (good) to red (critical)

---

## Understanding the Metrics

### Power Consumption (Watts)
**What it means**: Real-time energy draw of your system

- **40-50W**: Idle/minimal use
- **50-100W**: Light to moderate usage
- **100-150W**: Heavy usage, multiple applications
- **150W+**: High-performance tasks (gaming, video editing)

**Reduce by:**
- Closing unnecessary applications
- Reducing screen brightness
- Disabling GPU acceleration
- Enabling power saver mode

### Energy Score (0-100)
**What it means**: How efficiently your system is using power

- **90-100 🌱**: Excellent (minimal energy waste)
- **75-89 🌿**: Good (efficient operation)
- **60-74 ⚡**: Fair (room for improvement)
- **40-59 🔶**: Poor (high resource usage)
- **0-39 🔴**: Critical (excessive consumption)

**Improve score by:**
1. Closing heavy processes
2. Reducing CPU/RAM usage
3. Limiting disk I/O operations
4. Enabling system power management features

### Total Energy (Watt-hours)
**What it means**: Cumulative energy consumed since monitoring started

- Calculated using **Simpson's Rule** numerical integration
- Represents actual energy, not just power
- Each Wh = 1 watt running for 1 hour

**Example:**
```
Monitoring 60 minutes at average 100W:
Total Energy = 100W × 1h = 100 Wh
```

---

## Common Tasks

### ✓ Monitor System for 1 Hour

1. Launch application: `python main.py`
2. Let it run for 60+ minutes
3. Observe trends in the graphs
4. Click "Export Data" to save results

### ✓ Find Power-Hungry Processes

1. Look at "Top Processes" section (updates every second)
2. Processes listed by energy consumption (CPU% + Memory%)
3. Use Windows Task Manager for more details
4. Close or optimize top processes

### ✓ Reduce Power Consumption

1. Read suggestions in "Energy Tips" tab
2. Implement one or two recommendations
3. Watch "Energy Score" improve in real-time
4. Measure power reduction in watt-hours

### ✓ Export Data for Analysis

1. Click "Export Data" button
2. Choose save location
3. Select filename (e.g., `power_data_2024.csv`)
4. Open in Excel/Python/R for detailed analysis

### ✓ Enable Dark Mode

1. Click "Toggle Dark Mode" button
2. Interface switches to dark theme
3. Click again to switch back
4. Preference persists during session

### ✓ Reset Monitoring Session

1. Click "Reset Data" button
2. Confirm when prompted
3. All graphs and stats are cleared
4. Monitoring restarts from zero

---

## Advanced Use Cases

### Benchmark Your System

```bash
# Run for exactly 1 hour, export data
python main.py
# [Wait 1 hour] → Click "Export Data" → Analyze results
```

**Exported CSV shows:**
- Average power consumption
- Power variations over time
- Peak and minimum power
- Correlation with applications used

### Compare Applications

```
1. Close all applications
2. Note idle power consumption
3. Open Chrome browser
4. Note power increase
5. Repeat for different applications
6. Compare power impact
```

### Test Power Management Features

```
1. Enable power saver mode (Windows: Battery Saver)
2. Observe power reduction in real-time
3. Note efficiency score improvement
4. Measure energy saved over 1 hour
```

### Monitor Long-Running Tasks

```python
# Keep monitoring while:
# - Video encoding
# - File downloads
# - System backups
# - Compilation tasks
# - Database queries
```

---

## Troubleshooting

### Problem: Blank graphs

**Solution 1**: Wait 10+ seconds for data to accumulate  
**Solution 2**: Manually trigger graph update by clicking tabs  
**Solution 3:** Check console for error messages

```bash
python main.py  # Look for error output
```

### Problem: CPU showing 100%

**Solution 1**: Increase sampling interval
```python
# In controller.py, change:
EnergyMonitorController(sampling_interval=5)  # Was 2
```

**Solution 2**: Reduce GUI refresh rate  
**Solution 3**: Close other applications

### Problem: Memory keeps growing

**Solution 1**: Reduce max_samples
```python
# In controller.py, change:
DataCollector(max_samples=1800)  # Was 3600
```

**Solution 2**: Export and reset data periodically  
**Solution 3**: Restart application

### Problem: Permission denied error

**Solution 1**: Run as administrator (Windows)
```bash
# Right-click command prompt → Run as administrator
python main.py
```

**Solution 2**: On Linux, use sudo (not recommended)
**Solution 3**: Check psutil documentation for platform-specific requirements

### Problem: No top processes shown

**Solution**: Wait a few seconds and/or click tabs  
Some systems take time to gather process data initially

---

## Data Format Reference

### CSV Export Structure

```csv
Timestamp,CPU (%),Memory (%),Disk (%),Power (W)
2024-01-15 10:30:45,25.5,45.2,62.1,75.8
2024-01-15 10:30:47,26.1,45.1,62.1,76.2
2024-01-15 10:30:49,25.8,45.3,62.1,75.9
```

### Analyzing Exported Data

**In Python:**
```python
import pandas as pd

df = pd.read_csv('power_data.csv')
print(df['Power (W)'].mean())  # Average power
print(df['Power (W)'].max())   # Peak power
```

**In Excel:**
- Column A: Timestamps (for charts)
- Column B: CPU (%)
- Column C: Memory (%)
- Column D: Disk (%)
- Column E: Power (W) - best for trend analysis

---

## Performance Benchmarks

Expected performance on modern systems:

| Metric | Typical Value |
|--------|---------------|
| GUI Memory | 50-100 MB |
| Monitoring CPU | <1% |
| Graphing CPU | 1-2% (while rendering) |
| Data per Sample | ~50 bytes |
| CSV Export Time | <1 second |
| Graph Update Latency | <500ms |

---

## Simpson's Rule Explained (Simple Version)

**What it does**: Calculates total energy from power measurements

**Formula**:
```
Total Energy = Average Power × Duration
             = (measured at multiple time points) × Integrated time
```

**In plain English**:
```
If your system uses:
- 50W at 10:00
- 70W at 10:02
- 60W at 10:04

Simpson's Rule says:
Total Energy ≈ (50 + 4×70 + 60) × (2 seconds) ÷ 3 ÷ 3600
             ≈ Highly accurate power consumption estimate
```

**Why it matters**:
- More accurate than simple averaging
- Accounts for power variations over time
- Standard for numerical integration
- Better than basic multiplication methods

---

## Next Steps

1. **Run Application**: `python main.py`
2. **Let it Monitor**: 5-10 minutes of baseline data
3. **Check Alerts**: See threshold-based warnings
4. **Read Tips**: Review energy-saving suggestions
5. **Export Data**: Save results for analysis
6. **Experiment**: Try closing apps and watch power difference

---

## Support Resources

### File Reference
- `main.py` - Application entry point
- `controller.py` - Main logic and threading
- `energy_calculator.py` - Simpson's Rule implementation
- `monitor.py` - System metrics collection
- `alerts.py` - Thresholds and suggestions
- `ui.py` - GUI interface

### Key Algorithms
- **Simpson's Rule**: See `energy_calculator.py` lines 76-120
- **Power Estimation**: See `energy_calculator.py` lines 40-58
- **Energy Scoring**: See `alerts.py` lines 198-224

### Python Docs
- psutil: https://psutil.readthedocs.io/
- tkinter: https://docs.python.org/3/library/tkinter.html
- matplotlib: https://matplotlib.org/

---

**Ready to monitor your energy consumption?**

```bash
python main.py
```

Enjoy your green computing dashboard! 🌱
