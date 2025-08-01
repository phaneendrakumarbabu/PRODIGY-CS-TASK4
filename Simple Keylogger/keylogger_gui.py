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
import sys

# Import our modules
from config import *
from utils import *
from keylogger import start_keylogger, stop_keylogger

class KeyloggerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Keylogger - Educational Project")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Set icon and styling
        self.setup_styling()
        
        # Variables
        self.is_running = False
        self.log_file = None
        self.start_time = None
        self.keylogger_thread = None
        
        # Create GUI elements
        self.create_widgets()
        
        # Update status periodically
        self.update_status()
    
    def setup_styling(self):
        """Setup GUI styling"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        self.root.configure(bg='#f0f0f0')
        
        # Configure styles
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'))
        style.configure('Status.TLabel', font=('Arial', 10))
        style.configure('Warning.TLabel', font=('Arial', 10, 'bold'), foreground='red')
        style.configure('Success.TLabel', font=('Arial', 10, 'bold'), foreground='green')
    
    def create_widgets(self):
        """Create all GUI widgets"""
        
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Simple Keylogger", style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Ethical warning
        warning_frame = ttk.LabelFrame(main_frame, text="⚠️ ETHICAL CONSIDERATIONS", padding="10")
        warning_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        
        warning_text = """This tool is for EDUCATIONAL PURPOSES ONLY.
• NEVER use without explicit permission
• NEVER use for malicious purposes  
• RESPECT privacy and legal boundaries
• Only use on systems you own"""
        
        warning_label = ttk.Label(warning_frame, text=warning_text, style='Warning.TLabel')
        warning_label.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        # Control buttons frame
        control_frame = ttk.LabelFrame(main_frame, text="Controls", padding="10")
        control_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Start/Stop button
        self.start_stop_btn = ttk.Button(control_frame, text="Start Keylogger", 
                                        command=self.toggle_keylogger, style='Accent.TButton')
        self.start_stop_btn.grid(row=0, column=0, padx=(0, 10))
        
        # Log file selection
        ttk.Label(control_frame, text="Log File:").grid(row=0, column=1, padx=(20, 5))
        self.log_file_var = tk.StringVar(value="auto")
        log_file_entry = ttk.Entry(control_frame, textvariable=self.log_file_var, width=30)
        log_file_entry.grid(row=0, column=2, padx=(0, 5))
        
        browse_btn = ttk.Button(control_frame, text="Browse", command=self.browse_log_file)
        browse_btn.grid(row=0, column=3)
        
        # Settings frame
        settings_frame = ttk.LabelFrame(main_frame, text="Settings", padding="10")
        settings_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Include timestamp
        self.include_timestamp_var = tk.BooleanVar(value=True)
        timestamp_check = ttk.Checkbutton(settings_frame, text="Include Timestamp", 
                                        variable=self.include_timestamp_var)
        timestamp_check.grid(row=0, column=0, sticky=tk.W)
        
        # Include application info
        self.include_app_var = tk.BooleanVar(value=True)
        app_check = ttk.Checkbutton(settings_frame, text="Include Application Info", 
                                   variable=self.include_app_var)
        app_check.grid(row=0, column=1, sticky=tk.W, padx=(20, 0))
        
        # Add to startup
        self.add_to_startup_var = tk.BooleanVar(value=False)
        startup_check = ttk.Checkbutton(settings_frame, text="Add to Windows Startup", 
                                       variable=self.add_to_startup_var)
        startup_check.grid(row=1, column=0, sticky=tk.W, pady=(10, 0))
        
        # Status frame
        status_frame = ttk.LabelFrame(main_frame, text="Status", padding="10")
        status_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Status indicators
        self.status_label = ttk.Label(status_frame, text="Status: Stopped", style='Status.TLabel')
        self.status_label.grid(row=0, column=0, sticky=tk.W)
        
        self.log_file_label = ttk.Label(status_frame, text="Log File: None", style='Status.TLabel')
        self.log_file_label.grid(row=1, column=0, sticky=tk.W)
        
        self.runtime_label = ttk.Label(status_frame, text="Runtime: 00:00:00", style='Status.TLabel')
        self.runtime_label.grid(row=2, column=0, sticky=tk.W)
        
        self.log_size_label = ttk.Label(status_frame, text="Log Size: 0 KB", style='Status.TLabel')
        self.log_size_label.grid(row=3, column=0, sticky=tk.W)
        
        # Log preview frame
        preview_frame = ttk.LabelFrame(main_frame, text="Log Preview", padding="10")
        preview_frame.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 20))
        
        # Configure grid weights for preview
        main_frame.rowconfigure(5, weight=1)
        preview_frame.columnconfigure(0, weight=1)
        preview_frame.rowconfigure(0, weight=1)
        
        # Log preview text area
        self.log_preview = scrolledtext.ScrolledText(preview_frame, height=10, width=80)
        self.log_preview.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Action buttons frame
        action_frame = ttk.Frame(main_frame)
        action_frame.grid(row=6, column=0, columnspan=3, pady=(10, 0))
        
        # Action buttons
        refresh_btn = ttk.Button(action_frame, text="Refresh Log", command=self.refresh_log_preview)
        refresh_btn.grid(row=0, column=0, padx=(0, 10))
        
        open_log_btn = ttk.Button(action_frame, text="Open Log File", command=self.open_log_file)
        open_log_btn.grid(row=0, column=1, padx=(0, 10))
        
        clear_log_btn = ttk.Button(action_frame, text="Clear Log", command=self.clear_log)
        clear_log_btn.grid(row=0, column=2, padx=(0, 10))
        
        revoke_btn = ttk.Button(action_frame, text="Revoke Permission", command=self.revoke_permission)
        revoke_btn.grid(row=0, column=3, padx=(0, 10))
        
        # Help button
        help_btn = ttk.Button(action_frame, text="Help", command=self.show_help)
        help_btn.grid(row=0, column=4)
    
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
            if not self.request_permission_gui():
                return
        
        # Get log file name
        log_filename = None
        if self.log_file_var.get() != "auto":
            log_filename = self.log_file_var.get()
        
        # Start keylogger in separate thread
        self.keylogger_thread = threading.Thread(
            target=self.run_keylogger_thread,
            args=(log_filename, self.add_to_startup_var.get()),
            daemon=True
        )
        self.keylogger_thread.start()
        
        # Update UI
        self.is_running = True
        self.start_time = time.time()
        self.start_stop_btn.config(text="Stop Keylogger")
        self.status_label.config(text="Status: Running", style='Success.TLabel')
        
        messagebox.showinfo("Keylogger Started", 
                          f"Keylogger is now running!\nLog file: {self.log_file}")
    
    def stop_keylogger(self):
        """Stop the keylogger"""
        self.is_running = False
        self.start_stop_btn.config(text="Start Keylogger")
        self.status_label.config(text="Status: Stopped", style='Status.TLabel')
        
        messagebox.showinfo("Keylogger Stopped", "Keylogger has been stopped.")
    
    def run_keylogger_thread(self, log_filename, add_to_startup):
        """Run the keylogger in a separate thread"""
        try:
            # Set global variables for the keylogger
            global running, log_file, start_time
            
            # Start the keylogger
            success = start_keylogger(log_filename, add_to_startup)
            
            if not success:
                self.root.after(0, lambda: messagebox.showerror("Error", "Failed to start keylogger"))
                self.root.after(0, self.stop_keylogger)
                
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", f"Keylogger error: {e}"))
            self.root.after(0, self.stop_keylogger)
    
    def request_permission_gui(self):
        """Request permission using GUI dialog"""
        result = messagebox.askyesno(
            "Permission Required",
            "This keylogger is for EDUCATIONAL PURPOSES ONLY.\n\n"
            "It will capture and log all keystrokes.\n\n"
            "IMPORTANT:\n"
            "• Only use on systems you own\n"
            "• Never use for malicious purposes\n"
            "• Respect privacy and legal boundaries\n\n"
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
        else:
            return False
    
    def browse_log_file(self):
        """Browse for log file location"""
        filename = filedialog.asksaveasfilename(
            title="Select Log File",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filename:
            self.log_file_var.set(filename)
    
    def refresh_log_preview(self):
        """Refresh the log preview"""
        if self.log_file and os.path.exists(self.log_file):
            try:
                with open(self.log_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                self.log_preview.delete(1.0, tk.END)
                self.log_preview.insert(1.0, content)
                
                # Scroll to bottom
                self.log_preview.see(tk.END)
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to read log file: {e}")
        else:
            self.log_preview.delete(1.0, tk.END)
            self.log_preview.insert(1.0, "No log file available")
    
    def open_log_file(self):
        """Open the log file in default text editor"""
        if self.log_file and os.path.exists(self.log_file):
            try:
                os.startfile(self.log_file)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open log file: {e}")
        else:
            messagebox.showwarning("Warning", "No log file available")
    
    def clear_log(self):
        """Clear the current log file"""
        if self.log_file and os.path.exists(self.log_file):
            result = messagebox.askyesno("Clear Log", 
                                       "Are you sure you want to clear the log file?")
            if result:
                try:
                    with open(self.log_file, 'w') as f:
                        f.write("")
                    self.refresh_log_preview()
                    messagebox.showinfo("Success", "Log file cleared")
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to clear log file: {e}")
        else:
            messagebox.showwarning("Warning", "No log file to clear")
    
    def revoke_permission(self):
        """Revoke permission"""
        result = messagebox.askyesno("Revoke Permission", 
                                   "Are you sure you want to revoke permission?")
        if result:
            revoke_permission()
            messagebox.showinfo("Success", "Permission revoked")
    
    def show_help(self):
        """Show help information"""
        help_text = """Simple Keylogger GUI - Help

CONTROLS:
• Start/Stop Keylogger: Toggle keylogger on/off
• Browse: Select custom log file location
• Refresh Log: Update log preview
• Open Log File: Open log in text editor
• Clear Log: Clear current log file
• Revoke Permission: Remove permission file

SETTINGS:
• Include Timestamp: Add timestamps to log entries
• Include Application Info: Log active application
• Add to Windows Startup: Auto-start with Windows

STATUS:
• Shows current keylogger status
• Displays log file location
• Shows runtime and log size
• Real-time updates

EMERGENCY STOP:
• Press Ctrl+Alt+K to stop immediately
• Or click the Stop button

ETHICAL USE:
• Educational purposes only
• Get explicit permission
• Respect privacy
• Use responsibly

For more information, see README.md"""
        
        help_window = tk.Toplevel(self.root)
        help_window.title("Help")
        help_window.geometry("600x500")
        
        text_widget = scrolledtext.ScrolledText(help_window, wrap=tk.WORD)
        text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        text_widget.insert(1.0, help_text)
        text_widget.config(state=tk.DISABLED)
    
    def update_status(self):
        """Update status information"""
        if self.is_running and self.start_time:
            elapsed = time.time() - self.start_time
            hours = int(elapsed // 3600)
            minutes = int((elapsed % 3600) // 60)
            seconds = int(elapsed % 60)
            runtime = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            self.runtime_label.config(text=f"Runtime: {runtime}")
        
        if self.log_file and os.path.exists(self.log_file):
            try:
                size_kb = os.path.getsize(self.log_file) / 1024
                self.log_size_label.config(text=f"Log Size: {size_kb:.1f} KB")
            except:
                self.log_size_label.config(text="Log Size: Unknown")
        
        # Update every second
        self.root.after(1000, self.update_status)
    
    def on_closing(self):
        """Handle window closing"""
        if self.is_running:
            result = messagebox.askyesno("Stop Keylogger", 
                                       "Keylogger is still running. Stop it before closing?")
            if result:
                self.stop_keylogger()
        
        self.root.destroy()

def main():
    """Main function to start the GUI"""
    root = tk.Tk()
    app = KeyloggerGUI(root)
    
    # Handle window closing
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    
    # Start the GUI
    root.mainloop()

if __name__ == "__main__":
    main() 