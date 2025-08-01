# Simple Keylogger - Educational Project

## ⚠️ IMPORTANT ETHICAL CONSIDERATIONS

**This project is for EDUCATIONAL PURPOSES ONLY.**

### Ethical Guidelines:
- **NEVER use this keylogger without explicit permission**
- **NEVER deploy on systems you don't own**
- **NEVER use for malicious purposes**
- **ALWAYS inform users before testing**
- **RESPECT privacy and legal boundaries**

### Legal Notice:
This tool is intended solely for educational purposes, learning about system programming, and understanding how keyloggers work. Users are responsible for ensuring compliance with local laws and regulations.

## Project Overview

A simple Python-based keylogger that demonstrates:
- Keyboard event capture
- File logging
- Background operation
- Ethical programming practices

## Features

- ✅ **Beautiful Modern GUI** - Stunning dark theme with professional design ✨
- ✅ **Basic GUI Interface** - Simple user-friendly graphical interface
- ✅ **Command Line Interface** - Traditional CLI version
- ✅ Captures keystrokes in real-time
- ✅ Logs to timestamped files
- ✅ Runs in background
- ✅ Configurable logging options
- ✅ Ethical usage controls
- ✅ Real-time log preview
- ✅ Easy start/stop controls
- ✅ Live status monitoring
- ✅ Keys captured counter

## Installation

1. Install Python 3.7+ if not already installed
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Beautiful GUI Version (Recommended)
```bash
# Run the beautiful GUI version
python beautiful_gui.py

# Or use the Windows batch file
run_beautiful_gui.bat
```

### Basic GUI Version
```bash
# Run the basic GUI version
python simple_gui.py

# Or use the Windows batch file
run_gui.bat
```

### Command Line Version
```bash
# Basic usage
python keylogger.py

# With custom settings
python keylogger.py --log-file custom_log.txt --startup

# Or use the Windows batch file
run_keylogger.bat
```

### Command Line Options
- `--log-file`: Specify custom log file name
- `--startup`: Add to system startup (Windows only)
- `--stop`: Stop the keylogger if running

## Files Structure

```
Simple Keylogger/
├── keylogger.py          # CLI version of the keylogger
├── simple_gui.py         # Basic GUI version
├── beautiful_gui.py      # Beautiful modern GUI ✨ NEW
├── utils.py              # Utility functions
├── config.py             # Configuration settings
├── test_keylogger.py     # Testing and demonstration script
├── install.py            # Installation script
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── run_keylogger.bat    # Windows batch file for CLI version
├── run_gui.bat          # Windows batch file for basic GUI
├── run_beautiful_gui.bat # Windows batch file for beautiful GUI ✨ NEW
└── logs/                # Log files directory
```

## Educational Value

This project teaches:
- Event-driven programming
- File I/O operations
- System programming concepts
- Ethical software development
- Cross-platform compatibility

## Safety Features

- Permission-based operation
- Clear logging of all activities
- Easy to stop and remove
- Transparent operation

## License

Educational Use Only - Not for Commercial or Malicious Use 