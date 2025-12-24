#!/usr/bin/env python3
"""
Test Execution Script
Runs all GUI tests for both versions and generates reports
"""

import subprocess
import sys
import os
from datetime import datetime


def print_banner(text):
    """Print a formatted banner"""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70 + "\n")


def run_tests_for_version(version_num):
    """Run tests for a specific version"""
    print_banner(f"Testing Version {version_num}")
    
    # Update the version in the test file
    test_file = "test_framework/comprehensive_gui_tests.py"
    
    # Read the file
    with open(test_file, 'r') as f:
        content = f.read()
    
    # Update version
    if version_num == 1:
        content = content.replace('cls.version = "Version 2"', 'cls.version = "Version 1"')
    else:
        content = content.replace('cls.version = "Version 1"', 'cls.version = "Version 2"')
    
    # Write back
    with open(test_file, 'w') as f:
        f.write(content)
    
    # Run tests
    print(f"Executing test suite for Version {version_num}...")
    result = subprocess.run(
        [sys.executable, test_file],
        capture_output=True,
        text=True
    )
    
    print(result.stdout)
    if result.stderr:
        print("Errors:", result.stderr)
    
    return result.returncode


def main():
    """Main execution function"""
    print_banner("GUI Testing Assignment - Automated Test Execution")
    print("Student Management System")
    print(f"Execution started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    # Create necessary directories
    os.makedirs("test_reports", exist_ok=True)
    os.makedirs("screenshots", exist_ok=True)
    
    print("Step 1: Running tests for Version 1...")
    returncode_v1 = run_tests_for_version(1)
    
    print("\nStep 2: Running tests for Version 2...")
    returncode_v2 = run_tests_for_version(2)
    
    print_banner("Test Execution Complete")
    
    print("Test Reports Generated:")
    print("  - Check 'test_reports/' directory for HTML and JSON reports")
    print("  - Version 1 reports: test_report_v1_*.html")
    print("  - Version 2 reports: test_report_v2_*.html")
    
    print("\nNext Steps:")
    print("  1. Review test reports in your browser")
    print("  2. Compare Version 1 vs Version 2 results")
    print("  3. Document findings in your PDF report")
    
    if returncode_v1 == 0 and returncode_v2 == 0:
        print("\n✓ All tests executed successfully!")
        return 0
    else:
        print("\n⚠ Some tests encountered issues. Please review the output.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
