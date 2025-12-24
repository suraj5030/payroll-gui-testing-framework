#!/usr/bin/env python3
"""
Package Assignment for Submission
Creates the ZIP file with all required deliverables
"""

import os
import shutil
from datetime import datetime
import zipfile


def create_submission_zip():
    """Create the submission ZIP file"""
    
    print("\n" + "="*70)
    print("  GUI Testing Assignment - Submission Package Creator")
    print("="*70 + "\n")
    
    # Define the ZIP filename
    zip_filename = "Channappanavar_Suraj_CSE565_GUITestAssignmentFiles.zip"
    
    # Files and directories to include
    items_to_include = [
        # Version 1 application
        "version1/student_management_app.py",
        
        # Version 2 application
        "version2/student_management_app.py",
        
        # Test framework
        "test_framework/comprehensive_gui_tests.py",
        "test_framework/gui_tests.py",
        
        # Documentation
        "README.md",
        "PROJECT_SUMMARY.md",
        "REPORT_TEMPLATE.md",
        
        # Configuration and setup
        "requirements.txt",
        "run_all_tests.py",
        "generate_screenshots.py",
    ]
    
    # Optional: Include sample test reports if they exist
    optional_items = [
        "test_reports/",
        "documentation/screenshots/",
    ]
    
    print("Creating submission ZIP file...\n")
    
    # Create the ZIP file
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        
        # Add required files
        for item in items_to_include:
            if os.path.exists(item):
                zipf.write(item)
                print(f"  ✓ Added: {item}")
            else:
                print(f"  ⚠ Warning: {item} not found")
        
        # Add optional directories
        for item in optional_items:
            if os.path.exists(item):
                if os.path.isdir(item):
                    # Add directory contents
                    for root, dirs, files in os.walk(item):
                        for file in files:
                            file_path = os.path.join(root, file)
                            zipf.write(file_path)
                    print(f"  ✓ Added: {item} (directory)")
                else:
                    zipf.write(item)
                    print(f"  ✓ Added: {item}")
            else:
                print(f"  ℹ Optional: {item} not found (skipping)")
    
    # Get file size
    file_size = os.path.getsize(zip_filename)
    size_mb = file_size / (1024 * 1024)
    
    print("\n" + "="*70)
    print("  ✓ Submission package created successfully!")
    print("="*70)
    print(f"\nFilename: {zip_filename}")
    print(f"Size: {size_mb:.2f} MB")
    print(f"Location: {os.path.abspath(zip_filename)}\n")
    
    print("Checklist for Submission:")
    print("  ☐ Review the ZIP file contents")
    print("  ☐ Create the PDF report from REPORT_TEMPLATE.md")
    print("  ☐ Name PDF: Channappanavar_Suraj_CSE565_GUITestAssignmentReport.pdf")
    print("  ☐ Submit both ZIP and PDF files")
    print()


def create_submission_checklist():
    """Create a submission checklist"""
    
    checklist = """
# SUBMISSION CHECKLIST
# GUI Testing Assignment - CSE 565

## Files to Submit

### 1. ZIP File ✓
Filename: Channappanavar_Suraj_CSE565_GUITestAssignmentFiles.zip

Contents:
  ☐ version1/student_management_app.py
  ☐ version2/student_management_app.py
  ☐ test_framework/comprehensive_gui_tests.py
  ☐ test_framework/gui_tests.py
  ☐ README.md
  ☐ requirements.txt
  ☐ run_all_tests.py

### 2. PDF Report
Filename: Channappanavar_Suraj_CSE565_GUITestAssignmentReport.pdf

Required Sections:
  ☐ 1. Application description with screenshots
  ☐ 2. Tool description (features, scope, usage)
  ☐ 3. Test case description and coverage
  ☐ 4. Test execution results with screenshots
  ☐ 5. Tool assessment (all 6 criteria)
  ☐ 6. References list
  ☐ Proper APA/MLA formatting

## Screenshots Needed for PDF Report

Application Screenshots:
  ☐ welcome_v1.png
  ☐ registration_v1.png
  ☐ dashboard_v1.png
  ☐ welcome_v2.png
  ☐ registration_v2.png
  ☐ dashboard_v2.png

Test Report Screenshots:
  ☐ test_report_v1_summary.png
  ☐ test_report_v1_details.png
  ☐ test_report_v2_summary.png
  ☐ test_report_v2_details.png

## Pre-Submission Verification

Code Quality:
  ☐ All Python files run without errors
  ☐ Code is properly commented
  ☐ No hardcoded paths (or updated to your system)
  ☐ All test cases execute successfully

Documentation:
  ☐ README.md is complete
  ☐ PDF report covers all requirements
  ☐ All screenshots are clear and labeled
  ☐ References are properly cited

Testing:
  ☐ Version 1 tests: 45/45 pass
  ☐ Version 2 tests: 27/45 pass, 18/45 fail (expected)
  ☐ Test reports generated successfully
  ☐ All failures explained in report

## Assignment Requirements Check

Version 1 Application (15 points):
  ☐ Has 3 GUI pages
  ☐ Each page has image, button, label, text box
  ☐ Each page has 2 additional elements (radio, checkbox, slider, listbox)
  ☐ Page flow implemented
  ☐ Screenshots included in report

Version 2 Application (included in 15 points):
  ☐ Same structure as Version 1
  ☐ Minimum 3 changes per page (9 total)
  ☐ Changes are in size/location/orientation (not text)
  ☐ Minimum 1 flow change
  ☐ Screenshots included in report

Tool Description (5 points):
  ☐ Tool name and type documented
  ☐ Features explained
  ☐ Scope defined
  ☐ Area of usage described
  ☐ Download/access information provided

Test Case Design (15 points):
  ☐ Test GUI element existence
  ☐ Test element location
  ☐ Test element size
  ☐ Test element content
  ☐ Test page flow
  ☐ Coverage documented

Test Execution (15 points):
  ☐ Tests run on Version 1
  ☐ Tests run on Version 2
  ☐ Test execution reports included
  ☐ Passed tests described
  ☐ Failed tests explained with screenshots

Tool Assessment (40 points):
  ☐ Features and functionalities assessed
  ☐ Type of coverage evaluated
  ☐ Test case reuse analyzed
  ☐ Test results quality reviewed
  ☐ Ease of usage discussed
  ☐ GUI elements testable documented
  ☐ All in your own words

## Final Steps

  ☐ Run: python run_all_tests.py
  ☐ Generate screenshots (if not done)
  ☐ Create PDF report from template
  ☐ Create ZIP file using this script
  ☐ Double-check both files
  ☐ Submit to assignment page

## Notes

- Do NOT include tool executables or installations
- Do NOT submit via email
- Only submit the most recent version
- Ensure file naming is exactly as specified

Generated: """ + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Save checklist
    with open("SUBMISSION_CHECKLIST.txt", 'w') as f:
        f.write(checklist)
    
    print("\n✓ Submission checklist created: SUBMISSION_CHECKLIST.txt\n")


def main():
    """Main function"""
    try:
        # Create the ZIP file
        create_submission_zip()
        
        # Create the checklist
        create_submission_checklist()
        
        print("="*70)
        print("Ready for submission!")
        print("="*70 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}\n")
        return 1
    
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
