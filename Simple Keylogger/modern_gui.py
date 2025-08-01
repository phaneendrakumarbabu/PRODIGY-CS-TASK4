#!/usr/bin/env python3
"""
Modern Simple Keylogger GUI - Educational Project
Use Ethically and Responsibly

A beautiful, modern GUI interface for the Simple Keylogger
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import threading
import time
import os
from datetime import datetime
import json

# Import our modules
from config import *
from utils import *
from keylogger import start_keylogger

class ModernKeyloggerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Keylogger - Educational Project")
        self.root.geometry("900x700")
        self.root.configure(bg='#2c3e50')
        
        # Variables
        self.is_running = False
        self.log_file = None
        self.start_time = None
        self.keylogger_thread = None
        self.settings = self.load_settings()
        
        # Setup styling
        self.setup_styling()
        
        # Create GUI
        self.create_widgets()
        
        # Update status
        self.update_status()
        
        # Center window
        self.center_window()
    
    def setup_styling(self):
        """Setup modern styling"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        self.colors = {
            'bg': '#2c3e50',
            'fg': '#ecf0f1',
            'accent': '#3498db',
            'success': '#27ae60',
            'warning': '#f39c12',
            'danger': '#e74c3c',
            'card_bg': '#34495e',
            'text': '#bdc3c7'
        }
        
        # Configure styles
        style.configure('Modern.TFrame', background=self.colors['bg'])
        style.configure('Card.TFrame', background=self.colors['card_bg'])
        style.configure('Title.TLabel', 
                      font=('Segoe UI', 20, 'bold'), 
                      foreground=self.colors['fg'],
                      background=self.colors['bg'])
        style.configure('Subtitle.TLabel', 
                      font=('Segoe UI', 12), 
                      foreground=self.colors['text'],
                      background=self.colors['bg'])
        style.configure('Status.TLabel', 
                      font=('Segoe UI', 10), 
                      foreground=self.colors['fg'],
                      background=self.colors['card_bg'])
        style.configure('Success.TLabel', 
                      font=('Segoe UI', 10, 'bold'), 
                      foreground=self.colors['success'],
                      background=self.colors['card_bg'])
        style.configure('Warning.TLabel', 
                      font=('Segoe UI', 10, 'bold'), 
                      foreground=self.colors['warning'],
                      background=self.colors['card_bg'])
        
        # Configure button styles
        style.configure('Modern.TButton', 
                      font=('Segoe UI', 11, 'bold'),
                      padding=10)
        style.configure('Success.TButton', 
                      font=('Segoe UI', 11, 'bold'),
                      padding=10)
        style.configure('Danger.TButton', 
                      font=('Segoe UI', 11, 'bold'),
                      padding=10)
    
    def create_widgets(self):
        """Create modern GUI widgets"""
        
        # Main container
        main_frame = ttk.Frame(self.root, style='Modern.TFrame')
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Header
        self.create_header(main_frame)
        
        # Content area
        content_frame = ttk.Frame(main_frame, style='Modern.TFrame')
        content_frame.pack(fill="both", expand=True, pady=(20, 0))
        
        # Left panel (controls)
        left_panel = self.create_left_panel(content_frame)
        left_panel.pack(side="left", fill="y", padx=(0, 10))
        
        # Right panel (status and logs)
        right_panel = self.create_right_panel(content_frame)
        right_panel.pack(side="right", fill="both", expand=True)
    
    def create_header(self, parent):
        """Create header section"""
        header_frame = ttk.Frame(parent, style='Modern.TFrame')
        header_frame.pack(fill="x", pady=(0, 20))
        
        # Title
        title_label = ttk.Label(header_frame, 
                               text="🔐 Simple Keylogger", 
                               style='Title.TLabel')
        title_label.pack()
        
        # Subtitle
        subtitle_label = ttk.Label(header_frame, 
                                  text="Educational Project - Use Ethically and Responsibly", 
                                  style='Subtitle.TLabel')
        subtitle_label.pack()
        
        # Warning banner
        warning_frame = ttk.Frame(header_frame, style='Card.TFrame')
        warning_frame.pack(fill="x", pady=(15, 0))
        
        warning_text = """⚠️  ETHICAL CONSIDERATIONS: This tool is for EDUCATIONAL PURPOSES ONLY.
• NEVER use without explicit permission • NEVER use for malicious purposes • RESPECT privacy and legal boundaries"""
        
        warning_label = ttk.Label(warning_frame, 
                                 text=warning_text, 
                                 style='Warning.TLabel',
                                 wraplength=800)
        warning_label.pack(padx=15, pady=10)
    
    def create_left_panel(self, parent):
        """Create left control panel"""
        left_frame = ttk.Frame(parent, style='Card.TFrame')
        left_frame.configure(width=300)
        left_frame.pack_propagate(False)
        
        # Control section
        control_frame = ttk.LabelFrame(left_frame, 
                                      text="🎮 Controls", 
                                      style='Card.TFrame')
        control_frame.pack(fill="x", padx=15, pady=15)
        
        # Start/Stop button
        self.start_btn = ttk.Button(control_frame, 
                                   text="▶️ Start Keylogger", 
                                   command=self.toggle_keylogger, 
                                   style='Success.TButton')
        self.start_btn.pack(fill="x", padx=10, pady=10)
        
        # Log file section
        log_frame = ttk.LabelFrame(left_frame, 
                                  text="📁 Log File", 
                                  style='Card.TFrame')
        log_frame.pack(fill="x", padx=15, pady=10)
        
        # Log file entry
        ttk.Label(log_frame, text="File Name:", style='Status.TLabel').pack(anchor="w", padx=10, pady=(10, 5))
        
        self.log_file_var = tk.StringVar(value="auto")
        log_entry = ttk.Entry(log_frame, textvariable=self.log_file_var, font=('Segoe UI', 10))
        log_entry.pack(fill="x", padx=10, pady=(0, 10))
        
        # Browse button
        browse_btn = ttk.Button(log_frame, 
                               text="📂 Browse", 
                               command=self.browse_file,
                               style='Modern.TButton')
        browse_btn.pack(fill="x", padx=10, pady=(0, 10))
        
        # Settings section
        settings_frame = ttk.LabelFrame(left_frame, 
                                       text="⚙️ Settings", 
                                       style='Card.TFrame')
        settings_frame.pack(fill="x", padx=15, pady=10)
        
        # Settings checkboxes
        self.include_timestamp_var = tk.BooleanVar(value=True)
        timestamp_check = ttk.Checkbutton(settings_frame, 
                                        text="📅 Include Timestamp", 
                                        variable=self.include_timestamp_var,
                                        style='Status.TLabel')
        timestamp_check.pack(anchor="w", padx=10, pady=5)
        
        self.include_app_var = tk.BooleanVar(value=True)
        app_check = ttk.Checkbutton(settings_frame, 
                                   text="🖥️ Include Application Info", 
                                   variable=self.include_app_var,
                                   style='Status.TLabel')
        app_check.pack(anchor="w", padx=10, pady=5)
        
        self.add_to_startup_var = tk.BooleanVar(value=False)
        startup_check = ttk.Checkbutton(settings_frame, 
                                       text="🚀 Add to Windows Startup", 
                                       variable=self.add_to_startup_var,
                                       style='Status.TLabel')
        startup_check.pack(anchor="w", padx=10, pady=5)
        
        # Action buttons
        actions_frame = ttk.LabelFrame(left_frame, 
                                      text="🔧 Actions", 
                                      style='Card.TFrame')
        actions_frame.pack(fill="x", padx=15, pady=10)
        
        # Action buttons
        refresh_btn = ttk.Button(actions_frame, 
                                text="🔄 Refresh Log", 
                                command=self.refresh_log,
                                style='Modern.TButton')
        refresh_btn.pack(fill="x", padx=10, pady=5)
        
        open_btn = ttk.Button(actions_frame, 
                              text="📖 Open Log File", 
                              command=self.open_log,
                              style='Modern.TButton')
        open_btn.pack(fill="x", padx=10, pady=5)
        
        clear_btn = ttk.Button(actions_frame, 
                               text="🗑️ Clear Log", 
                               command=self.clear_log,
                               style='Modern.TButton')
        clear_btn.pack(fill="x", padx=10, pady=5)
        
        help_btn = ttk.Button(actions_frame, 
                              text="❓ Help", 
                              command=self.show_help,
                              style='Modern.TButton')
        help_btn.pack(fill="x", padx=10, pady=5)
        
        return left_frame
    
    def create_right_panel(self, parent):
        """Create right status and log panel"""
        right_frame = ttk.Frame(parent, style='Modern.TFrame')
        
        # Status section
        status_frame = ttk.LabelFrame(right_frame, 
                                     text="📊 Status", 
                                     style='Card.TFrame')
        status_frame.pack(fill="x", pady=(0, 15))
        
        # Status grid
        status_grid = ttk.Frame(status_frame, style='Card.TFrame')
        status_grid.pack(fill="x", padx=15, pady=15)
        
        # Status indicators
        self.status_label = ttk.Label(status_grid, 
                                     text="🛑 Status: Stopped", 
                                     style='Status.TLabel')
        self.status_label.grid(row=0, column=0, sticky="w", pady=2)
        
        self.log_file_label = ttk.Label(status_grid, 
                                       text="📁 Log File: None", 
                                       style='Status.TLabel')
        self.log_file_label.grid(row=1, column=0, sticky="w", pady=2)
        
        self.runtime_label = ttk.Label(status_grid, 
                                      text="⏱️ Runtime: 00:00:00", 
                                      style='Status.TLabel')
        self.runtime_label.grid(row=2, column=0, sticky="w", pady=2)
        
        self.log_size_label = ttk.Label(status_grid, 
                                       text="📏 Log Size: 0 KB", 
                                       style='Status.TLabel')
        self.log_size_label.grid(row=3, column=0, sticky="w", pady=2)
        
        self.keys_captured_label = ttk.Label(status_grid, 
                                            text="⌨️ Keys Captured: 0", 
                                            style='Status.TLabel')
        self.keys_captured_label.grid(row=4, column=0, sticky="w", pady=2)
        
        # Log preview section
        preview_frame = ttk.LabelFrame(right_frame, 
                                      text="📝 Live Log Preview", 
                                      style='Card.TFrame')
        preview_frame.pack(fill="both", expand=True)
        
        # Log preview text
        self.log_text = scrolledtext.ScrolledText(
            preview_frame, 
            height=20, 
            font=('Consolas', 9),
            bg=self.colors['card_bg'],
            fg=self.colors['fg'],
            insertbackground=self.colors['fg'],
            selectbackground=self.colors['accent']
        )
        self.log_text.pack(fill="both", expand=True, padx=15, pady=15)
        
        return right_frame
    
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
        self.start_btn.config(text="⏹️ Stop Keylogger")
        self.status_label.config(text="🟢 Status: Running", style='Success.TLabel')
        
        # Show success message
        self.show_notification("Keylogger Started", "The keylogger is now running and capturing keystrokes.", "success")
    
    def stop_keylogger(self):
        """Stop the keylogger"""
        self.is_running = False
        self.start_btn.config(text="▶️ Start Keylogger")
        self.status_label.config(text="🛑 Status: Stopped", style='Status.TLabel')
        
        # Show success message
        self.show_notification("Keylogger Stopped", "The keylogger has been stopped.", "info")
    
    def run_keylogger(self, log_filename):
        """Run keylogger in thread"""
        try:
            start_keylogger(log_filename)
        except Exception as e:
            self.root.after(0, lambda: self.show_notification("Error", str(e), "error"))
            self.root.after(0, self.stop_keylogger)
    
    def request_permission(self):
        """Request permission with modern dialog"""
        result = messagebox.askyesno(
            "Permission Required",
            "This keylogger is for EDUCATIONAL PURPOSES ONLY.\n\n"
            "It will capture and log all keystrokes.\n\n"
            "IMPORTANT:\n"
            "• Only use on systems you own\n"
            "• Never use for malicious purposes\n"
            "• Respect privacy and legal boundaries\n\n"
            "Do you grant permission to run this keylogger?",
            icon='warning'
        )
        
        if result:
            try:
                with open(get_permission_file_path(), 'w') as f:
                    f.write("PERMISSION_GRANTED")
                return True
            except Exception as e:
                self.show_notification("Error", f"Failed to create permission file: {e}", "error")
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
                
                # Update keys captured count
                lines = content.strip().split('\n')
                self.keys_captured_label.config(text=f"⌨️ Keys Captured: {len(lines)}")
                
            except Exception as e:
                self.show_notification("Error", f"Failed to read log: {e}", "error")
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
                self.show_notification("Error", f"Failed to open log: {e}", "error")
        else:
            self.show_notification("Warning", "No log file available", "warning")
    
    def clear_log(self):
        """Clear log file"""
        log_file = get_log_file_path()
        if os.path.exists(log_file):
            result = messagebox.askyesno("Clear Log", "Are you sure you want to clear the log file?")
            if result:
                try:
                    with open(log_file, 'w') as f:
                        f.write("")
                    self.refresh_log()
                    self.show_notification("Success", "Log file cleared", "success")
                except Exception as e:
                    self.show_notification("Error", f"Failed to clear log: {e}", "error")
        else:
            self.show_notification("Warning", "No log file to clear", "warning")
    
    def show_help(self):
        """Show help with modern dialog"""
        help_text = """🔐 Simple Keylogger GUI - Help

🎮 CONTROLS:
• Start/Stop: Toggle keylogger on/off
• Browse: Select custom log file location
• Refresh Log: Update log preview
• Open Log File: Open in text editor
• Clear Log: Clear current log file

⚡ EMERGENCY STOP:
• Press Ctrl+Alt+K to stop immediately
• Or click the Stop button

⚙️ SETTINGS:
• Include Timestamp: Add timestamps to entries
• Include Application Info: Log active application
• Add to Windows Startup: Auto-start with Windows

📊 STATUS:
• Real-time status updates
• Runtime tracking
• Log file size monitoring
• Keys captured counter

⚠️ ETHICAL USE:
• Educational purposes only
• Get explicit permission
• Respect privacy
• Use responsibly

For more information, see README.md"""
        
        help_window = tk.Toplevel(self.root)
        help_window.title("Help - Simple Keylogger")
        help_window.geometry("500x600")
        help_window.configure(bg=self.colors['bg'])
        
        # Help text widget
        text_widget = scrolledtext.ScrolledText(
            help_window,
            wrap=tk.WORD,
            font=('Segoe UI', 10),
            bg=self.colors['card_bg'],
            fg=self.colors['fg'],
            insertbackground=self.colors['fg']
        )
        text_widget.pack(fill="both", expand=True, padx=15, pady=15)
        text_widget.insert(1.0, help_text)
        text_widget.config(state=tk.DISABLED)
    
    def show_notification(self, title, message, notification_type="info"):
        """Show modern notification"""
        icon_map = {
            "success": "✅",
            "error": "❌", 
            "warning": "⚠️",
            "info": "ℹ️"
        }
        
        icon = icon_map.get(notification_type, "ℹ️")
        messagebox.showinfo(f"{icon} {title}", message)
    
    def update_status(self):
        """Update status information"""
        if self.is_running and self.start_time:
            elapsed = time.time() - self.start_time
            hours = int(elapsed // 3600)
            minutes = int((elapsed % 3600) // 60)
            seconds = int(elapsed % 60)
            runtime = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            self.runtime_label.config(text=f"⏱️ Runtime: {runtime}")
        
        log_file = get_log_file_path()
        if os.path.exists(log_file):
            try:
                size_kb = os.path.getsize(log_file) / 1024
                self.log_size_label.config(text=f"📏 Log Size: {size_kb:.1f} KB")
                self.log_file_label.config(text=f"📁 Log File: {os.path.basename(log_file)}")
            except:
                pass
        
        # Update every second
        self.root.after(1000, self.update_status)
    
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def load_settings(self):
        """Load user settings"""
        settings_file = "gui_settings.json"
        if os.path.exists(settings_file):
            try:
                with open(settings_file, 'r') as f:
                    return json.load(f)
            except:
                pass
        return {}
    
    def save_settings(self):
        """Save user settings"""
        settings_file = "gui_settings.json"
        try:
            with open(settings_file, 'w') as f:
                json.dump(self.settings, f)
        except:
            pass

def main():
    """Start modern GUI"""
    root = tk.Tk()
    app = ModernKeyloggerGUI(root)
    
    # Handle window closing
    def on_closing():
        if app.is_running:
            result = messagebox.askyesno("Stop Keylogger", 
                                       "Keylogger is still running. Stop it before closing?")
            if result:
                app.stop_keylogger()
        app.save_settings()
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

if __name__ == "__main__":
    main() 