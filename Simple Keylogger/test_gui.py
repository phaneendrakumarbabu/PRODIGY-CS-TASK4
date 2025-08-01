#!/usr/bin/env python3
"""
Simple Test GUI - Educational Project
Use Ethically and Responsibly

A very simple test GUI to verify everything works
"""

import tkinter as tk
from tkinter import messagebox

def main():
    """Test GUI"""
    root = tk.Tk()
    root.title("Test GUI - Simple Keylogger")
    root.geometry("400x300")
    root.configure(bg='#2c3e50')
    
    # Title
    title = tk.Label(root, text="Simple Keylogger Test", 
                    font=("Arial", 16, "bold"), 
                    fg='#ecf0f1', bg='#2c3e50')
    title.pack(pady=20)
    
    # Test button
    def test_click():
        messagebox.showinfo("Test", "GUI is working!")
    
    test_btn = tk.Button(root, text="Test Button", 
                         command=test_click,
                         bg='#27ae60', fg='white', 
                         font=("Arial", 12, "bold"),
                         relief='flat', padx=20, pady=10)
    test_btn.pack(pady=20)
    
    # Status
    status = tk.Label(root, text="If you can see this, GUI is working!", 
                     fg='#ecf0f1', bg='#2c3e50', font=("Arial", 10))
    status.pack(pady=20)
    
    # Close button
    close_btn = tk.Button(root, text="Close", 
                          command=root.destroy,
                          bg='#e74c3c', fg='white', 
                          font=("Arial", 10), relief='flat')
    close_btn.pack(pady=20)
    
    # Center window
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    # Make sure window is on top
    root.lift()
    root.attributes('-topmost', True)
    root.attributes('-topmost', False)
    
    print("GUI window should be visible now!")
    root.mainloop()

if __name__ == "__main__":
    main() 