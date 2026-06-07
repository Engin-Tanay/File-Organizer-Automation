# File Organizer Automation

A Python automation project that automatically organizes files into folders based on their file extensions.

## Features

* Automatically creates folders if they do not exist
* Organizes files by type
* Supports multiple file formats
* Handles unknown file types
* Prevents processing existing folders
* Case-insensitive file extension detection

## Supported File Types

| Category       | Extensions                |
| -------------- | ------------------------- |
| Text Files     | .txt                      |
| Images         | .jpg, .png                |
| PDF Files      | .pdf                      |
| Presentations  | .ppt, .pptx               |
| Music          | .mp3                      |
| Videos         | .mp4                      |
| Archives       | .zip                      |
| Spreadsheets   | .csv, .xlsx               |
| Word Documents | .doc, .docx               |
| Others         | Any unsupported extension |

## Technologies Used

* Python
* os
* shutil

## How It Works

1. Creates required folders automatically
2. Scans the target directory
3. Detects file extensions
4. Moves files to their corresponding folders
5. Places unsupported files into the "digerler" folder

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/file-organizer-automation.git
cd file-organizer-automation
```

Run the script:

```bash
python file_organizer.py
```

## Project Structure

```text
file-organizer-automation/
│
├── file_organizer.py
└── README.md
```

## Learning Outcomes

This project demonstrates:

* File system operations
* Directory management
* Automation scripting
* Python dictionaries
* Path handling
* Error prevention techniques

## Future Improvements

* GUI interface with Tkinter
* Drag-and-drop folder selection
* Duplicate file detection
* File organization by date
* Logging system
* Recursive folder scanning

## Author

Engin Ataman
# File-Organizer-Automation
