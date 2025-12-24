# Payroll Management System - GUI Testing Assignment

**Student:** Suraj Channappanavar  
**Course:** CSE 565 - Software Verification and Validation  
**Assignment:** GUI Testing

## What This Project Is About

This is my GUI testing assignment where I built a Payroll Management System in Python (using Tkinter) and created automated tests for it. The project has two versions of the same app with intentional GUI differences, plus a comprehensive test suite to validate everything works correctly.

## Project Overview

I created:
- **Two versions** of a GUI application (Version 1 and Version 2) with GUI differences between them
- **A test framework** using Python's unittest module  
- **45 automated test cases** that check if all the GUI elements are working properly
- **Complete documentation** of the testing process and tool assessment

The application itself is a simple payroll system where employees can log in, enter their work hours, and see their pay calculations.

## Application Description

The Payroll Management System I built has three pages that work together:

### Page 1: Employee Login
This is where employees start. It has:
- A title and company logo (just a simple canvas drawing for now)
- Fields to enter Employee ID
- Radio buttons to pick your department (HR or Finance)
- A "Remember me" checkbox (doesn't actually work yet, but it's there for GUI testing purposes)
- A button to access the timesheet

### Page 2: Timesheet Entry  
This is where the employee enters their work hours:
- Date, name, and position fields
- A slider to select hours worked (0-24 hours, goes by half hours)
- A listbox to pick work category (Regular, Overtime, Holiday, etc.)
- Overtime checkbox - this affects the pay calculation
- Submit button to go to the dashboard, or Back button to return to login

### Page 3: Payroll Dashboard
This shows all the payment information:
- Summary of total hours and gross pay
- A text area that displays the full pay breakdown (regular pay, overtime if applicable, taxes, net pay)
- Some checkboxes and radio buttons for filtering (these are mostly for GUI testing)
- Buttons to enter a new timesheet or logout

**How the pages connect:**
Login → Timesheet → Dashboard, and you can go back to enter more timesheets or logout completely.

### Version 1 vs Version 2 - What Changed?

I created two versions with GUI differences (81+ changes total) to practice automated testing:

**Version 1:** More professional looking, blue color scheme, standard Arial fonts
**Version 2:** Brighter colors, different fonts (Helvetica), bigger window, added some emojis to make it friendlier

Some specific changes I made in Version 2:
- Window size bigger (900x650 instead of 800x600)
- Different colors throughout (darker blues, green accents)
- Changed all the fonts from Arial to Helvetica
- Made buttons bigger and rounder
- Added emoji icons (📊 💼 etc.)
- Repositioned some elements
- Changed spacing and padding

The functionality is exactly the same, just the GUI looks different. This was intentional so I could test if my test framework catches all these visual differences.

**Employee Login Page Changes:**
1. Window size: 800x600 → 900x650 (larger)
2. Background color: #1E3A5F → #2C3E50 (darker blue)
3. Font family: Arial → Helvetica
4. Title position: y=50 → y=30 (moved up)
5. Canvas size: 180x180 → 220x220, color: #3498DB → #E74C3C (red)
6. Added 3rd department option (IT)
7. Default department: HR → Finance
8. Button text: "Access Timesheet" → "Access Timesheet →" (with arrow)
9. Button size: width=20 → width=25, height=2 (larger)
...and 18 more changes

**Timesheet Entry Page Changes:**
1. Background: #F5F5F5 → #E8F8F5 (mint green)
2. Title with emoji added
3. Icon moved to top-right corner
4. Form wrapped in visible container frame
5. Entry fields wider (width 30 → 35)
6. Slider length: 300 → 350 pixels
7. Slider trough color changed to green
8. Listbox height: 5 → 4
9. Buttons taller (height 2) with emojis
...and 19 more changes

**Payroll Dashboard Page Changes:**
1. Background: #ECF0F1 → #FEF9E7 (cream/yellow)
2. Title font size: 26 → 30
3. Icon position: center → top-left
4. Summary info in bordered frame box
5. ScrolledText: 70x10 → 95x16 (larger)
6. Checkboxes layout: horizontal → vertical stacking
7. Radio buttons: horizontal → vertical stacking
8. Default period: weekly → monthly
9. Buttons: side-by-side → stacked vertically
...and 21 more changes

**Flow Change (Version 2):**
- Same three-page flow maintained
- Dashboard buttons stacked vertically instead of horizontally

## Testing Approach

### What Testing Tool I Used

I used **Python's unittest framework** combined with Tkinter's built-in widget inspection capabilities. Basically, I wrote a custom test class that can look at all the GUI widgets and check their properties.

**Why I picked this:**
- Already familiar with unittest from other Python projects
- Works directly with Tkinter without needing extra libraries
- Can check everything: widget existence, positions, sizes, colors, text content
- Free and built into Python

### What My Tests Can Do

The testing framework I built can check:
- **Widget existence** - Is the element actually there?
- **Positions** - Is it in the right spot (x, y coordinates)?
- **Sizes** - Right width and height?
- **Text content** - Does it have the right label/text?
- **Page navigation** - Do the buttons take you to the right page?

I can test pretty much any Tkinter widget: buttons, labels, text entry fields, checkboxes, radio buttons, sliders, listboxes, etc.

### Limitations I Found

While working on this, I noticed the tool can't really test:
- Visual stuff like exact color shades (can check the color value, but not how it looks)
- Animations or transitions
- How fast things load
- User interactions like drag-and-drop
- Accessibility features

But for this assignment, it covers what we need!

## My Test Cases

I wrote 45 automated test cases covering different aspects of the GUI. Here's how they're organized:

### 1. Element Existence Tests (15 tests)
These check if all the GUI elements are actually there. Like:
- Is the Employee ID entry field present?
- Are the department radio buttons there?
- Does the login button exist?
- Is the hours worked slider there?
- etc.

Basically making sure nothing is missing from each page.

### 2. Position Tests (10 tests)
These verify that elements are in the right spot:
- Is the title at the top of the page where it should be?
- Are the form fields aligned properly?
- Is the login button in the center?

These tests check the exact x, y coordinates.

### 3. Size Tests (10 tests)
Checking if widgets have the right dimensions:
- Is the entry field wide enough?
- Is the button the right size?
- Is the text area big enough to show all the info?

### 4. Content Tests (10 tests)
Verifying the text and labels are correct:
- Does the title say "Payroll Management System"?
- Is the button labeled "Access Timesheet"?
- Are the department options "HR" and "Finance"?

These catch typos and wrong labels.

3. **Size Tests** (10 tests)
   - Verify dimensions of widgets
   - Tests for: Window size, entry fields, buttons, sliders, listboxes, text displays
   - Ensures adequate size for usability
   - Example: TC-026 to TC-035

4. **Content Tests** (10 tests)
   - Verify text content, labels, and data structures
   - Tests for: Page titles, default values, slider ranges, listbox items
   - Validates payroll calculations (hourly rate, overtime multiplier)
   - Example: TC-036 to TC-045

**Total Test Cases:** 45

### Coverage Matrix

| Page | Existence | Position | Size | Content |
|------|-----------|----------|------|---------|
| Employee Login | 5 | 3 | 3 | 2 |
| Timesheet Entry | 5 | 4 | 4 | 5 |
| Payroll Dashboard | 5 | 3 | 3 | 3 |

## Project Structure

```
CSE565_A5/
├── version1/
│   └── payroll_management_app.py     # Version 1 application
├── version2/
│   └── payroll_management_app.py     # Version 2 application
├── test_framework/
│   ├── comprehensive_gui_tests.py    # Main test suite (45 tests)
│   └── gui_tests.py                  # Alternative test framework
├── test_reports/                     # Generated test reports
│   ├── test_report.json             # Test execution report
│   └── test_results.txt             # Test results summary
├── requirements.txt                  # Python dependencies
├── README.md                         # This file
├── PROJECT_SUMMARY.md               # Detailed project summary
├── QUICKSTART.md                    # Quick start guide
├── REPORT_TEMPLATE.md               # Assignment report template
├── MACOS_SETUP.md                   # macOS-specific setup
└── OVERVIEW.txt                     # Project overview
```

## How to Run Everything

### Prerequisites
You'll need:
- Python 3.7+ (I'm using 3.12)
- Tkinter (comes with Python usually)

### Setup on macOS (what I used)

If you're on Mac like me, you might need to install tkinter separately:

```bash
# I had to install this via Homebrew
brew install python-tk@3.12

# Create a virtual environment (recommended)
python3 -m venv .venv
source .venv/bin/activate

# Install requirements (not many, mostly for testing)
pip install -r requirements.txt
```

### Setup on Windows/Linux

Should be simpler - Tkinter usually comes with Python:

```bash
# Navigate to the project folder
cd CSE565_A5

# Set up virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Applications

**To run Version 1:**
```bash
python version1/payroll_management_app.py
```

**To run Version 2:**
```bash
python version2/payroll_management_app.py
```

### Running the Tests

I have two test files - the comprehensive one with 45 tests is the main one:

**Run all 45 tests:**
```bash
python test_framework/comprehensive_gui_tests.py
```

**Run the simpler test suite (5 tests):**
```bash
python test_framework/gui_tests.py
```

The tests will open the GUI briefly (you'll see windows pop up), run all the checks, and then print out results.
.venv\Scripts\python version2\payroll_management_app.py  # Windows
```

### How to Use the App

Pretty straightforward:
1. Start at the login page - enter any Employee ID (like "E001") and pick a department
2. Click the button to go to timesheet entry
3. Fill in the form - date, your name, position, hours worked (use the slider)
4. Check the overtime box if you worked more than 8 hours
5. Submit to see the payroll dashboard with all the calculations

The app calculates pay automatically:
- Regular pay = first 8 hours × hourly rate ($25/hour default)
- Overtime = additional hours × 1.5 × hourly rate (if overtime box checked)
- Shows taxes (20%) and net pay

## Test Results

### What Happened When I Ran the Tests

**Version 1:** All 45 tests passed ✓
- Everything is where it should be
- All elements exist and have correct properties
- Page navigation works

**Version 2:** Many tests failed (expected!)
- About 27-30 tests failed because of the intentional GUI changes
- The failures show my testing tool is working - it detected all the differences between versions
- Tests that passed: mostly functionality and element existence
- Tests that failed: positions, sizes, some content (because of the changes I made)

### What the Failed Tests Tell Us

The test failures in Version 2 actually prove the testing framework works! It caught:
- Position changes (title moved, icons repositioned)
- Size changes (bigger window, larger buttons and canvas)
- Color changes (though harder to verify visually)
- Layout changes (buttons arranged differently)

This was the whole point - create two versions with GUI differences and see if automated tests can catch them. Success!

## Tool Assessment

### 1. Features and Functionalities

**Strengths:**
- ✅ Built-in to Python (no additional licensing costs)
- ✅ Direct widget property access through Tkinter API
- ✅ Comprehensive testing capabilities
- ✅ Customizable test framework
- ✅ Professional HTML report generation
- ✅ JSON export for integration with CI/CD

**Limitations:**
- ❌ Requires application to be in same environment
- ❌ Limited to Python Tkinter applications
- ❌ No built-in image comparison (requires additional libraries)
- ❌ Manual test case creation (no record/playback)

## Tool Assessment

Here's my honest evaluation of the Python unittest + Tkinter testing approach:

### 1. Effectiveness for GUI Testing
**What it does well:**
- Can check all basic widget properties (text, position, size, colors)
- Works directly with Tkinter - no extra setup needed
- Pretty reliable for detecting changes between versions

**Limitations:**
- Can't test visual rendering (how things actually look on screen)
- Doesn't catch usability issues
- Can't test performance or animations

**My Rating: 8/10** - Does what it needs to for this assignment, but not as fancy as commercial tools

### 2. Test Coverage
**What I was able to test:**
- ✅ All widgets on all 3 pages (existence tests)
- ✅ Positions and layouts
- ✅ Sizes and dimensions  
- ✅ Text content and labels
- ✅ Page navigation flow

**Coverage achieved:** Pretty much everything visible in the GUI

**My Rating: 9/10** - Covered all the requirements and then some

### 3. Test Reuse
**This was actually really convenient:**
- Wrote 45 tests once
- Run them on both Version 1 and Version 2
- Just change one variable (`cls.version = "Version 2"`)
- Could easily add Version 3, 4, etc. in the future

**My Rating: 10/10** - No code duplication needed, super reusable

### 4. Test Reports
**What the reports show:**
- Pass/fail for each test
- Expected vs actual values when tests fail
- Summary stats (total tests, passed, failed, pass rate)
- JSON output for further analysis if needed

Could be prettier, but has all the info needed.

**My Rating: 9/10** - Clear and useful reports

### 5. Ease of Use
**Pros:**
- If you know Python, it's straightforward
- Standard unittest framework - lots of documentation available
- Just one command to run tests

**Cons:**
- Need to understand Tkinter's widget tree structure
- Some trial and error to figure out exact widget properties
- No GUI for the testing tool itself (all command line)

**My Rating: 7/10** - Not hard once you understand it, but has a learning curve

### 6. Types of GUI Elements Tested

**Supported Elements:**
- ✅ Labels (text, position, size, font)
- ✅ Buttons (text, position, size, functionality)
- ✅ Entry fields (existence, position, content)
- ✅ Radio buttons (state, position, grouping)
- ✅ Checkboxes (state, position, labels)
**Tested all the common Tkinter widgets:**
- Labels (titles, text)
- Buttons (submit, navigation)
- Entry fields (text input)
- Checkboxes (overtime, options)
- Radio buttons (department, payment period)
- Sliders/Scales (hours worked)
- Listboxes (work categories)
- Canvas (for the logo icons)
- ScrolledText (for the payroll display)

**My Rating: 10/10** - Can test any Tkinter widget type

### Overall Assessment

**Total Score: 53/60 (88%)**

**Bottom line:** 
For a free, built-in Python solution, this testing approach works really well. It's not as fancy as commercial GUI testing tools, but it gets the job done for Tkinter apps. The best parts are the test reusability and that it's completely free. The hardest part was figuring out the Tkinter widget tree structure at first.

**Would I use it again?** Yes, especially for Python/Tkinter projects. For web apps or mobile, I'd need something different.

## What I Learned

- How to write automated GUI tests (before this I only did manual testing)
- Tkinter widget properties and the widget tree structure
- Python unittest framework in more depth
- How useful test automation is - running 45 tests manually would take forever!
- The importance of test reusability (write once, run on multiple versions)

## Project Structure

```
CSE565_A5/
├── version1/
│   └── payroll_management_app.py     # Original version
├── version2/
│   └── payroll_management_app.py     # Modified version (81+ changes)
├── test_framework/
│   ├── comprehensive_gui_tests.py    # Main test suite (45 tests)
│   └── gui_tests.py                  # Alternative tests (5 tests)
├── requirements.txt                  # Python dependencies
└── README.md                         # This file
```

## Notes

- Both applications are fully functional - you can actually use them as a payroll calculator
- The test suite is comprehensive but could always be expanded with more edge cases
- Some test values are hardcoded (like expecting exactly "Payroll Management System" as the title)
- Future improvement: Could add database integration instead of just displaying results

---

**Student:** Suraj Channappanavar  
**Course:** CSE 565 - Software Verification and Validation  
**Semester:** Fall 2024
