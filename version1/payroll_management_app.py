"""
Payroll Management System - Version 1
CSE 565 GUI Testing Assignment
Student: Suraj Channappanavar

This is a simple payroll app with three pages for the GUI testing assignment.
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime

# Main application class
class PayrollManagementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Payroll Management System - Version 1")
        self.root.geometry("800x600")
        self.root.resizable(False, False)  # keep window size fixed
        
        # Store timesheet data (using list for now, could use database later)
        self.timesheets = []
        self.current_employee = None
        
        # Payroll rates - could make these configurable
        self.hourly_rate = 25.00  # standard rate
        self.overtime_multiplier = 1.5  # time and a half
        
        # Start with welcome page
        self.show_welcome_page()
    
    def clear_window(self):
        """Helper function to clear all widgets - makes it easier to switch pages"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_welcome_page(self):
        """
        Page 1: Employee Login
        Shows the welcome screen where employees enter their ID
        """
        self.clear_window()
        
        # Create main container
        frame = tk.Frame(self.root, bg="#1E3A5F")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Page title
        title_label = tk.Label(
            frame,
            text="Payroll Management System",
            font=("Arial", 26, "bold"),
            bg="#1E3A5F",
            fg="#FFFFFF"
        )
        title_label.place(x=200, y=50)
        
        # Subtitle
        subtitle_label = tk.Label(
            frame,
            text="Employee Portal",
            font=("Arial", 16),
            bg="#1E3A5F",
            fg="#E0E0E0"
        )
        subtitle_label.place(x=300, y=100)
        
        # Company logo placeholder (just using a canvas for now)
        canvas = tk.Canvas(frame, width=180, height=180, bg="#3498DB", highlightthickness=0)
        canvas.place(x=310, y=150)
        canvas.create_text(90, 90, text="PAYROLL\nSYSTEM", 
                          font=("Arial", 18, "bold"), fill="white")
        
        # Employee ID Label and Entry
        id_label = tk.Label(frame, text="Employee ID:", font=("Arial", 12), 
                           bg="#1E3A5F", fg="#FFFFFF")
        id_label.place(x=250, y=360)
        
        self.employee_id_entry = tk.Entry(frame, font=("Arial", 12), width=25)
        self.employee_id_entry.place(x=370, y=360)
        
        # Department Selection (Radio buttons)
        self.department = tk.StringVar(value="HR")
        
        dept_label = tk.Label(frame, text="Department:", font=("Arial", 12), 
                             bg="#1E3A5F", fg="#FFFFFF")
        dept_label.place(x=250, y=400)
        
        hr_radio = tk.Radiobutton(frame, text="HR", variable=self.department, 
                                 value="HR", bg="#1E3A5F", fg="#FFFFFF", 
                                 selectcolor="#3498DB", font=("Arial", 10))
        hr_radio.place(x=370, y=400)
        
        finance_radio = tk.Radiobutton(frame, text="Finance", variable=self.department, 
                                      value="Finance", bg="#1E3A5F", fg="#FFFFFF", 
                                      selectcolor="#3498DB", font=("Arial", 10))
        finance_radio.place(x=440, y=400)
        
        # Remember Me Checkbox
        self.remember_var = tk.BooleanVar()
        remember_check = tk.Checkbutton(frame, text="Remember me", 
                                       variable=self.remember_var, bg="#1E3A5F", 
                                       fg="#FFFFFF", selectcolor="#3498DB",
                                       font=("Arial", 10))
        remember_check.place(x=320, y=440)
        
        # Login Button
        login_btn = tk.Button(
            frame,
            text="Access Timesheet",
            font=("Arial", 14, "bold"),
            bg="#3498DB",
            fg="white",
            width=20,
            command=self.login_employee
        )
        login_btn.place(x=280, y=490)
    
    def login_employee(self):
        """Process employee login"""
        emp_id = self.employee_id_entry.get()
        
        # Basic validation
        if not emp_id:
            messagebox.showerror("Error", "Please enter Employee ID!")
            return
        
        # Save current employee info
        self.current_employee = {
            'id': emp_id,
            'department': self.department.get()
        }
        
        # Go to timesheet page
        self.show_timesheet_page()
    
    def show_timesheet_page(self):
        """
        Page 2: Timesheet Entry
        This is where employees enter their work hours
        """
        self.clear_window()
        
        # Main container
        frame = tk.Frame(self.root, bg="#F5F5F5")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title Label
        title_label = tk.Label(
            frame,
            text="Timesheet Entry",
            font=("Arial", 24, "bold"),
            bg="#F5F5F5",
            fg="#2C3E50"
        )
        title_label.place(x=280, y=20)
        
        # Employee Info Icon
        canvas = tk.Canvas(frame, width=100, height=100, bg="#16A085", highlightthickness=0)
        canvas.place(x=50, y=80)
        canvas.create_text(50, 50, text="TIME", font=("Arial", 16, "bold"), fill="white")
        
        # Employee Info Display
        if self.current_employee:
            info_label = tk.Label(
                frame,
                text=f"Employee: {self.current_employee['id']} | Dept: {self.current_employee['department']}",
                font=("Arial", 11),
                bg="#F5F5F5",
                fg="#2C3E50"
            )
            info_label.place(x=250, y=70)
        
        # Date Entry
        date_label = tk.Label(frame, text="Date:", font=("Arial", 11), 
                             bg="#F5F5F5", fg="#2C3E50")
        date_label.place(x=200, y=120)
        
        self.date_entry = tk.Entry(frame, font=("Arial", 11), width=30)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.date_entry.place(x=350, y=120)
        
        # Employee Name
        name_label = tk.Label(frame, text="Full Name:", font=("Arial", 11), 
                             bg="#F5F5F5", fg="#2C3E50")
        name_label.place(x=200, y=160)
        
        self.name_entry = tk.Entry(frame, font=("Arial", 11), width=30)
        self.name_entry.place(x=350, y=160)
        
        # Position
        position_label = tk.Label(frame, text="Position:", font=("Arial", 11), 
                                 bg="#F5F5F5", fg="#2C3E50")
        position_label.place(x=200, y=200)
        
        self.position_entry = tk.Entry(frame, font=("Arial", 11), width=30)
        self.position_entry.place(x=350, y=200)
        
        # Hours Worked Slider
        hours_label = tk.Label(frame, text="Hours Worked:", font=("Arial", 11), 
                              bg="#F5F5F5", fg="#2C3E50")
        hours_label.place(x=200, y=240)
        
        self.hours_slider = tk.Scale(frame, from_=0, to=24, orient=tk.HORIZONTAL, 
                                     length=300, bg="#F5F5F5", resolution=0.5)
        self.hours_slider.set(8)
        self.hours_slider.place(x=350, y=240)
        
        # Work Category Listbox with Scrollbar
        category_label = tk.Label(frame, text="Work Category:", font=("Arial", 11), 
                                 bg="#F5F5F5", fg="#2C3E50")
        category_label.place(x=200, y=300)
        
        # Frame for listbox and scrollbar
        list_frame = tk.Frame(frame, bg="#F5F5F5")
        list_frame.place(x=350, y=300)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.category_listbox = tk.Listbox(list_frame, height=5, width=35, 
                                           yscrollcommand=scrollbar.set, 
                                           selectmode=tk.MULTIPLE)
        categories = ["Regular Hours", "Overtime", "Holiday Work", "Weekend Shift", 
                     "Night Shift", "Training Hours"]
        for category in categories:
            self.category_listbox.insert(tk.END, category)
        self.category_listbox.pack(side=tk.LEFT)
        scrollbar.config(command=self.category_listbox.yview)
        
        # Overtime Checkbox
        self.overtime_var = tk.BooleanVar()
        overtime_check = tk.Checkbutton(frame, text="Overtime hours included", 
                                       variable=self.overtime_var, bg="#F5F5F5", 
                                       font=("Arial", 10))
        overtime_check.place(x=200, y=430)
        
        # Buttons
        submit_btn = tk.Button(
            frame,
            text="Submit Timesheet",
            font=("Arial", 12, "bold"),
            bg="#16A085",
            fg="white",
            width=18,
            command=self.submit_timesheet
        )
        submit_btn.place(x=250, y=480)
        
        back_btn = tk.Button(
            frame,
            text="Back to Login",
            font=("Arial", 12),
            bg="#95A5A6",
            fg="white",
            width=18,
            command=self.show_welcome_page
        )
        back_btn.place(x=450, y=480)
    
    def submit_timesheet(self):
        """Process timesheet submission and calculate pay"""
        # Get all the form data
        date = self.date_entry.get()
        name = self.name_entry.get()
        position = self.position_entry.get()
        hours = self.hours_slider.get()
        overtime = self.overtime_var.get()
        
        # Get selected work categories
        selected_indices = self.category_listbox.curselection()
        categories = [self.category_listbox.get(i) for i in selected_indices]
        
        # Make sure required fields are filled
        if not name or not position:
            messagebox.showerror("Error", "Please fill all required fields!")
            return
        
        # Calculate payroll amounts
        # Regular time is first 8 hours
        regular_hours = min(hours, 8)
        # Anything over 8 is overtime (if checkbox is checked)
        overtime_hours = max(0, hours - 8) if overtime else 0
        
        regular_pay = regular_hours * self.hourly_rate
        overtime_pay = overtime_hours * self.hourly_rate * self.overtime_multiplier
        gross_pay = regular_pay + overtime_pay
        
        # Store timesheet data
        timesheet = {
            'date': date,
            'employee_id': self.current_employee['id'],
            'name': name,
            'position': position,
            'department': self.current_employee['department'],
            'hours': hours,
            'regular_hours': regular_hours,
            'overtime_hours': overtime_hours,
            'categories': categories,
            'regular_pay': regular_pay,
            'overtime_pay': overtime_pay,
            'gross_pay': gross_pay
        }
        self.timesheets.append(timesheet)
        
        messagebox.showinfo("Success", "Timesheet submitted successfully!")
        self.show_payroll_dashboard()
    
    def show_payroll_dashboard(self):
        """Display the payroll dashboard page"""
        self.clear_window()
        
        # Main frame
        frame = tk.Frame(self.root, bg="#ECF0F1")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title Label
        title_label = tk.Label(
            frame,
            text="Payroll Dashboard",
            font=("Arial", 26, "bold"),
            bg="#ECF0F1",
            fg="#27AE60"
        )
        title_label.place(x=250, y=20)
        
        # Dashboard icon
        canvas = tk.Canvas(frame, width=130, height=130, bg="#27AE60", highlightthickness=0)
        canvas.place(x=335, y=80)
        canvas.create_text(65, 65, text="PAY\nDATA", 
                          font=("Arial", 16, "bold"), fill="white")
        
        # Summary Info
        total_entries = len(self.timesheets)
        total_hours = sum(t['hours'] for t in self.timesheets)
        total_pay = sum(t['gross_pay'] for t in self.timesheets)
        
        info_label = tk.Label(
            frame,
            text=f"Total Timesheets: {total_entries} | Total Hours: {total_hours:.1f} | Total Gross: ${total_pay:.2f}",
            font=("Arial", 12),
            bg="#ECF0F1",
            fg="#2C3E50"
        )
        info_label.place(x=160, y=230)
        
        # Payroll Details Display (ScrolledText)
        details_label = tk.Label(frame, text="Payroll Details:", 
                                font=("Arial", 12, "bold"), bg="#ECF0F1", fg="#2C3E50")
        details_label.place(x=100, y=270)
        
        self.payroll_text = scrolledtext.ScrolledText(frame, width=70, height=10, 
                                                      font=("Courier", 9))
        self.payroll_text.place(x=100, y=300)
        
        # Display payroll information
        self.payroll_text.insert(tk.END, "="*80 + "\n")
        self.payroll_text.insert(tk.END, "PAYROLL SUMMARY\n")
        self.payroll_text.insert(tk.END, "="*80 + "\n\n")
        
        for idx, ts in enumerate(self.timesheets, 1):
            self.payroll_text.insert(tk.END, f"Entry #{idx} - {ts['date']}\n")
            self.payroll_text.insert(tk.END, f"Employee: {ts['name']} (ID: {ts['employee_id']})\n")
            self.payroll_text.insert(tk.END, f"Position: {ts['position']} | Department: {ts['department']}\n")
            self.payroll_text.insert(tk.END, f"Regular Hours: {ts['regular_hours']:.1f} @ ${self.hourly_rate}/hr = ${ts['regular_pay']:.2f}\n")
            
            if ts['overtime_hours'] > 0:
                self.payroll_text.insert(tk.END, f"Overtime Hours: {ts['overtime_hours']:.1f} @ ${self.hourly_rate * self.overtime_multiplier:.2f}/hr = ${ts['overtime_pay']:.2f}\n")
            
            # Calculate deductions
            tax = ts['gross_pay'] * 0.15
            insurance = 50.00
            net_pay = ts['gross_pay'] - tax - insurance
            
            self.payroll_text.insert(tk.END, f"Gross Pay: ${ts['gross_pay']:.2f}\n")
            self.payroll_text.insert(tk.END, f"  - Tax (15%): ${tax:.2f}\n")
            self.payroll_text.insert(tk.END, f"  - Insurance: ${insurance:.2f}\n")
            self.payroll_text.insert(tk.END, f"Net Pay: ${net_pay:.2f}\n")
            self.payroll_text.insert(tk.END, "\n" + "-"*80 + "\n\n")
        
        self.payroll_text.config(state=tk.DISABLED)
        
        # Display Options Checkboxes
        self.show_deductions_var = tk.BooleanVar(value=True)
        deductions_check = tk.Checkbutton(frame, text="Show Deductions", 
                                         variable=self.show_deductions_var, 
                                         bg="#ECF0F1", font=("Arial", 10))
        deductions_check.place(x=100, y=510)
        
        self.show_breakdown_var = tk.BooleanVar(value=True)
        breakdown_check = tk.Checkbutton(frame, text="Show Breakdown", 
                                        variable=self.show_breakdown_var, 
                                        bg="#ECF0F1", font=("Arial", 10))
        breakdown_check.place(x=250, y=510)
        
        # Payment Period Radio Buttons
        self.period = tk.StringVar(value="weekly")
        
        period_label = tk.Label(frame, text="Period:", font=("Arial", 10), 
                               bg="#ECF0F1", fg="#2C3E50")
        period_label.place(x=420, y=510)
        
        weekly_radio = tk.Radiobutton(frame, text="Weekly", variable=self.period, 
                                     value="weekly", bg="#ECF0F1", font=("Arial", 9))
        weekly_radio.place(x=480, y=510)
        
        monthly_radio = tk.Radiobutton(frame, text="Monthly", variable=self.period, 
                                      value="monthly", bg="#ECF0F1", font=("Arial", 9))
        monthly_radio.place(x=560, y=510)
        
        # Buttons
        new_entry_btn = tk.Button(
            frame,
            text="New Timesheet",
            font=("Arial", 11, "bold"),
            bg="#27AE60",
            fg="white",
            width=18,
            command=self.show_timesheet_page
        )
        new_entry_btn.place(x=150, y=550)
        
        logout_btn = tk.Button(
            frame,
            text="Logout",
            font=("Arial", 11),
            bg="#95A5A6",
            fg="white",
            width=18,
            command=self.show_welcome_page
        )
        logout_btn.place(x=420, y=550)


def main():
    root = tk.Tk()
    app = PayrollManagementApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
