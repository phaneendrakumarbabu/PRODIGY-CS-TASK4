#!/usr/bin/env python3
"""
Beautiful Simple Keylogger GUI - Educational Project
Use Ethically and Responsibly

A beautiful, modern GUI interface for the Simple Keylogger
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

class BeautifulKeyloggerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Simple Keylogger - Educational Project")
        self.root.geometry("850x650")
        self.root.configure(bg='#1a1a2e')
        
        # Variables
        self.is_running = False
        self.log_file = None
        self.start_time = None
        self.keylogger_thread = None
        
        # Colors
        self.colors = {
            'bg': '#1a1a2e',
            'card': '#16213e',
            'accent': '#0f3460',
            'text': '#e94560',
            'success': '#00ff88',
            'warning': '#ffaa00',
            'danger': '#ff4757',
            'white': '#ffffff'
        }
        
        # Setup styling
        self.setup_styling()
        
        # Create GUI
        self.create_widgets()
        
        # Update status
        self.update_status()
        
        # Center window
        self.center_window()
    
    def setup_styling(self):
        """Setup beautiful styling"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure styles
        style.configure('Beautiful.TFrame', background=self.colors['bg'])
        style.configure('Card.TFrame', background=self.colors['card'])
        style.configure('Title.TLabel', 
                      font=('Segoe UI', 24, 'bold'), 
                      foreground=self.colors['text'],
                      background=self.colors['bg'])
        style.configure('Subtitle.TLabel', 
                      font=('Segoe UI', 12), 
                      foreground=self.colors['white'],
                      background=self.colors['bg'])
        style.configure('Status.TLabel', 
                      font=('Segoe UI', 10), 
                      foreground=self.colors['white'],
                      background=self.colors['card'])
        style.configure('Success.TLabel', 
                      font=('Segoe UI', 10, 'bold'), 
                      foreground=self.colors['success'],
                      background=self.colors['card'])
        style.configure('Warning.TLabel', 
                      font=('Segoe UI', 10, 'bold'), 
                      foreground=self.colors['warning'],
                      background=self.colors['card'])
    
    def create_widgets(self):
        """Create beautiful GUI widgets"""
        
        # Main container
        main_frame = ttk.Frame(self.root, style='Beautiful.TFrame')
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Header
        self.create_header(main_frame)
        
        # Content area
        content_frame = ttk.Frame(main_frame, style='Beautiful.TFrame')
        content_frame.pack(fill="both", expand=True, pady=(20, 0))
        
        # Left panel (controls)
        left_panel = self.create_left_panel(content_frame)
        left_panel.pack(side="left", fill="y", padx=(0, 15))
        
        # Right panel (status and logs)
        right_panel = self.create_right_panel(content_frame)
        right_panel.pack(side="right", fill="both", expand=True)
    
    def create_header(self, parent):
        """Create beautiful header"""
        header_frame = ttk.Frame(parent, style='Beautiful.TFrame')
        header_frame.pack(fill="x", pady=(0, 20))
        
        # Title with icon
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
        left_frame.configure(width=280)
        left_frame.pack_propagate(False)
        
        # Control section
        control_frame = ttk.LabelFrame(left_frame, 
                                      text="🎮 Controls", 
                                      style='Card.TFrame')
        control_frame.pack(fill="x", padx=15, pady=15)
        
        # Start/Stop button
        self.start_btn = tk.Button(control_frame, 
                                   text="▶️ Start Keylogger", 
                                   command=self.toggle_keylogger,
                                   bg=self.colors['success'],
                                   fg='white',
                                   font=('Segoe UI', 12, 'bold'),
                                   relief='flat',
                                   padx=20,
                                   pady=10)
        self.start_btn.pack(fill="x", padx=10, pady=10)
        
        # Log file section
        log_frame = ttk.LabelFrame(left_frame, 
                                  text="📁 Log File", 
                                  style='Card.TFrame')
        log_frame.pack(fill="x", padx=15, pady=10)
        
        # Log file entry
        ttk.Label(log_frame, text="File Name:", style='Status.TLabel').pack(anchor="w", padx=10, pady=(10, 5))
        
        self.log_file_var = tk.StringVar(value="auto")
        log_entry = tk.Entry(log_frame, 
                            textvariable=self.log_file_var, 
                            font=('Segoe UI', 10),
                            bg=self.colors['accent'],
                            fg=self.colors['white'],
                            insertbackground=self.colors['white'])
        log_entry.pack(fill="x", padx=10, pady=(0, 10))
        
        # Browse button
        browse_btn = tk.Button(log_frame, 
                               text="📂 Browse", 
                               command=self.browse_file,
                               bg=self.colors['accent'],
                               fg=self.colors['white'],
                               font=('Segoe UI', 10),
                               relief='flat',
                               padx=15,
                               pady=5)
        browse_btn.pack(fill="x", padx=10, pady=(0, 10))
        
        # Settings section
        settings_frame = ttk.LabelFrame(left_frame, 
                                       text="⚙️ Settings", 
                                       style='Card.TFrame')
        settings_frame.pack(fill="x", padx=15, pady=10)
        
        # Settings checkboxes
        self.include_timestamp_var = tk.BooleanVar(value=True)
        timestamp_check = tk.Checkbutton(settings_frame, 
                                        text="📅 Include Timestamp", 
                                        variable=self.include_timestamp_var,
                                        fg=self.colors['white'],
                                        bg=self.colors['card'],
                                        selectcolor=self.colors['accent'],
                                        font=('Segoe UI', 10))
        timestamp_check.pack(anchor="w", padx=10, pady=5)
        
        self.include_app_var = tk.BooleanVar(value=True)
        app_check = tk.Checkbutton(settings_frame, 
                                   text="🖥️ Include Application Info", 
                                   variable=self.include_app_var,
                                   fg=self.colors['white'],
                                   bg=self.colors['card'],
                                   selectcolor=self.colors['accent'],
                                   font=('Segoe UI', 10))
        app_check.pack(anchor="w", padx=10, pady=5)
        
        self.add_to_startup_var = tk.BooleanVar(value=False)
        startup_check = tk.Checkbutton(settings_frame, 
                                       text="🚀 Add to Windows Startup", 
                                       variable=self.add_to_startup_var,
                                       fg=self.colors['white'],
                                       bg=self.colors['card'],
                                       selectcolor=self.colors['accent'],
                                       font=('Segoe UI', 10))
        startup_check.pack(anchor="w", padx=10, pady=5)
        
        # Action buttons
        actions_frame = ttk.LabelFrame(left_frame, 
                                      text="🔧 Actions", 
                                      style='Card.TFrame')
        actions_frame.pack(fill="x", padx=15, pady=10)
        
        # Action buttons
        refresh_btn = tk.Button(actions_frame, 
                                text="🔄 Refresh Log", 
                                command=self.refresh_log,
                                bg=self.colors['accent'],
                                fg=self.colors['white'],
                                font=('Segoe UI', 10),
                                relief='flat',
                                padx=15,
                                pady=5)
        refresh_btn.pack(fill="x", padx=10, pady=5)
        
        open_btn = tk.Button(actions_frame, 
                              text="📖 Open Log File", 
                              command=self.open_log,
                              bg=self.colors['accent'],
                              fg=self.colors['white'],
                              font=('Segoe UI', 10),
                              relief='flat',
                              padx=15,
                              pady=5)
        open_btn.pack(fill="x", padx=10, pady=5)
        
        clear_btn = tk.Button(actions_frame, 
                               text="🗑️ Clear Log", 
                               command=self.clear_log,
                               bg=self.colors['danger'],
                               fg=self.colors['white'],
                               font=('Segoe UI', 10),
                               relief='flat',
                               padx=15,
                               pady=5)
        clear_btn.pack(fill="x", padx=10, pady=5)
        
        help_btn = tk.Button(actions_frame, 
                              text="❓ Help", 
                              command=self.show_help,
                              bg=self.colors['accent'],
                              fg=self.colors['white'],
                              font=('Segoe UI', 10),
                              relief='flat',
                              padx=15,
                              pady=5)
        help_btn.pack(fill="x", padx=10, pady=5)
        
        return left_frame
    
    def create_right_panel(self, parent):
        """Create right status and log panel"""
        right_frame = ttk.Frame(parent, style='Beautiful.TFrame')
        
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
            bg=self.colors['card'],
            fg=self.colors['white'],
            insertbackground=self.colors['white'],
            selectbackground=self.colors['text']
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
        self.start_btn.config(text="⏹️ Stop Keylogger", bg=self.colors['danger'])
        self.status_label.config(text="🟢 Status: Running", style='Success.TLabel')
        
        # Show success message
        messagebox.showinfo("✅ Started", "Keylogger is now running and capturing keystrokes!")
    
    def stop_keylogger(self):
        """Stop the keylogger"""
        self.is_running = False
        self.start_btn.config(text="▶️ Start Keylogger", bg=self.colors['success'])
        self.status_label.config(text="🛑 Status: Stopped", style='Status.TLabel')
        
        # Show success message
        messagebox.showinfo("⏹️ Stopped", "Keylogger has been stopped.")
    
    def run_keylogger(self, log_filename):
        """Run keylogger in thread"""
        try:
            start_keylogger(log_filename)
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("❌ Error", str(e)))
            self.root.after(0, self.stop_keylogger)
    
    def request_permission(self):
        """Request permission with beautiful dialog"""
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
                messagebox.showerror("❌ Error", f"Failed to create permission file: {e}")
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
                messagebox.showerror("❌ Error", f"Failed to read log: {e}")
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
                messagebox.showerror("❌ Error", f"Failed to open log: {e}")
        else:
            messagebox.showwarning("⚠️ Warning", "No log file available")
    
    def clear_log(self):
        """Clear log file"""
        log_file = get_log_file_path()
        if os.path.exists(log_file):
            result = messagebox.askyesno("🗑️ Clear Log", "Are you sure you want to clear the log file?")
            if result:
                try:
                    with open(log_file, 'w') as f:
                        f.write("")
                    self.refresh_log()
                    messagebox.showinfo("✅ Success", "Log file cleared")
                except Exception as e:
                    messagebox.showerror("❌ Error", f"Failed to clear log: {e}")
        else:
            messagebox.showwarning("⚠️ Warning", "No log file to clear")
    
    def show_help(self):
        """Show beautiful help dialog"""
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
        help_window.title("❓ Help - Simple Keylogger")
        help_window.geometry("500x600")
        help_window.configure(bg=self.colors['bg'])
        
        # Help text widget
        text_widget = scrolledtext.ScrolledText(
            help_window,
            wrap=tk.WORD,
            font=('Segoe UI', 10),
            bg=self.colors['card'],
            fg=self.colors['white'],
            insertbackground=self.colors['white']
        )
        text_widget.pack(fill="both", expand=True, padx=15, pady=15)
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

def main():
    """Start beautiful GUI"""
    root = tk.Tk()
    app = BeautifulKeyloggerGUI(root)
    
    # Handle window closing
    def on_closing():
        if app.is_running:
            result = messagebox.askyesno("Stop Keylogger", 
                                       "Keylogger is still running. Stop it before closing?")
            if result:
                app.stop_keylogger()
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

if __name__ == "__main__":
    main() 