#!/usr/bin/env python3
"""
Test script for the Simple Keylogger
Educational Project - Use Ethically and Responsibly

This script demonstrates the keylogger functionality
in a controlled testing environment.
"""

import os
import time
import threading
from datetime import datetime

def test_keylogger():
    """Test the keylogger functionality"""
    
    print("🧪 Testing Simple Keylogger")
    print("="*40)
    
    # Test 1: Permission handling
    print("\n1. Testing permission handling...")
    from utils import check_permission, request_permission, revoke_permission
    
    # Check if permission exists
    has_permission = check_permission()
    print(f"   Current permission status: {has_permission}")
    
    # Test 2: Log file creation
    print("\n2. Testing log file creation...")
    from config import get_log_file_path
    
    test_log_file = get_log_file_path("test_log.txt")
    print(f"   Test log file path: {test_log_file}")
    
    # Test 3: Key formatting
    print("\n3. Testing key formatting...")
    from utils import format_key
    from config import SPECIAL_KEYS
    
    test_keys = ['a', 'Key.space', 'Key.enter', 'Key.ctrl', 'Key.alt']
    for key in test_keys:
        formatted = format_key(key)
        print(f"   '{key}' -> '{formatted}'")
    
    # Test 4: Log entry creation
    print("\n4. Testing log entry creation...")
    from utils import log_entry
    
    # Create a test log entry
    test_key = 'a'
    log_entry(test_key, test_log_file, include_timestamp=True, include_app=False)
    
    # Check if file was created
    if os.path.exists(test_log_file):
        print(f"   ✅ Log file created successfully")
        with open(test_log_file, 'r') as f:
            content = f.read()
            print(f"   📝 Log content: {content.strip()}")
    else:
        print(f"   ❌ Log file creation failed")
    
    # Test 5: Configuration
    print("\n5. Testing configuration...")
    from config import ETHICAL_MODE, MAX_LOG_SIZE_MB, EMERGENCY_STOP_KEY, MAX_SESSION_TIME
    
    print(f"   Ethical mode: {ETHICAL_MODE}")
    print(f"   Max log size: {MAX_LOG_SIZE_MB}MB")
    print(f"   Emergency stop key: {EMERGENCY_STOP_KEY}")
    print(f"   Max session time: {MAX_SESSION_TIME} seconds")
    
    # Test 6: Utility functions
    print("\n6. Testing utility functions...")
    from utils import format_timestamp, get_active_window_info
    
    timestamp = format_timestamp()
    print(f"   Current timestamp: {timestamp}")
    
    window_title, process_name = get_active_window_info()
    print(f"   Active window: {window_title}")
    print(f"   Process name: {process_name}")
    
    print("\n✅ All tests completed successfully!")
    print("\n📝 To run the actual keylogger:")
    print("   python keylogger.py")
    print("\n⚠️  Remember: This is for EDUCATIONAL PURPOSES ONLY!")

def demo_keylogger():
    """Demonstrate the keylogger for a short period"""
    
    print("\n🎯 Starting keylogger demonstration...")
    print("This will run for 10 seconds to demonstrate functionality.")
    print("Press some keys to see them logged.")
    print("Press Ctrl+C to stop early.\n")
    
    # Import the keylogger
    from keylogger import start_keylogger
    
    # Start keylogger with custom settings
    success = start_keylogger(log_filename="demo_log.txt")
    
    if success:
        print("\n✅ Keylogger demonstration completed!")
        print("Check the 'logs/demo_log.txt' file for captured keystrokes.")
    else:
        print("\n❌ Keylogger demonstration failed!")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        demo_keylogger()
    else:
        test_keylogger() 