"""
Payroll Management System - Version 2
A GUI application for managing employee payroll with modified GUI elements
Changes from Version 1: Different positions, sizes, colors, and navigation flow
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime


class PayrollManagementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Payroll Management System - Version 2 (Modified)")
        self.root.geometry("900x650")  # CHANGE 1: Larger window size
        self.root.resizable(False, False)
        
        # Data storage
        self.timesheets = []
        self.current_employee = None
        self.hourly_rate = 25.00  # Base hourly rate
        self.overtime_multiplier = 1.5
        
        # Show welcome page
        self.show_welcome_page()
    
    def clear_window(self):
        """Clear all widgets from the window"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_welcome_page(self):
        """Display the welcome/login page with GUI modifications"""
        self.clear_window()
        
        # Main frame
        frame = tk.Frame(self.root, bg="#2C3E50")  # CHANGE 2: Darker background color
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title Label - CHANGE 3: Different position (centered higher)
        title_label = tk.Label(
            frame,
            text="Payroll Management System",
            font=("Helvetica", 28, "bold"),  # CHANGE 4: Different font family
            bg="#2C3E50",
            fg="#ECF0F1"
        )
        title_label.place(x=180, y=30)  # CHANGE 5: Moved up
        
        # Subtitle Label - CHANGE 6: Different position
        subtitle_label = tk.Label(
            frame,
            text="Employee Portal v2.0",
            font=("Helvetica", 14, "italic"),  # CHANGE 7: Italic style
            bg="#2C3E50",
            fg="#BDC3C7"
        )
        subtitle_label.place(x=340, y=80)
        
        # Company Logo - CHANGE 8: Larger size and different position
        canvas = tk.Canvas(frame, width=220, height=220, bg="#E74C3C", highlightthickness=2)  # CHANGE 9: Red color
        canvas.place(x=340, y=120)  # CHANGE 10: Repositioned
        canvas.create_text(110, 110, text="PAYROLL\nSYSTEM\nv2", 
                          font=("Helvetica", 20, "bold"), fill="white")
        
        # Employee ID Label and Entry - CHANGE 11: Moved down
        id_label = tk.Label(frame, text="Employee ID:", font=("Helvetica", 13, "bold"),  # CHANGE 12: Bold font
                           bg="#2C3E50", fg="#ECF0F1")
        id_label.place(x=250, y=380)
        
        self.employee_id_entry = tk.Entry(frame, font=("Helvetica", 13), width=28,  # CHANGE 13: Wider entry
                                          bg="#ECF0F1", fg="#2C3E50")
        self.employee_id_entry.place(x=400, y=380)
        
        # Department Selection - CHANGE 14: Different vertical position
        self.department = tk.StringVar(value="Finance")  # CHANGE 15: Default changed to Finance
        
        dept_label = tk.Label(frame, text="Department:", font=("Helvetica", 13, "bold"), 
                             bg="#2C3E50", fg="#ECF0F1")
        dept_label.place(x=250, y=425)
        
        hr_radio = tk.Radiobutton(frame, text="HR", variable=self.department, 
                                 value="HR", bg="#2C3E50", fg="#ECF0F1", 
                                 selectcolor="#E74C3C", font=("Helvetica", 11))  # CHANGE 16: Red select color
        hr_radio.place(x=400, y=425)
        
        finance_radio = tk.Radiobutton(frame, text="Finance", variable=self.department, 
                                      value="Finance", bg="#2C3E50", fg="#ECF0F1", 
                                      selectcolor="#E74C3C", font=("Helvetica", 11))
        finance_radio.place(x=470, y=425)
        
        it_radio = tk.Radiobutton(frame, text="IT", variable=self.department,  # CHANGE 17: Added third department option
                                 value="IT", bg="#2C3E50", fg="#ECF0F1", 
                                 selectcolor="#E74C3C", font=("Helvetica", 11))
        it_radio.place(x=560, y=425)
        
        # Remember Me Checkbox - CHANGE 18: Different position
        self.remember_var = tk.BooleanVar()
        remember_check = tk.Checkbutton(frame, text="Remember my login", 
                                       variable=self.remember_var, bg="#2C3E50", 
                                       fg="#ECF0F1", selectcolor="#E74C3C",
                                       font=("Helvetica", 11))
        remember_check.place(x=360, y=470)
        
        # Login Button - CHANGE 19: Different position, size and color
        login_btn = tk.Button(
            frame,
            text="Access Timesheet →",  # CHANGE 20: Added arrow
            font=("Helvetica", 15, "bold"),
            bg="#E74C3C",  # CHANGE 21: Red background
            fg="white",
            width=25,  # CHANGE 22: Wider button
            height=2,  # CHANGE 23: Taller button
            command=self.login_employee
        )
        login_btn.place(x=280, y=520)
    
    def login_employee(self):
        """Handle employee login"""
        emp_id = self.employee_id_entry.get()
        
        if not emp_id:
            messagebox.showerror("Error", "Please enter Employee ID!")
            return
        
        # Store current employee info
        self.current_employee = {
            'id': emp_id,
            'department': self.department.get()
        }
        
        self.show_timesheet_page()
    
    def show_timesheet_page(self):
        """Display the timesheet entry page with GUI modifications"""
        self.clear_window()
        
        # Main frame - CHANGE 24: Different background color
        frame = tk.Frame(self.root, bg="#E8F8F5")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title Label - CHANGE 25: Different position (left-aligned)
        title_label = tk.Label(
            frame,
            text="📝 Timesheet Entry Form",  # CHANGE 26: Added emoji
            font=("Helvetica", 26, "bold"),
            bg="#E8F8F5",
            fg="#117A65"
        )
        title_label.place(x=50, y=20)  # CHANGE 27: Left-aligned
        
        # Employee Info Icon - CHANGE 28: Different size and position
        canvas = tk.Canvas(frame, width=80, height=80, bg="#1ABC9C", highlightthickness=0)  # CHANGE 29: Smaller
        canvas.place(x=750, y=20)  # CHANGE 30: Moved to top-right
        canvas.create_text(40, 40, text="⏰", font=("Arial", 30), fill="white")
        
        # Employee Info Display - CHANGE 31: Different position
        if self.current_employee:
            info_label = tk.Label(
                frame,
                text=f"👤 {self.current_employee['id']} | 🏢 {self.current_employee['department']}",  # CHANGE 32: Added emojis
                font=("Helvetica", 12, "bold"),
                bg="#E8F8F5",
                fg="#117A65"
            )
            info_label.place(x=50, y=70)
        
        # Form container frame - CHANGE 33: Using a visible frame container
        form_frame = tk.Frame(frame, bg="#FFFFFF", relief=tk.RAISED, borderwidth=2)
        form_frame.place(x=80, y=120, width=740, height=400)  # CHANGE 34: Centered form area
        
        # Date Entry - CHANGE 35: Different vertical spacing
        date_label = tk.Label(form_frame, text="Date:", font=("Helvetica", 12, "bold"), 
                             bg="#FFFFFF", fg="#117A65")
        date_label.place(x=50, y=30)
        
        self.date_entry = tk.Entry(form_frame, font=("Helvetica", 12), width=35,  # CHANGE 36: Wider
                                   bg="#F0F8FF", relief=tk.SOLID, borderwidth=1)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.date_entry.place(x=250, y=30)
        
        # Employee Name - CHANGE 37: Different spacing
        name_label = tk.Label(form_frame, text="Full Name:", font=("Helvetica", 12, "bold"), 
                             bg="#FFFFFF", fg="#117A65")
        name_label.place(x=50, y=80)
        
        self.name_entry = tk.Entry(form_frame, font=("Helvetica", 12), width=35,
                                   bg="#F0F8FF", relief=tk.SOLID, borderwidth=1)
        self.name_entry.place(x=250, y=80)
        
        # Position - CHANGE 38: Different spacing
        position_label = tk.Label(form_frame, text="Position:", font=("Helvetica", 12, "bold"), 
                                 bg="#FFFFFF", fg="#117A65")
        position_label.place(x=50, y=130)
        
        self.position_entry = tk.Entry(form_frame, font=("Helvetica", 12), width=35,
                                       bg="#F0F8FF", relief=tk.SOLID, borderwidth=1)
        self.position_entry.place(x=250, y=130)
        
        # Hours Worked Slider - CHANGE 39: Different position and styling
        hours_label = tk.Label(form_frame, text="Hours Worked:", font=("Helvetica", 12, "bold"), 
                              bg="#FFFFFF", fg="#117A65")
        hours_label.place(x=50, y=180)
        
        self.hours_slider = tk.Scale(form_frame, from_=0, to=24, orient=tk.HORIZONTAL, 
                                     length=350, bg="#FFFFFF", resolution=0.5,  # CHANGE 40: Longer slider
                                     troughcolor="#1ABC9C", fg="#117A65")  # CHANGE 41: Green trough
        self.hours_slider.set(8)
        self.hours_slider.place(x=250, y=180)
        
        # Work Category Listbox - CHANGE 42: Different position
        category_label = tk.Label(form_frame, text="Work Category:", font=("Helvetica", 12, "bold"), 
                                 bg="#FFFFFF", fg="#117A65")
        category_label.place(x=50, y=250)
        
        # Frame for listbox and scrollbar
        list_frame = tk.Frame(form_frame, bg="#FFFFFF")
        list_frame.place(x=250, y=250)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.category_listbox = tk.Listbox(list_frame, height=4, width=40,  # CHANGE 43: Shorter height
                                           yscrollcommand=scrollbar.set, 
                                           selectmode=tk.MULTIPLE,
                                           bg="#F0F8FF", fg="#117A65")
        categories = ["Regular Hours", "Overtime", "Holiday Work", "Weekend Shift", 
                     "Night Shift", "Training Hours"]
        for category in categories:
            self.category_listbox.insert(tk.END, category)
        self.category_listbox.pack(side=tk.LEFT)
        scrollbar.config(command=self.category_listbox.yview)
        
        # Overtime Checkbox - CHANGE 44: Different position (inside form)
        self.overtime_var = tk.BooleanVar()
        overtime_check = tk.Checkbutton(form_frame, text="✓ Overtime hours included",  # CHANGE 45: Added checkmark
                                       variable=self.overtime_var, bg="#FFFFFF", 
                                       fg="#117A65", selectcolor="#1ABC9C",
                                       font=("Helvetica", 11, "bold"))
        overtime_check.place(x=250, y=360)
        
        # Buttons - CHANGE 46: Horizontal layout instead of side-by-side
        submit_btn = tk.Button(
            frame,
            text="✓ Submit Timesheet",  # CHANGE 47: Added checkmark
            font=("Helvetica", 13, "bold"),
            bg="#1ABC9C",
            fg="white",
            width=20,
            height=2,  # CHANGE 48: Taller button
            command=self.submit_timesheet
        )
        submit_btn.place(x=200, y=560)  # CHANGE 49: Different position
        
        back_btn = tk.Button(
            frame,
            text="← Back to Login",  # CHANGE 50: Added arrow
            font=("Helvetica", 13),
            bg="#95A5A6",
            fg="white",
            width=20,
            height=2,
            command=self.show_welcome_page
        )
        back_btn.place(x=500, y=560)  # CHANGE 51: Different position
    
    def submit_timesheet(self):
        """Handle timesheet submission"""
        date = self.date_entry.get()
        name = self.name_entry.get()
        position = self.position_entry.get()
        hours = self.hours_slider.get()
        overtime = self.overtime_var.get()
        
        # Get selected categories
        selected_indices = self.category_listbox.curselection()
        categories = [self.category_listbox.get(i) for i in selected_indices]
        
        if not name or not position:
            messagebox.showerror("Error", "Please fill all required fields!")
            return
        
        # Calculate pay
        regular_hours = min(hours, 8)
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
        """Display the payroll dashboard page with GUI modifications"""
        self.clear_window()
        
        # Main frame - CHANGE 52: Different background color
        frame = tk.Frame(self.root, bg="#FEF9E7")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title Label - CHANGE 53: Different position (right-aligned)
        title_label = tk.Label(
            frame,
            text="💰 Payroll Dashboard",  # CHANGE 54: Added emoji
            font=("Helvetica", 30, "bold"),  # CHANGE 55: Larger font
            bg="#FEF9E7",
            fg="#D68910"
        )
        title_label.place(x=380, y=20)  # CHANGE 56: Repositioned
        
        # Dashboard icon - CHANGE 57: Different size and position
        canvas = tk.Canvas(frame, width=100, height=100, bg="#F39C12", highlightthickness=3,  # CHANGE 58: Border added
                          highlightbackground="#D68910")
        canvas.place(x=50, y=20)  # CHANGE 59: Top-left position
        canvas.create_text(50, 50, text="💵", 
                          font=("Arial", 40), fill="white")  # CHANGE 60: Emoji instead of text
        
        # Summary Info - CHANGE 61: Different position and layout
        total_entries = len(self.timesheets)
        total_hours = sum(t['hours'] for t in self.timesheets)
        total_pay = sum(t['gross_pay'] for t in self.timesheets)
        
        # Summary box - CHANGE 62: Using a frame container
        summary_frame = tk.Frame(frame, bg="#FCF3CF", relief=tk.RIDGE, borderwidth=3)
        summary_frame.place(x=180, y=30, width=650, height=80)  # CHANGE 63: Boxed summary
        
        info_label = tk.Label(
            summary_frame,
            text=f"📊 Total Timesheets: {total_entries} | ⏱️ Total Hours: {total_hours:.1f} | 💵 Total Gross: ${total_pay:.2f}",
            font=("Helvetica", 13, "bold"),  # CHANGE 64: Larger font
            bg="#FCF3CF",
            fg="#7D6608"
        )
        info_label.pack(expand=True)
        
        # Payroll Details Display - CHANGE 65: Different position
        details_label = tk.Label(frame, text="📋 Detailed Payroll Records:", 
                                font=("Helvetica", 13, "bold"), bg="#FEF9E7", fg="#7D6608")
        details_label.place(x=50, y=140)  # CHANGE 66: Moved up
        
        # CHANGE 67: Different size for text widget
        self.payroll_text = scrolledtext.ScrolledText(frame, width=95, height=16,  # CHANGE 68: Larger
                                                      font=("Courier", 10),
                                                      bg="#FFFBF0", fg="#7D6608")
        self.payroll_text.place(x=50, y=175)
        
        # Display payroll information
        self.payroll_text.insert(tk.END, "="*95 + "\n")
        self.payroll_text.insert(tk.END, "PAYROLL SUMMARY REPORT\n")
        self.payroll_text.insert(tk.END, "="*95 + "\n\n")
        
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
            self.payroll_text.insert(tk.END, "\n" + "-"*95 + "\n\n")
        
        self.payroll_text.config(state=tk.DISABLED)
        
        # Display Options - CHANGE 69: Different layout (vertical instead of horizontal)
        options_frame = tk.Frame(frame, bg="#FEF9E7")
        options_frame.place(x=50, y=520)  # CHANGE 70: Different position
        
        self.show_deductions_var = tk.BooleanVar(value=True)
        deductions_check = tk.Checkbutton(options_frame, text="✓ Show Deductions",  # CHANGE 71: Added checkmark
                                         variable=self.show_deductions_var, 
                                         bg="#FEF9E7", fg="#7D6608", selectcolor="#F39C12",
                                         font=("Helvetica", 11))
        deductions_check.pack(anchor=tk.W)  # CHANGE 72: Vertical stacking
        
        self.show_breakdown_var = tk.BooleanVar(value=True)
        breakdown_check = tk.Checkbutton(options_frame, text="✓ Show Breakdown", 
                                        variable=self.show_breakdown_var, 
                                        bg="#FEF9E7", fg="#7D6608", selectcolor="#F39C12",
                                        font=("Helvetica", 11))
        breakdown_check.pack(anchor=tk.W)
        
        # Payment Period - CHANGE 73: Different position
        self.period = tk.StringVar(value="monthly")  # CHANGE 74: Default changed to monthly
        
        period_frame = tk.Frame(frame, bg="#FEF9E7")
        period_frame.place(x=280, y=520)  # CHANGE 75: Different position
        
        period_label = tk.Label(period_frame, text="Payment Period:", font=("Helvetica", 11, "bold"), 
                               bg="#FEF9E7", fg="#7D6608")
        period_label.pack(anchor=tk.W)
        
        weekly_radio = tk.Radiobutton(period_frame, text="Weekly", variable=self.period, 
                                     value="weekly", bg="#FEF9E7", fg="#7D6608",
                                     selectcolor="#F39C12", font=("Helvetica", 10))
        weekly_radio.pack(anchor=tk.W)
        
        monthly_radio = tk.Radiobutton(period_frame, text="Monthly", variable=self.period, 
                                      value="monthly", bg="#FEF9E7", fg="#7D6608",
                                      selectcolor="#F39C12", font=("Helvetica", 10))
        monthly_radio.pack(anchor=tk.W)
        
        # Buttons - CHANGE 76: Different position and size
        new_entry_btn = tk.Button(
            frame,
            text="+ New Timesheet",  # CHANGE 77: Added plus symbol
            font=("Helvetica", 13, "bold"),
            bg="#F39C12",
            fg="white",
            width=22,  # CHANGE 78: Wider
            height=2,  # CHANGE 79: Taller
            command=self.show_timesheet_page
        )
        new_entry_btn.place(x=520, y=525)  # CHANGE 80: Different position
        
        logout_btn = tk.Button(
            frame,
            text="← Logout",
            font=("Helvetica", 13),
            bg="#95A5A6",
            fg="white",
            width=22,
            height=2,
            command=self.show_welcome_page
        )
        logout_btn.place(x=520, y=585)  # CHANGE 81: Different position (below new timesheet)


def main():
    root = tk.Tk()
    app = PayrollManagementApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
