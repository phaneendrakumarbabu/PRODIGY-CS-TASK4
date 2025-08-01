"""
Configuration settings for the Simple Keylogger
Educational Project - Use Ethically and Responsibly
"""

import os
from datetime import datetime

# Ethical Controls
ETHICAL_MODE = True
REQUIRE_PERMISSION = True
PERMISSION_FILE = "permission_granted.txt"

# Logging Configuration
DEFAULT_LOG_DIR = "logs"
DEFAULT_LOG_FILE = f"keylog_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
MAX_LOG_SIZE_MB = 10  # Maximum log file size in MB

# Keylogger Settings
CAPTURE_INTERVAL = 0.1  # Seconds between captures
INCLUDE_TIMESTAMP = True
INCLUDE_APPLICATION = True

# Special Keys Handling
SPECIAL_KEYS = {
    'Key.space': ' ',
    'Key.enter': '\n',
    'Key.tab': '\t',
    'Key.backspace': '[BACKSPACE]',
    'Key.delete': '[DELETE]',
    'Key.esc': '[ESC]',
    'Key.ctrl': '[CTRL]',
    'Key.alt': '[ALT]',
    'Key.shift': '[SHIFT]',
    'Key.caps_lock': '[CAPS_LOCK]',
    'Key.up': '[UP]',
    'Key.down': '[DOWN]',
    'Key.left': '[LEFT]',
    'Key.right': '[RIGHT]',
    'Key.home': '[HOME]',
    'Key.end': '[END]',
    'Key.page_up': '[PAGE_UP]',
    'Key.page_down': '[PAGE_DOWN]',
    'Key.insert': '[INSERT]',
    'Key.f1': '[F1]',
    'Key.f2': '[F2]',
    'Key.f3': '[F3]',
    'Key.f4': '[F4]',
    'Key.f5': '[F5]',
    'Key.f6': '[F6]',
    'Key.f7': '[F7]',
    'Key.f8': '[F8]',
    'Key.f9': '[F9]',
    'Key.f10': '[F10]',
    'Key.f11': '[F11]',
    'Key.f12': '[F12]',
}

# Application-specific settings
SUPPORTED_PLATFORMS = ['win32', 'linux', 'darwin']
STARTUP_REGISTRY_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
STARTUP_VALUE_NAME = "SimpleKeylogger"

# Safety Features
EMERGENCY_STOP_KEY = 'ctrl+alt+k'  # Emergency stop combination
MAX_SESSION_TIME = 3600  # Maximum session time in seconds (1 hour)
AUTO_STOP_AFTER_IDLE = 300  # Auto-stop after 5 minutes of inactivity

# File Paths
def get_log_directory():
    """Get the log directory path, create if it doesn't exist"""
    log_dir = os.path.join(os.getcwd(), DEFAULT_LOG_DIR)
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    return log_dir

def get_log_file_path(filename=None):
    """Get the full path for the log file"""
    if filename is None:
        filename = DEFAULT_LOG_FILE
    return os.path.join(get_log_directory(), filename)

def get_permission_file_path():
    """Get the permission file path"""
    return os.path.join(os.getcwd(), PERMISSION_FILE) 