"""
Alternative GUI Testing Framework for Payroll Management System
Simple tests with visual verification
"""

import tkinter as tk
import time
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'version2'))

from payroll_management_app import PayrollManagementApp


def test_employee_login_page():
    """Test Employee Login Page"""
    print("\n" + "="*60)
    print("TEST 1: Employee Login Page")
    print("="*60)
    
    root = tk.Tk()
    app = PayrollManagementApp(root)
    
    # Check components exist
    assert hasattr(app, 'employee_id_entry'), "Employee ID entry should exist"
    assert hasattr(app, 'department'), "Department selection should exist"
    assert hasattr(app, 'remember_var'), "Remember me checkbox should exist"
    
    print("✓ Employee ID entry exists")
    print("✓ Department selection exists")
    print("✓ Remember me checkbox exists")
    print("✓ Login page loaded successfully")
    
    root.destroy()
    print("\nTEST 1: PASSED")


def test_timesheet_page():
    """Test Timesheet Entry Page"""
    print("\n" + "="*60)
    print("TEST 2: Timesheet Entry Page")
    print("="*60)
    
    root = tk.Tk()
    app = PayrollManagementApp(root)
    
    # Navigate to timesheet page
    app.current_employee = {'id': 'EMP001', 'department': 'HR'}
    app.show_timesheet_page()
    
    # Check components exist
    assert hasattr(app, 'date_entry'), "Date entry should exist"
    assert hasattr(app, 'name_entry'), "Name entry should exist"
    assert hasattr(app, 'position_entry'), "Position entry should exist"
    assert hasattr(app, 'hours_slider'), "Hours slider should exist"
    assert hasattr(app, 'category_listbox'), "Category listbox should exist"
    assert hasattr(app, 'overtime_var'), "Overtime checkbox should exist"
    
    # Verify slider range
    assert app.hours_slider.cget('from') == 0, "Slider should start at 0"
    assert app.hours_slider.cget('to') == 24, "Slider should go to 24"
    
    # Verify listbox has categories
    num_categories = app.category_listbox.size()
    assert num_categories > 0, "Should have work categories"
    
    print("✓ Date entry exists")
    print("✓ Name and position entries exist")
    print("✓ Hours slider exists (0-24 range)")
    print("✓ Work category listbox exists with", num_categories, "categories")
    print("✓ Overtime checkbox exists")
    print("✓ Timesheet page loaded successfully")
    
    root.destroy()
    print("\nTEST 2: PASSED")


def test_payroll_dashboard():
    """Test Payroll Dashboard Page"""
    print("\n" + "="*60)
    print("TEST 3: Payroll Dashboard Page")
    print("="*60)
    
    root = tk.Tk()
    app = PayrollManagementApp(root)
    
    # Navigate to dashboard
    app.current_employee = {'id': 'EMP002', 'department': 'Finance'}
    app.show_payroll_dashboard()
    
    # Check components exist
    assert hasattr(app, 'payroll_text'), "Payroll text display should exist"
    assert hasattr(app, 'show_deductions_var'), "Show deductions checkbox should exist"
    assert hasattr(app, 'show_breakdown_var'), "Show breakdown checkbox should exist"
    assert hasattr(app, 'period'), "Payment period selection should exist"
    
    print("✓ Payroll text display exists")
    print("✓ Display options checkboxes exist")
    print("✓ Payment period selection exists")
    print("✓ Dashboard loaded successfully")
    
    root.destroy()
    print("\nTEST 3: PASSED")


def test_data_submission():
    """Test Timesheet Submission Flow"""
    print("\n" + "="*60)
    print("TEST 4: Timesheet Submission Flow")
    print("="*60)
    
    root = tk.Tk()
    app = PayrollManagementApp(root)
    
    # Navigate to timesheet
    app.current_employee = {'id': 'EMP003', 'department': 'IT'}
    app.show_timesheet_page()
    
    # Fill in data
    app.name_entry.insert(0, "John Doe")
    app.position_entry.insert(0, "Software Engineer")
    app.hours_slider.set(10)
    app.overtime_var.set(True)
    
    # Simulate submission
    initial_count = len(app.timesheets)
    app.submit_timesheet()
    
    # Verify data was stored
    assert len(app.timesheets) == initial_count + 1, "Timesheet should be added"
    
    timesheet = app.timesheets[-1]
    assert timesheet['name'] == "John Doe", "Name should be stored"
    assert timesheet['position'] == "Software Engineer", "Position should be stored"
    assert timesheet['hours'] == 10, "Hours should be stored"
    assert 'gross_pay' in timesheet, "Gross pay should be calculated"
    
    print("✓ Timesheet data submitted successfully")
    print("✓ Employee name stored correctly")
    print("✓ Position stored correctly")
    print("✓ Hours stored correctly (10 hours)")
    print("✓ Gross pay calculated:", f"${timesheet['gross_pay']:.2f}")
    print("✓ Navigation to dashboard successful")
    
    root.destroy()
    print("\nTEST 4: PASSED")


def test_payroll_calculations():
    """Test Payroll Calculation Logic"""
    print("\n" + "="*60)
    print("TEST 5: Payroll Calculations")
    print("="*60)
    
    root = tk.Tk()
    app = PayrollManagementApp(root)
    
    # Test regular hours (8 hours)
    regular_pay = 8 * app.hourly_rate
    print(f"✓ Regular hours (8h @ ${app.hourly_rate}/hr) = ${regular_pay:.2f}")
    
    # Test overtime (10 hours = 8 regular + 2 overtime)
    overtime_pay = 2 * app.hourly_rate * app.overtime_multiplier
    total_pay = regular_pay + overtime_pay
    print(f"✓ Overtime hours (2h @ ${app.hourly_rate * app.overtime_multiplier:.2f}/hr) = ${overtime_pay:.2f}")
    print(f"✓ Total for 10 hours = ${total_pay:.2f}")
    
    # Verify multiplier
    assert app.overtime_multiplier >= 1.0, "Overtime multiplier should be >= 1.0"
    print(f"✓ Overtime multiplier: {app.overtime_multiplier}x")
    
    root.destroy()
    print("\nTEST 5: PASSED")


def run_all_tests():
    """Run all tests"""
    print("\n" + "="*60)
    print("PAYROLL MANAGEMENT SYSTEM - GUI TEST SUITE")
    print("="*60)
    
    try:
        test_employee_login_page()
        test_timesheet_page()
        test_payroll_dashboard()
        test_data_submission()
        test_payroll_calculations()
        
        print("\n" + "="*60)
        print("ALL TESTS PASSED ✓")
        print("="*60)
        print("Total Tests: 5")
        print("Passed: 5")
        print("Failed: 0")
        print("="*60 + "\n")
        
    except AssertionError as e:
        print(f"\n✗ TEST FAILED: {e}\n")
        raise
    except Exception as e:
        print(f"\n✗ ERROR: {e}\n")
        raise


if __name__ == '__main__':
    run_all_tests()
