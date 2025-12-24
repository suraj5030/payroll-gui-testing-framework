"""
Advanced GUI Test Cases for Payroll Management System
Using direct tkinter widget inspection and property validation
"""

import unittest
import tkinter as tk
import time
import json
from datetime import datetime
import os


class TkinterGUITester:
    """
    Direct GUI testing framework for Tkinter applications
    Tests GUI elements by directly inspecting widget properties
    """
    
    def __init__(self, app_class):
        self.app_class = app_class
        self.root = None
        self.app = None
        self.test_results = []
    
    def setup(self):
        """Initialize the application for testing"""
        self.root = tk.Tk()
        self.root.withdraw()  # Hide window during testing
        self.app = self.app_class(self.root)
    
    def teardown(self):
        """Clean up after testing"""
        if self.root:
            self.root.quit()
            self.root.destroy()
    
    def get_widget_info(self, widget):
        """Extract information about a widget"""
        info = {
            'type': widget.winfo_class(),
            'x': widget.winfo_x(),
            'y': widget.winfo_y(),
            'width': widget.winfo_width(),
            'height': widget.winfo_height(),
            'visible': widget.winfo_ismapped()
        }
        
        # Get text content if available
        if isinstance(widget, tk.Label):
            info['text'] = widget.cget('text')
            info['font'] = widget.cget('font')
        elif isinstance(widget, tk.Button):
            info['text'] = widget.cget('text')
        elif isinstance(widget, tk.Entry):
            info['value'] = widget.get()
        
        return info
    
    def find_widgets_by_type(self, widget_type):
        """Find all widgets of a specific type"""
        widgets = []
        
        def search(widget):
            if widget.winfo_class() == widget_type:
                widgets.append(widget)
            for child in widget.winfo_children():
                search(child)
        
        if self.root:
            search(self.root)
        
        return widgets
    
    def find_widget_by_text(self, text):
        """Find widget containing specific text"""
        def search(widget):
            try:
                if isinstance(widget, (tk.Label, tk.Button)):
                    if widget.cget('text') == text:
                        return widget
            except:
                pass
            
            for child in widget.winfo_children():
                result = search(child)
                if result:
                    return result
            return None
        
        if self.root:
            return search(self.root)
        return None


# Import the application class
import sys
sys.path.insert(0, os.path.dirname(__file__))


class PayrollManagementTestSuite(unittest.TestCase):
    """
    Comprehensive test suite for Payroll Management System GUI
    Tests organized by categories: Existence, Position, Size, Content, and Flow
    """
    
    @classmethod
    def setUpClass(cls):
        """Set up test environment"""
        cls.test_results = {
            'existence_tests': [],
            'position_tests': [],
            'size_tests': [],
            'content_tests': [],
            'flow_tests': []
        }
    
    def setUp(self):
        """Initialize for each test"""
        # Import the app dynamically
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'version2'))
        from payroll_management_app import PayrollManagementApp
        
        self.tester = TkinterGUITester(PayrollManagementApp)
        self.tester.setup()
        self.root = self.tester.root
        self.app = self.tester.app
    
    def tearDown(self):
        """Clean up after each test"""
        self.tester.teardown()
    
    # ======================
    # EXISTENCE TESTS (15 tests)
    # ======================
    
    def test_001_employee_login_page_exists(self):
        """Test 1: Verify Employee Login page loads"""
        self.assertIsNotNone(self.app)
        widgets = self.tester.find_widgets_by_type('Label')
        self.assertGreater(len(widgets), 0, "Employee login page should have labels")
    
    def test_002_employee_id_entry_exists(self):
        """Test 2: Verify Employee ID entry field exists"""
        self.assertTrue(hasattr(self.app, 'employee_id_entry'))
        self.assertIsInstance(self.app.employee_id_entry, tk.Entry)
    
    def test_003_department_selection_exists(self):
        """Test 3: Verify department radio buttons exist"""
        self.assertTrue(hasattr(self.app, 'department'))
        self.assertIsInstance(self.app.department, tk.StringVar)
        radio_buttons = self.tester.find_widgets_by_type('Radiobutton')
        self.assertGreaterEqual(len(radio_buttons), 2, "Should have at least 2 department options")
    
    def test_004_login_button_exists(self):
        """Test 4: Verify login button exists"""
        buttons = self.tester.find_widgets_by_type('Button')
        self.assertGreater(len(buttons), 0, "Login page should have buttons")
    
    def test_005_remember_me_checkbox_exists(self):
        """Test 5: Verify remember me checkbox exists"""
        self.assertTrue(hasattr(self.app, 'remember_var'))
        checkboxes = self.tester.find_widgets_by_type('Checkbutton')
        self.assertGreater(len(checkboxes), 0, "Should have checkboxes")
    
    def test_006_timesheet_page_navigation_exists(self):
        """Test 6: Verify timesheet page can be accessed"""
        self.assertTrue(hasattr(self.app, 'show_timesheet_page'))
        self.assertTrue(callable(self.app.show_timesheet_page))
    
    def test_007_date_entry_exists_after_navigation(self):
        """Test 7: Verify date entry exists on timesheet page"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        self.assertTrue(hasattr(self.app, 'date_entry'))
        self.assertIsInstance(self.app.date_entry, tk.Entry)
    
    def test_008_hours_slider_exists(self):
        """Test 8: Verify hours worked slider exists"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        self.assertTrue(hasattr(self.app, 'hours_slider'))
        self.assertIsInstance(self.app.hours_slider, tk.Scale)
    
    def test_009_work_category_listbox_exists(self):
        """Test 9: Verify work category listbox exists"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        self.assertTrue(hasattr(self.app, 'category_listbox'))
        self.assertIsInstance(self.app.category_listbox, tk.Listbox)
    
    def test_010_overtime_checkbox_exists(self):
        """Test 10: Verify overtime checkbox exists"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        self.assertTrue(hasattr(self.app, 'overtime_var'))
        self.assertIsInstance(self.app.overtime_var, tk.BooleanVar)
    
    def test_011_payroll_dashboard_exists(self):
        """Test 11: Verify payroll dashboard page exists"""
        self.assertTrue(hasattr(self.app, 'show_payroll_dashboard'))
        self.assertTrue(callable(self.app.show_payroll_dashboard))
    
    def test_012_payroll_text_display_exists(self):
        """Test 12: Verify payroll details display exists"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'Finance'}
        self.app.show_payroll_dashboard()
        self.assertTrue(hasattr(self.app, 'payroll_text'))
    
    def test_013_display_options_checkboxes_exist(self):
        """Test 13: Verify display option checkboxes exist on dashboard"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'Finance'}
        self.app.show_payroll_dashboard()
        self.assertTrue(hasattr(self.app, 'show_deductions_var'))
        self.assertTrue(hasattr(self.app, 'show_breakdown_var'))
    
    def test_014_payment_period_selection_exists(self):
        """Test 14: Verify payment period radio buttons exist"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'Finance'}
        self.app.show_payroll_dashboard()
        self.assertTrue(hasattr(self.app, 'period'))
        self.assertIsInstance(self.app.period, tk.StringVar)
    
    def test_015_all_navigation_buttons_exist(self):
        """Test 15: Verify all navigation buttons exist across pages"""
        # Login page
        buttons = self.tester.find_widgets_by_type('Button')
        self.assertGreater(len(buttons), 0)
        
        # Timesheet page
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        buttons = self.tester.find_widgets_by_type('Button')
        self.assertGreaterEqual(len(buttons), 2, "Timesheet should have submit and back buttons")
    
    # ======================
    # POSITION TESTS (10 tests)
    # ======================
    
    def test_016_title_label_position(self):
        """Test 16: Verify title label is positioned correctly"""
        labels = self.tester.find_widgets_by_type('Label')
        title_found = False
        for label in labels:
            try:
                text = label.cget('text')
                if 'Payroll Management' in text:
                    info = self.tester.get_widget_info(label)
                    self.assertGreater(info['y'], 0, "Title should be positioned below top edge")
                    title_found = True
                    break
            except:
                pass
        self.assertTrue(title_found, "Title label should exist")
    
    def test_017_employee_id_entry_position(self):
        """Test 17: Verify Employee ID entry is positioned appropriately"""
        info = self.tester.get_widget_info(self.app.employee_id_entry)
        self.assertGreater(info['x'], 0, "Entry should have x position")
        self.assertGreater(info['y'], 100, "Entry should be below title area")
    
    def test_018_login_button_centered(self):
        """Test 18: Verify login button is reasonably centered"""
        buttons = self.tester.find_widgets_by_type('Button')
        self.assertGreater(len(buttons), 0)
        button = buttons[0]
        info = self.tester.get_widget_info(button)
        # Should be somewhat centered (not at extreme edges)
        self.assertGreater(info['x'], 100, "Button should not be at left edge")
        self.assertLess(info['x'], 700, "Button should not be at right edge")
    
    def test_019_timesheet_form_elements_aligned(self):
        """Test 19: Verify timesheet form elements are properly aligned"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        
        date_info = self.tester.get_widget_info(self.app.date_entry)
        name_info = self.tester.get_widget_info(self.app.name_entry)
        
        # Name entry should be below date entry
        self.assertGreater(name_info['y'], date_info['y'], "Name entry should be below date entry")
    
    def test_020_hours_slider_position(self):
        """Test 20: Verify hours slider is positioned in form area"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        
        slider_info = self.tester.get_widget_info(self.app.hours_slider)
        self.assertGreater(slider_info['y'], 100, "Slider should be in form area")
    
    def test_021_category_listbox_position(self):
        """Test 21: Verify work category listbox position"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        
        listbox_info = self.tester.get_widget_info(self.app.category_listbox)
        self.assertGreater(listbox_info['y'], 200, "Listbox should be positioned in lower form area")
    
    def test_022_submit_button_position(self):
        """Test 22: Verify submit button is at bottom of timesheet form"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        
        buttons = self.tester.find_widgets_by_type('Button')
        submit_button = None
        for btn in buttons:
            try:
                if 'Submit' in btn.cget('text'):
                    submit_button = btn
                    break
            except:
                pass
        
        self.assertIsNotNone(submit_button, "Submit button should exist")
        info = self.tester.get_widget_info(submit_button)
        self.assertGreater(info['y'], 400, "Submit button should be near bottom")
    
    def test_023_dashboard_title_position(self):
        """Test 23: Verify dashboard title position"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'Finance'}
        self.app.show_payroll_dashboard()
        
        labels = self.tester.find_widgets_by_type('Label')
        for label in labels:
            try:
                if 'Dashboard' in label.cget('text'):
                    info = self.tester.get_widget_info(label)
                    self.assertLess(info['y'], 100, "Dashboard title should be near top")
                    break
            except:
                pass
    
    def test_024_payroll_display_position(self):
        """Test 24: Verify payroll text display position"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'Finance'}
        self.app.show_payroll_dashboard()
        
        if hasattr(self.app, 'payroll_text'):
            info = self.tester.get_widget_info(self.app.payroll_text)
            self.assertGreater(info['y'], 100, "Payroll display should be below title")
    
    def test_025_dashboard_buttons_position(self):
        """Test 25: Verify dashboard navigation buttons are at bottom"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'Finance'}
        self.app.show_payroll_dashboard()
        
        buttons = self.tester.find_widgets_by_type('Button')
        self.assertGreater(len(buttons), 0, "Dashboard should have buttons")
        
        for btn in buttons:
            info = self.tester.get_widget_info(btn)
            self.assertGreater(info['y'], 400, "Dashboard buttons should be near bottom")
    
    # ======================
    # SIZE TESTS (10 tests)
    # ======================
    
    def test_026_window_size_correct(self):
        """Test 26: Verify window has correct dimensions"""
        width = self.root.winfo_reqwidth()
        height = self.root.winfo_reqheight()
        # Window should be 800x600
        self.assertGreaterEqual(width, 700, "Window should be at least 700px wide")
        self.assertGreaterEqual(height, 500, "Window should be at least 500px tall")
    
    def test_027_employee_id_entry_size(self):
        """Test 27: Verify Employee ID entry has adequate size"""
        info = self.tester.get_widget_info(self.app.employee_id_entry)
        self.assertGreater(info['width'], 100, "Entry should be wide enough for input")
    
    def test_028_login_button_size(self):
        """Test 28: Verify login button has adequate size"""
        buttons = self.tester.find_widgets_by_type('Button')
        self.assertGreater(len(buttons), 0)
        info = self.tester.get_widget_info(buttons[0])
        self.assertGreater(info['width'], 50, "Button should be adequately sized")
        self.assertGreater(info['height'], 20, "Button should have sufficient height")
    
    def test_029_date_entry_size(self):
        """Test 29: Verify date entry field size"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        
        info = self.tester.get_widget_info(self.app.date_entry)
        self.assertGreater(info['width'], 100, "Date entry should be adequately sized")
    
    def test_030_hours_slider_size(self):
        """Test 30: Verify hours slider has appropriate length"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        
        info = self.tester.get_widget_info(self.app.hours_slider)
        self.assertGreater(info['width'], 200, "Slider should be long enough")
    
    def test_031_category_listbox_size(self):
        """Test 31: Verify work category listbox has adequate size"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        
        info = self.tester.get_widget_info(self.app.category_listbox)
        self.assertGreater(info['width'], 100, "Listbox should be wide enough")
        self.assertGreater(info['height'], 50, "Listbox should show multiple items")
    
    def test_032_submit_button_size(self):
        """Test 32: Verify submit button size"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        
        buttons = self.tester.find_widgets_by_type('Button')
        for btn in buttons:
            try:
                if 'Submit' in btn.cget('text'):
                    info = self.tester.get_widget_info(btn)
                    self.assertGreater(info['width'], 80, "Submit button should be adequately sized")
                    break
            except:
                pass
    
    def test_033_payroll_text_display_size(self):
        """Test 33: Verify payroll text display has adequate size"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'Finance'}
        self.app.show_payroll_dashboard()
        
        if hasattr(self.app, 'payroll_text'):
            info = self.tester.get_widget_info(self.app.payroll_text)
            self.assertGreater(info['width'], 300, "Payroll display should be wide enough")
            self.assertGreater(info['height'], 100, "Payroll display should be tall enough")
    
    def test_034_dashboard_button_sizes(self):
        """Test 34: Verify dashboard buttons have consistent sizes"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'Finance'}
        self.app.show_payroll_dashboard()
        
        buttons = self.tester.find_widgets_by_type('Button')
        self.assertGreaterEqual(len(buttons), 2, "Should have multiple buttons")
        
        for btn in buttons:
            info = self.tester.get_widget_info(btn)
            self.assertGreater(info['width'], 50, "Buttons should be adequately sized")
    
    def test_035_canvas_elements_size(self):
        """Test 35: Verify canvas/logo elements have appropriate size"""
        canvases = self.tester.find_widgets_by_type('Canvas')
        if len(canvases) > 0:
            info = self.tester.get_widget_info(canvases[0])
            self.assertGreater(info['width'], 50, "Canvas should have visible size")
            self.assertGreater(info['height'], 50, "Canvas should have visible height")
    
    # ======================
    # CONTENT TESTS (10 tests)
    # ======================
    
    def test_036_title_contains_payroll(self):
        """Test 36: Verify title contains 'Payroll'"""
        labels = self.tester.find_widgets_by_type('Label')
        title_found = False
        for label in labels:
            try:
                text = label.cget('text')
                if 'Payroll' in text and 'Management' in text:
                    title_found = True
                    break
            except:
                pass
        self.assertTrue(title_found, "Title should mention Payroll Management")
    
    def test_037_default_department_value(self):
        """Test 37: Verify default department selection"""
        default_dept = self.app.department.get()
        self.assertIn(default_dept, ['HR', 'Finance', 'IT'], "Should have valid default department")
    
    def test_038_date_entry_default_value(self):
        """Test 38: Verify date entry has default current date"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        
        date_value = self.app.date_entry.get()
        self.assertTrue(len(date_value) > 0, "Date should have default value")
        # Should be in YYYY-MM-DD format
        self.assertIn('-', date_value, "Date should be formatted")
    
    def test_039_hours_slider_range(self):
        """Test 39: Verify hours slider has correct range (0-24)"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        
        slider_from = self.app.hours_slider.cget('from')
        slider_to = self.app.hours_slider.cget('to')
        
        self.assertEqual(slider_from, 0, "Slider should start at 0")
        self.assertEqual(slider_to, 24, "Slider should go up to 24")
    
    def test_040_hours_slider_default_value(self):
        """Test 40: Verify hours slider default value"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        
        default_hours = self.app.hours_slider.get()
        self.assertGreaterEqual(default_hours, 0, "Default hours should be non-negative")
        self.assertLessEqual(default_hours, 24, "Default hours should not exceed 24")
    
    def test_041_work_categories_populated(self):
        """Test 41: Verify work category listbox has items"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        
        num_categories = self.app.category_listbox.size()
        self.assertGreater(num_categories, 0, "Should have work categories")
        
        # Check for expected categories
        categories = [self.app.category_listbox.get(i) for i in range(num_categories)]
        self.assertIn('Regular Hours', categories, "Should have Regular Hours category")
        self.assertIn('Overtime', categories, "Should have Overtime category")
    
    def test_042_overtime_checkbox_default(self):
        """Test 42: Verify overtime checkbox default state"""
        self.app.current_employee = {'id': 'EMP001', 'department': 'HR'}
        self.app.show_timesheet_page()
        
        overtime_value = self.app.overtime_var.get()
        self.assertIsInstance(overtime_value, bool, "Overtime should be boolean")
    
    def test_043_payroll_data_structure(self):
        """Test 43: Verify payroll data structure is initialized"""
        self.assertTrue(hasattr(self.app, 'timesheets'))
        self.assertIsInstance(self.app.timesheets, list, "Timesheets should be a list")
    
    def test_044_hourly_rate_defined(self):
        """Test 44: Verify hourly rate is defined"""
        self.assertTrue(hasattr(self.app, 'hourly_rate'))
        self.assertGreater(self.app.hourly_rate, 0, "Hourly rate should be positive")
    
    def test_045_overtime_multiplier_defined(self):
        """Test 45: Verify overtime multiplier is defined"""
        self.assertTrue(hasattr(self.app, 'overtime_multiplier'))
        self.assertGreaterEqual(self.app.overtime_multiplier, 1.0, "Overtime multiplier should be >= 1.0")


def run_tests_with_report():
    """Run all tests and generate a detailed report"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(PayrollManagementTestSuite)
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Generate report
    report = {
        'total_tests': result.testsRun,
        'passed': result.testsRun - len(result.failures) - len(result.errors),
        'failed': len(result.failures),
        'errors': len(result.errors),
        'success_rate': ((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100) if result.testsRun > 0 else 0,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'test_details': {
            'existence_tests': '15 tests (1-15)',
            'position_tests': '10 tests (16-25)',
            'size_tests': '10 tests (26-35)',
            'content_tests': '10 tests (36-45)',
            'total': '45 tests'
        }
    }
    
    # Save report
    report_file = os.path.join(os.path.dirname(__file__), 'test_report.json')
    with open(report_file, 'w') as f:
        json.dump(report, f, indent=2)
    
    print("\n" + "="*80)
    print("TEST SUMMARY REPORT")
    print("="*80)
    print(f"Total Tests Run: {report['total_tests']}")
    print(f"Passed: {report['passed']}")
    print(f"Failed: {report['failed']}")
    print(f"Errors: {report['errors']}")
    print(f"Success Rate: {report['success_rate']:.1f}%")
    print(f"Report saved to: {report_file}")
    print("="*80)
    
    return result


if __name__ == '__main__':
    run_tests_with_report()
