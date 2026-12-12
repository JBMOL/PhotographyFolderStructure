# Photography Folder Structure Creator

A lightweight, efficient PyQt-based tool for automating consistent folder hierarchies in photography workflows.

---

## Overview

**Photography Folder Structure Creator** is a desktop application designed to streamline photography project organization. It eliminates repetitive manual folder creation by automatically generating a date-based directory hierarchy with predefined media subfolders.

The tool is ideal for photographers and videographers who need quick, consistent organization when importing media from their cameras.

---

## Features

- Automated folder hierarchy generation
- Date-based organization (Year → Month → Day folder structure)
- Pre-configured media subfolders (RAW/ARW, processed images/JPG, videos/MP4)
- User-friendly GUI with PyQt interface
- Lightweight and fast with minimal dependencies
- Robust input validation (directory existence, write permissions, date validation)
- Comprehensive error handling with specific error messages
- Remembers last used directory for convenience
- Auto-clearing success messages (10-second timeout)
- Full type hints for better code quality and IDE support

---

## Generated Folder Structure

The tool creates the following hierarchy:

```
BaseDirectory/
├── YYYY
│   └── MM_MonthName
│       └── DD_MonthName_YYYY
│           ├── ARW
│           ├── JPG
│           └── MP4
```

### Example

```
C:\Users\username\
├── 2026
│   └── 04_April
│       └── 22_April_2026
│           ├── ARW
│           ├── JPG
│           └── MP4
```

---

## Usage

### Quick Start

1. **Launch the application**
   ```bash
   python main.py
   ```

2. **In the GUI:**
   - Select your base directory (defaults to Documents, remembers last used path)
   - Choose the date for your session (supports past and future dates)
   - Click Create Folders to generate the folder structure

### Features

- The application automatically remembers your last used directory
- Success messages appear for 10 seconds and then disappear automatically
- Error messages remain visible until you interact with the application
- Full validation ensures directories exist and are writable before creating folders

---

## Configuration

### Default Path

The application defaults to the user's Documents directory:

```python
DEFAULT_PATH = Path.home() / "Documents"
```

The application stores the last used directory in a configuration file located at:
```
~/.photography_folder_creator.json
```

This file is automatically created and updated each time you use the application.

To reset to default behavior, simply delete this configuration file.

---

## Requirements

- Python 3.7 or higher
- PyQt5 (or PyQt6)
- pathlib (included in Python standard library)

---

## Use Case

This tool was created to solve a common workflow challenge in photography: **repetitive folder creation**.

**Problem:** Every time you import media from your camera, you manually create the same folder structure.

**Solution:** One click to generate a complete, organized directory hierarchy ready for your media files.

---

## License

This project is licensed under the MIT License – see the LICENSE file for details.

---

## Author

JBMOL

---

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests to improve this tool.

---

## Project Structure

```
PhotographyFolderStructure/
├── main.py              # Application entry point
├── ui.py                # GUI components
├── folder_logic.py      # Folder creation logic
├── constants.py         # Configuration settings
├── README.md            # Documentation
└── LICENSE              # MIT License
```