#!/usr/bin/env python3
"""
Simple Keylogger GUI - Educational Project
Use Ethically and Responsibly

A user-friendly GUI interface for the Simple Keylogger
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import threading
import time
import os
from datetime import datetime

# Import our modules
from config import *
from utils import *
from keylogger import start_keylogger

class SimpleKeyloggerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Keylogger - Educational Project")
        self.root.geometry("700x500")
        
        # Variables
        self.is_running = False
        self.log_file = None
        self.start_time = None
        
        # Create GUI
        self.create_widgets()
        
        # Update status
        self.update_status()
    
    def create_widgets(self):
        """Create GUI widgets"""
        
        # Title
        title = tk.Label(self.root, text="Simple Keylogger", font=("Arial", 16, "bold"))
        title.pack(pady=10)
        
        # Warning frame
        warning_frame = tk.LabelFrame(self.root, text="⚠️ ETHICAL CONSIDERATIONS", padx=10, pady=10)
        warning_frame.pack(fill="x", padx=10, pady=5)
        
        warning_text = """This tool is for EDUCATIONAL PURPOSES ONLY.
• NEVER use without explicit permission
• NEVER use for malicious purposes  
• RESPECT privacy and legal boundaries"""
        
        warning_label = tk.Label(warning_frame, text=warning_text, fg="red", font=("Arial", 10))
        warning_label.pack()
        
        # Control frame
        control_frame = tk.LabelFrame(self.root, text="Controls", padx=10, pady=10)
        control_frame.pack(fill="x", padx=10, pady=5)
        
        # Start/Stop button
        self.start_btn = tk.Button(control_frame, text="Start Keylogger", 
                                  command=self.toggle_keylogger, bg="green", fg="white", 
                                  font=("Arial", 12, "bold"))
        self.start_btn.pack(side="left", padx=5)
        
        # Log file entry
        tk.Label(control_frame, text="Log File:").pack(side="left", padx=(20, 5))
        self.log_file_var = tk.StringVar(value="auto")
        log_entry = tk.Entry(control_frame, textvariable=self.log_file_var, width=30)
        log_entry.pack(side="left", padx=5)
        
        browse_btn = tk.Button(control_frame, text="Browse", command=self.browse_file)
        browse_btn.pack(side="left", padx=5)
        
        # Status frame
        status_frame = tk.LabelFrame(self.root, text="Status", padx=10, pady=10)
        status_frame.pack(fill="x", padx=10, pady=5)
        
        # Status labels
        self.status_label = tk.Label(status_frame, text="Status: Stopped", font=("Arial", 10))
        self.status_label.pack(anchor="w")
        
        self.log_file_label = tk.Label(status_frame, text="Log File: None", font=("Arial", 10))
        self.log_file_label.pack(anchor="w")
        
        self.runtime_label = tk.Label(status_frame, text="Runtime: 00:00:00", font=("Arial", 10))
        self.runtime_label.pack(anchor="w")
        
        self.log_size_label = tk.Label(status_frame, text="Log Size: 0 KB", font=("Arial", 10))
        self.log_size_label.pack(anchor="w")
        
        # Log preview frame
        preview_frame = tk.LabelFrame(self.root, text="Log Preview", padx=10, pady=10)
        preview_frame.pack(fill="both", expand=True, padx=10, pady=5)
        
        # Log preview text
        self.log_text = scrolledtext.ScrolledText(preview_frame, height=10)
        self.log_text.pack(fill="both", expand=True)
        
        # Action buttons frame
        action_frame = tk.Frame(self.root)
        action_frame.pack(fill="x", padx=10, pady=5)
        
        # Action buttons
        refresh_btn = tk.Button(action_frame, text="Refresh Log", command=self.refresh_log)
        refresh_btn.pack(side="left", padx=5)
        
        open_btn = tk.Button(action_frame, text="Open Log File", command=self.open_log)
        open_btn.pack(side="left", padx=5)
        
        clear_btn = tk.Button(action_frame, text="Clear Log", command=self.clear_log)
        clear_btn.pack(side="left", padx=5)
        
        help_btn = tk.Button(action_frame, text="Help", command=self.show_help)
        help_btn.pack(side="right", padx=5)
    
    def toggle_keylogger(self):
        """Start or stop the keylogger"""
        if not self.is_running:
            self.start_keylogger()
        else:
            self.stop_keylogger()
    
    def start_keylogger(self):
        """Start the keylogger"""
        # Check permission
        if not check_permission():
            if not self.request_permission():
                return
        
        # Get log file
        log_filename = None
        if self.log_file_var.get() != "auto":
            log_filename = self.log_file_var.get()
        
        # Start in thread
        self.keylogger_thread = threading.Thread(
            target=self.run_keylogger,
            args=(log_filename,),
            daemon=True
        )
        self.keylogger_thread.start()
        
        # Update UI
        self.is_running = True
        self.start_time = time.time()
        self.start_btn.config(text="Stop Keylogger", bg="red")
        self.status_label.config(text="Status: Running", fg="green")
        
        messagebox.showinfo("Started", "Keylogger is now running!")
    
    def stop_keylogger(self):
        """Stop the keylogger"""
        self.is_running = False
        self.start_btn.config(text="Start Keylogger", bg="green")
        self.status_label.config(text="Status: Stopped", fg="black")
        
        messagebox.showinfo("Stopped", "Keylogger has been stopped.")
    
    def run_keylogger(self, log_filename):
        """Run keylogger in thread"""
        try:
            start_keylogger(log_filename)
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", str(e)))
            self.root.after(0, self.stop_keylogger)
    
    def request_permission(self):
        """Request permission"""
        result = messagebox.askyesno(
            "Permission Required",
            "This keylogger is for EDUCATIONAL PURPOSES ONLY.\n\n"
            "Do you grant permission to run this keylogger?"
        )
        
        if result:
            try:
                with open(get_permission_file_path(), 'w') as f:
                    f.write("PERMISSION_GRANTED")
                return True
            except Exception as e:
                messagebox.showerror("Error", f"Failed to create permission file: {e}")
                return False
        return False
    
    def browse_file(self):
        """Browse for log file"""
        filename = filedialog.asksaveasfilename(
            title="Select Log File",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filename:
            self.log_file_var.set(filename)
    
    def refresh_log(self):
        """Refresh log preview"""
        log_file = get_log_file_path()
        if os.path.exists(log_file):
            try:
                with open(log_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                self.log_text.delete(1.0, tk.END)
                self.log_text.insert(1.0, content)
                self.log_text.see(tk.END)
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to read log: {e}")
        else:
            self.log_text.delete(1.0, tk.END)
            self.log_text.insert(1.0, "No log file available")
    
    def open_log(self):
        """Open log file"""
        log_file = get_log_file_path()
        if os.path.exists(log_file):
            try:
                os.startfile(log_file)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open log: {e}")
        else:
            messagebox.showwarning("Warning", "No log file available")
    
    def clear_log(self):
        """Clear log file"""
        log_file = get_log_file_path()
        if os.path.exists(log_file):
            result = messagebox.askyesno("Clear Log", "Clear the log file?")
            if result:
                try:
                    with open(log_file, 'w') as f:
                        f.write("")
                    self.refresh_log()
                    messagebox.showinfo("Success", "Log cleared")
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to clear log: {e}")
        else:
            messagebox.showwarning("Warning", "No log file to clear")
    
    def show_help(self):
        """Show help"""
        help_text = """Simple Keylogger GUI - Help

CONTROLS:
• Start/Stop: Toggle keylogger
• Browse: Select log file location
• Refresh Log: Update preview
• Open Log File: Open in editor
• Clear Log: Clear log file

EMERGENCY STOP:
• Press Ctrl+Alt+K
• Or click Stop button

ETHICAL USE:
• Educational purposes only
• Get explicit permission
• Respect privacy
• Use responsibly"""
        
        help_window = tk.Toplevel(self.root)
        help_window.title("Help")
        help_window.geometry("400x300")
        
        text_widget = scrolledtext.ScrolledText(help_window)
        text_widget.pack(fill="both", expand=True, padx=10, pady=10)
        text_widget.insert(1.0, help_text)
        text_widget.config(state=tk.DISABLED)
    
    def update_status(self):
        """Update status"""
        if self.is_running and self.start_time:
            elapsed = time.time() - self.start_time
            hours = int(elapsed // 3600)
            minutes = int((elapsed % 3600) // 60)
            seconds = int(elapsed % 60)
            runtime = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            self.runtime_label.config(text=f"Runtime: {runtime}")
        
        log_file = get_log_file_path()
        if os.path.exists(log_file):
            try:
                size_kb = os.path.getsize(log_file) / 1024
                self.log_size_label.config(text=f"Log Size: {size_kb:.1f} KB")
                self.log_file_label.config(text=f"Log File: {log_file}")
            except:
                pass
        
        # Update every second
        self.root.after(1000, self.update_status)

def main():
    """Start GUI"""
    root = tk.Tk()
    app = SimpleKeyloggerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main() 