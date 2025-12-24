# Quick Start Guide

Quick guide to get the Payroll Management app running and test it.

## Setup (took me about 5-10 minutes first time)

### If you're on macOS (like me)

```bash
# First, install tkinter - it doesn't come with Mac Python by default
brew install python-tk@3.12

# Go to the project folder
cd CSE565_A5

# Set up a virtual environment (keeps things clean)
python3 -m venv .venv

# Activate it
source .venv/bin/activate

# Install the few packages needed
pip install -r requirements.txt
```

### If you're on Linux or Windows

Should be easier - tkinter usually comes with Python:

```bash
cd CSE565_A5
python3 -m venv .venv
source .venv/bin/activate  # Linux
# OR
.venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

## Running the Apps

### Version 1 (the original)

```bash
python version1/payroll_management_app.py
```

### Version 2 (the one with all the GUI changes)

```bash
python version2/payroll_management_app.py
```

## Running the Tests

### All 45 tests (the comprehensive one)

```bash
python test_framework/comprehensive_gui_tests.py
```

This will take maybe 10-15 seconds. You'll see windows pop up briefly.

### Just the 5 basic tests

```bash
python test_framework/gui_tests.py
```

Runs faster, but doesn't test as much.

## How to Actually Use the App

1. **Login screen:** Just type any employee ID (I usually use "E001"), pick a department, click the button
2. **Timesheet:** Fill in your name, use the slider for hours (try 10 hours), check the overtime box if you worked more than 8, click Submit
3. **Dashboard:** Shows your pay calculation. Regular time is 8 hrs × $25, overtime is the rest × $37.50

Then you can enter another timesheet or logout.

## Common Issues I Ran Into

### "python command not found"
Use `python3` instead - that's what worked for me on Mac

### "No module named '_tkinter'"
This means tkinter isn't installed. Fix:
```bash
# macOS
brew install python-tk@3.12

# Ubuntu/Debian  
sudo apt-get install python3-tk

# Fedora
sudo dnf install python3-tkinter
```

### "ModuleNotFoundError: No module named 'PIL'"
Just install Pillow:
```bash
pip install Pillow
```

## File Structure (what's what)

```
CSE565_A5/
├── version1/payroll_management_app.py  ← The original app
├── version2/payroll_management_app.py  ← Modified version (81+ changes)
├── test_framework/
│   ├── comprehensive_gui_tests.py      ← Main tests (45 tests)
│   └── gui_tests.py                    ← Simpler tests (5 tests)
└── README.md                           ← Full documentation
```

## Testing Tips

- Tests will open and close windows automatically - don't touch them
- If a test hangs, just press Ctrl+C to stop it
- Version 1 tests should all pass
- Version 2 tests will have some failures (that's expected - it's testing the differences!)

---

For more details, check out README.md
