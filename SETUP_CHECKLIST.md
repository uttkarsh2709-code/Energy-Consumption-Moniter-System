# Installation & Setup Checklist

## ✅ Pre-Installation Checklist

- [ ] Python 3.7+ installed on your system
  - Check: `python --version`
  - If needed, download from https://www.python.org/downloads/
  - During install: ✓ Check "Add Python to PATH"

- [ ] Internet connection (for pip install)
  - Needed to download dependencies

- [ ] Administrator access (recommended)
  - Helps with system monitoring access

---

## ✅ Installation Steps

### Step 1: Navigate to Project
```bash
[ ] Open command prompt/terminal
[ ] Type: cd "C:\Users\uttkarsh raj\OneDrive\Desktop\NM project"
[ ] Verify: You see the project files listed
```

### Step 2: Create Virtual Environment
```bash
[ ] Type: python -m venv venv
[ ] Wait: Takes 30-60 seconds
[ ] Should create a 'venv' folder
```

### Step 3: Activate Virtual Environment
```bash
[ ] Type: venv\Scripts\activate  (Windows)
  OR
[ ] Type: source venv/bin/activate  (macOS/Linux)
[ ] Verify: Command prompt shows (venv) prefix
```

### Step 4: Install Dependencies
```bash
[ ] Type: pip install -r requirements.txt
[ ] Wait: Downloads and installs packages
[ ] Verify: See "Successfully installed..."
    Should install: psutil, matplotlib, numpy
```

---

## ✅ Verification Checklist

### Test Python Installation
```bash
[ ] python --version
    Expected: Python 3.7+ 
```

### Test Pip
```bash
[ ] pip --version
    Expected: pip X.X from ... (python 3.x)
```

### Test Dependencies
```bash
[ ] python -c "import psutil; print('OK')"
    Expected: OK
[ ] python -c "import matplotlib; print('OK')"
    Expected: OK
[ ] python -c "import numpy; print('OK')"
    Expected: OK
```

### Test Project Import
```bash
[ ] python -c "from system_monitor import SystemMonitor; print('OK')"
    Expected: OK
[ ] python -c "from energy_calculator import EnergyCalculator; print('OK')"
    Expected: OK
```

---

## ✅ First Run Checklist

### Choose Your First Activity

**Option A: See Features Without Monitoring (Recommended)**
```bash
[ ] Ensure you're in project directory
[ ] Ensure (venv) is active
[ ] Type: python demo.py
[ ] Press Enter when prompts appear
[ ] Review generated plots
    - demo_power_over_time.png
    - demo_system_metrics.png
    - etc.
```

**Option B: Quick Live Monitoring (60 seconds)**
```bash
[ ] Ensure you're in project directory
[ ] Ensure (venv) is active
[ ] Close unnecessary programs (for clean data)
[ ] Type: python main.py 60
[ ] Watch the real-time stats scroll
[ ] Wait for monitoring to complete
[ ] Review the report (printed to console)
[ ] Check generated files:
    - energy_data/session_*.json
    - energy_reports/*.png
```

**Option C: Longer Monitoring (5 minutes)**
```bash
[ ] Same as Option B, but type: python main.py 300
[ ] Better data for trending analysis
```

---

## ✅ Post-Run Checklist

After running the application:

### Check Output Files
```bash
[ ] Navigate to project folder
[ ] Look for energy_data/ folder
    [ ] Contains: session_YYYYMMDD_HHMMSS.json
    [ ] Contains: export_YYYYMMDD_HHMMSS.csv
[ ] Look for energy_reports/ folder
    [ ] Contains: .png visualization files
```

### Review Console Report
```bash
[ ] Did you see "ENERGY CONSUMPTION SUMMARY"?
[ ] Did you see energy in kWh?
[ ] Did you see recommendations?
[ ] Did you see sustainability score?
```

### Verify Data Files
```bash
[ ] Open CSV file in Excel
    [ ] See timestamps?
    [ ] See power values?
    [ ] See CPU/Memory percentages?
[ ] JSON file is readable?
    [ ] Can open in text editor?
    [ ] Contains session metadata?
```

### Check Visualizations
```bash
[ ] Open PNG files in image viewer
    [ ] See power trend graph?
    [ ] See distribution histogram?
    [ ] See metrics charts?
[ ] Quality is good? (should be high-res)
```

---

## ✅ Troubleshooting Checklist

### "Command 'python' not found"
```bash
[ ] Check: python --version
[ ] If not found, add to PATH:
    - Right-click "This PC" → Properties
    - Advanced system settings
    - Environment Variables
    - Add Python install directory to PATH
    - Restart terminal
```

### "Module not found: psutil"
```bash
[ ] Ensure venv is active: (venv) should show
[ ] Try: pip install psutil matplotlib numpy
[ ] If still fails, reinstall:
    - deactivate
    - rm -r venv (or delete venv folder)
    - python -m venv venv
    - activate again
    - pip install -r requirements.txt
```

### "Permission denied" error
```bash
[ ] Try with admin/sudo:
    - Windows: Run as Administrator
    - Linux/Mac: sudo python main.py
[ ] Or run demo.py instead (needs less access)
```

### "Output shows high CPU usage"
```bash
[ ] During monitoring, CPU spikes are normal
[ ] If sustained high CPU, stop with Ctrl+C
[ ] Edit main.py:
    [ ] Change sampling_interval from 2.0 to 5.0
    [ ] This reduces monitoring overhead
```

### "Power values seem unrealistic"
```bash
[ ] Read CONFIGURATION.md for calibration
[ ] Compare to known power consumption
[ ] Adjust power coefficients if needed
[ ] Run baseline test on idle system
```

---

## ✅ Configuration Checklist

Before advanced usage:

### Basic Configuration Done
```bash
[ ] Read QUICK_START.md
[ ] Read PROJECT_SUMMARY.md
[ ] Understand what each module does
```

### Ready to Customize
```bash
[ ] Read CONFIGURATION.md if you want to:
    [ ] Change sampling frequency
    [ ] Adjust power model
    [ ] Change optimization thresholds
    [ ] Customize visualizations
```

### Ready to Extend
```bash
[ ] Read code comments in each module
[ ] Understand Simpson's Rule:
    [ ] Read SIMPSONS_RULE_GUIDE.md
    [ ] Look at energy_calculator.py
```

---

## ✅ Advanced Features Checklist

### Data Analysis
```bash
[ ] Learned how to open CSV in Excel
[ ] Generated multiple sessions
[ ] Compared power trends
[ ] Reviewed recommendations
```

### Automation
```bash
[ ] Created custom monitoring script
[ ] Set up scheduled hourly monitoring
[ ] Storing multiple days of data
[ ] Analyzing patterns over time
```

### Hardware Calibration
```bash
[ ] Measured idle power baseline
[ ] Adjusted BASE_POWER coefficient
[ ] Measured max CPU power
[ ] Adjusted CPU_COEFFICIENT
```

---

## ✅ Maintenance Checklist

Ongoing maintenance:

### Regular Monitoring
```bash
[ ] Run monitoring 1x per week
[ ] Save results for trending
[ ] Review recommendations
[ ] Implement suggested changes
```

### Data Management
```bash
[ ] Backup energy_data/ folder monthly
[ ] Delete old sessions if disk space needed
  (or run: logger.clear_old_sessions(keep_recent=10))
[ ] Keep energy_reports/ for comparison
```

### Documentation
```bash
[ ] Keep notes on changes you make
[ ] Document calibration values used
[ ] Record baseline measurements
[ ] Track improvements over time
```

### Updates
```bash
[ ] Check for library updates:
    pip list --outdated
[ ] Update if needed:
    pip install --upgrade psutil matplotlib numpy
```

---

## ✅ Optimization Implementation Checklist

After generating recommendations:

### High Priority Items
```bash
[ ] Implement top 3 recommendations
[ ] For each:
    [ ] Understand what it does
    [ ] Know how to implement
    [ ] Know how to verify it worked
    [ ] Re-run monitoring to confirm improvement
```

### Monitoring Progress
```bash
[ ] Before optimization: Baseline reading
[ ] Implement 1-3 recommendations
[ ] After 1 hour: Re-monitor
[ ] After 1 day: Compare data
[ ] Calculate: Power reduction percentage
```

### Document Results
```bash
[ ] Keep records of:
    [ ] What changes made
    [ ] Date of implementation
    [ ] Before/after power readings
    [ ] Estimated annual savings
    [ ] Carbon offset achieved
```

---

## ✅ Success Criteria

You're successful when:

```bash
[ ] ✓ Installation completed without errors
[ ] ✓ demo.py runs successfully
[ ] ✓ main.py runs for 60 seconds
[ ] ✓ Report is generated with content
[ ] ✓ Visualizations are created
[ ] ✓ Energy consumption is calculated
[ ] ✓ Recommendations are provided
[ ] ✓ Data files are saved (JSON + CSV)
[ ] ✓ You understand the results
[ ] ✓ You can identify optimization opportunities
```

---

## 📞 Getting Help

If something doesn't work:

1. **Check documentation**
   - [ ] QUICK_START.md (basic issues)
   - [ ] CONFIGURATION.md (customization)
   - [ ] README.md (comprehensive)
   - [ ] CODE COMMENTS (detailed implementation)

2. **Verify environment**
   - [ ] Is (venv) activated?
   - [ ] Are all dependencies installed?
   - [ ] Is Python 3.7+?
   - [ ] Do you have admin access?

3. **Try demo first**
   - [ ] Run: python demo.py
   - [ ] Does demo work?
   - [ ] Then try: python main.py 60

4. **Check error message**
   - [ ] Read full error message
   - [ ] Search documentation for keywords
   - [ ] Check TROUBLESHOOTING in README

---

## 🎯 Next Steps After Setup

1. **Day 1**: Run demo and main.py
2. **Week 1**: Understand recommendations
3. **Week 2**: Implement high-priority changes
4. **Week 3**: Compare before/after data
5. **Month 1**: Calculate energy savings
6. **Ongoing**: Track trends over time

---

## 📊 Quick Reference Commands

```bash
# Activate environment
venv\Scripts\activate

# Run demo (no live monitoring)
python demo.py

# Monitor for 60 seconds
python main.py 60

# Monitor for 5 minutes
python main.py 300

# Monitor for 1 hour
python main.py 3600

# Deactivate environment
deactivate

# Check if dependencies installed
pip list | find "psutil"  (Windows)
pip list | grep psutil    (Linux/Mac)
```

---

**Ready?** Start with the checklist items above! 🚀

**Questions?** Check the documentation files! 📚

**Let's monitor energy and save the planet!** 🌱⚡
