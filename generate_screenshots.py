#!/usr/bin/env python3
"""
Screenshot Generator for Documentation
Captures screenshots of each page for both versions
"""

import tkinter as tk
from PIL import Image, ImageGrab
import time
import os
import sys


def take_screenshot(window, filename):
    """Take screenshot of tkinter window"""
    # Update window to ensure it's fully rendered
    window.update()
    window.update_idletasks()
    
    # Get window position and size
    x = window.winfo_rootx()
    y = window.winfo_rooty()
    width = window.winfo_width()
    height = window.winfo_height()
    
    # Wait a moment for window to stabilize
    time.sleep(0.5)
    
    # Take screenshot
    screenshot = ImageGrab.grab(bbox=(x, y, x + width, y + height))
    
    # Save
    os.makedirs("documentation/screenshots", exist_ok=True)
    filepath = f"documentation/screenshots/{filename}"
    screenshot.save(filepath)
    print(f"✓ Screenshot saved: {filepath}")
    
    return filepath


def capture_version_screenshots(version, app_module):
    """Capture all page screenshots for a version"""
    print(f"\n{'='*60}")
    print(f"Capturing screenshots for Version {version}")
    print(f"{'='*60}\n")
    
    root = tk.Tk()
    app = app_module.StudentManagementApp(root)
    
    # Capture welcome page
    print(f"Capturing Welcome page...")
    time.sleep(1)
    take_screenshot(root, f"welcome_v{version}.png")
    
    # Navigate to next page (depends on version)
    if version == 1:
        print(f"Navigating to Registration page...")
        app.show_registration_page()
    else:
        print(f"Navigating to Dashboard page...")
        app.show_dashboard_page()
    
    time.sleep(1)
    page_name = "registration" if version == 1 else "dashboard"
    take_screenshot(root, f"{page_name}_after_welcome_v{version}.png")
    
    # Go to registration page
    print(f"Capturing Registration page...")
    app.show_registration_page()
    time.sleep(1)
    take_screenshot(root, f"registration_v{version}.png")
    
    # Fill in sample data
    print(f"Filling sample data...")
    app.name_entry.insert(0, "John Doe")
    app.email_entry.insert(0, "john.doe@example.com")
    app.id_entry.insert(0, "STU001")
    app.age_slider.set(25)
    app.course_listbox.selection_set(0, 2)
    time.sleep(1)
    take_screenshot(root, f"registration_filled_v{version}.png")
    
    # Submit and go to dashboard
    print(f"Submitting and capturing Dashboard...")
    app.submit_registration()
    time.sleep(1)
    take_screenshot(root, f"dashboard_v{version}.png")
    
    root.destroy()
    print(f"\n✓ All screenshots captured for Version {version}")


def main():
    """Main function"""
    print("\n" + "="*60)
    print("Screenshot Generator for GUI Testing Assignment")
    print("="*60)
    
    # Import version 1
    sys.path.insert(0, "version1")
    import student_management_app as app_v1
    capture_version_screenshots(1, app_v1)
    sys.path.remove("version1")
    
    # Import version 2
    sys.path.insert(0, "version2")
    import student_management_app as app_v2
    capture_version_screenshots(2, app_v2)
    sys.path.remove("version2")
    
    print("\n" + "="*60)
    print("Screenshot generation complete!")
    print("Check documentation/screenshots/ directory")
    print("="*60 + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\nError: {e}")
        print("\nNote: This script requires PIL/Pillow and may need to run")
        print("on a system with a display. For headless systems, use")
        print("the manual screenshot method described in README.md")
