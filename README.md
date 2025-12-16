#  Face Recognition & Attendance System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.5+-green.svg)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Latest-orange.svg)
![Platform](https://img.shields.io/badge/Platform-macOS-lightgrey.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**A modern, automated face recognition and attendance management system built with Python, OpenCV, and MediaPipe.**

[Features](#-features) • [Demo](#-demo) • [Installation](#-installation) • [Usage](#-usage) • [Documentation](#-documentation)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Technology Stack](#-technology-stack)
- [System Requirements](#-system-requirements)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [How It Works](#-how-it-works)
- [Configuration](#-configuration)
- [Building the App](#-building-the-app)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)

---

## 🌟 Overview

The **Face Recognition & Attendance System** is a comprehensive solution for automated attendance tracking using facial recognition technology. Built with modern computer vision libraries, it provides a contactless, efficient, and accurate way to manage attendance in educational institutions, corporate offices, and events.

### 🎯 Key Highlights

- **Real-time Face Detection** using Google's MediaPipe
- **Accurate Recognition** with LBPH (Local Binary Patterns Histograms) algorithm
- **Automated Attendance Logging** with CSV export
- **Modern Dark-themed UI** for professional appearance
- **Standalone macOS Application** - no installation required
- **Visual Guidance** for optimal face capture

---

## ✨ Features

### 🎥 Face Recording
- Captures **100 images** in 25 seconds for comprehensive training
- **MediaPipe-powered** face detection with 50% confidence threshold
- **Visual guidance circle** helps users position their face correctly
- Real-time capture counter and progress feedback
- Automatic face region extraction with extended boundaries

### 🔍 Face Recognition
- **LBPH algorithm** for robust face recognition
- Real-time recognition with live camera feed
- Confidence-based matching (threshold < 120)
- Handles multiple registered users
- Green/Red visual indicators for recognition status

### 📊 Attendance Management
- Automatic attendance logging with timestamp
- CSV export with Name, Date, Time, and Day
- 10-second confirmation display after attendance
- Persistent storage for historical records
- Easy data export for analysis

### 🎨 User Interface
- **Dark-themed** modern design (#1e1e2f background)
- Custom styled buttons with hover effects
- Input validation and error handling
- Centered, responsive dialogs
- Professional color scheme (Green: #4caf50, Red: #b33a3a)

---

## 🛠 Technology Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| **Python** | 3.8+ | Core programming language |
| **OpenCV** | 4.5+ | Computer vision and image processing |
| **MediaPipe** | Latest | Real-time face detection |
| **NumPy** | Latest | Numerical computations |
| **Tkinter** | Built-in | Graphical user interface |
| **py2app** | Latest | macOS application packaging |

### 📚 Key Libraries

```python
import cv2                    # OpenCV for computer vision
import mediapipe as mp        # Google's MediaPipe for face detection
import numpy as np            # Numerical operations
import tkinter as tk          # GUI framework
from tkinter import ttk       # Themed widgets
import csv                    # CSV file handling
from datetime import datetime # Timestamp management
```

---

## 💻 System Requirements

### Minimum Requirements
- **OS:** macOS 10.14 (Mojave) or later
- **RAM:** 4 GB
- **Camera:** Built-in or external webcam
- **Storage:** 500 MB free space
- **Python:** 3.8 or higher (for development)

### Recommended
- **OS:** macOS 11 (Big Sur) or later
- **RAM:** 8 GB
- **Camera:** HD webcam (720p or higher)
- **Storage:** 1 GB free space

---

## 🚀 Installation

### Option 1: Run from Source (Development)

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/face-recognition-attendance.git
   cd face-recognition-attendance
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python3 face_record.py
   ```

### Option 2: Use Standalone App (End Users)

1. **Download** the `.app` file from [Releases](#)
2. **Move** to Applications folder
3. **Double-click** to launch
4. **Grant camera permission** when prompted

---

## 📖 Usage

### 1️⃣ Recording a New Face

1. Launch the application
2. Select **"Record Face"** from the menu
3. Enter your name in the dialog
4. Position your face within the green circle
5. Move your face: **Left, Right, Up, Down**
6. Wait for 100 images to be captured (~25 seconds)
7. Images saved to `face_dataset/all_images/`

**Example:**
```
YourName_000.jpg
YourName_001.jpg
YourName_002.jpg
...
YourName_099.jpg
```

### 2️⃣ Recognizing Faces

1. Select **"Recognize Face"** from the menu
2. Face the camera
3. Your name appears in **green** if recognized
4. "Face not recognized" appears in **red** if unknown
5. Press **ESC** to exit

### 3️⃣ Adding Attendance

1. Select **"Add Attendance"** from the menu
2. Face the camera for recognition
3. If recognized, attendance is automatically logged
4. Confirmation window shows for 10 seconds
5. Check `attendance.csv` for records

**Sample attendance.csv:**
```csv
Name,Date,Time,Day
John Doe,2025-12-16,09:15:30,Tuesday
Jane Smith,2025-12-16,09:16:45,Tuesday
```

---

## 📁 Project Structure

```
face-recognition-attendance/
├── face_record.py              # Main application (standalone)
├── face_record_gui.py          # GUI version
├── setup.py                    # py2app configuration
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── face_dataset/
│   └── all_images/             # Stored face images
│       ├── John_000.jpg
│       ├── John_001.jpg
│       └── ...
├── attendance.csv              # Attendance records
└── dist/
    └── Face Recognition & Attendance.app
```

---

## 🔧 How It Works

### Face Recording Process

```mermaid
graph LR
    A[Start] --> B[Open Camera]
    B --> C[Detect Face with MediaPipe]
    C --> D{Face Detected?}
    D -->|Yes| E[Extract Face Region]
    D -->|No| C
    E --> F[Save Image]
    F --> G{100 Images?}
    G -->|No| C
    G -->|Yes| H[Stop & Close]
```

### Face Recognition Algorithm

1. **Load Dataset:** Scan `face_dataset/all_images/` for training images
2. **Extract Labels:** Parse filenames (e.g., `John_000.jpg` → `John`)
3. **Prepare Data:** Resize to 100×100px, convert to grayscale
4. **Train Model:** Use LBPH recognizer with collected images
5. **Real-time Recognition:** Detect faces and predict identity
6. **Confidence Check:** Accept if confidence < 120

### LBPH Algorithm Explained

**Local Binary Patterns Histograms (LBPH)** works by:
- Dividing face into small regions
- Extracting local binary patterns
- Creating histograms of patterns
- Comparing histograms for matching
- **Advantage:** Robust to lighting and expressions

---

## ⚙️ Configuration

### Adjusting Capture Settings

Edit `face_record.py` or `face_record_gui.py`:

```python
# In record_face_images() function
record_face_images(
    output_dir=all_images_dir,
    user_name=user_name,
    max_images=100,        # Change number of images
    total_time=25,         # Change capture duration (seconds)
    face_id_style=True     # Enable/disable visual circle
)
```

### Changing Recognition Threshold

```python
# In recognize_face_and_get_name() function
if confidence < 120:  # Lower = stricter, Higher = more lenient
    name_text = label_names.get(label, "Unknown")
```

### Custom Dataset Path

```python
# Change dataset location
dataset_path = "/your/custom/path/face_dataset/all_images"
```

---

## 📦 Building the App

### Prerequisites

```bash
pip install py2app
```

### Build Commands

1. **Clean previous builds**
   ```bash
   rm -rf build dist
   ```

2. **Create alias mode (for testing)**
   ```bash
   python3 setup.py py2app -A
   ```

3. **Create production build**
   ```bash
   python3 setup.py py2app
   ```

4. **Test the application**
   ```bash
   open "dist/Face Recognition & Attendance.app"
   ```

### setup.py Configuration

```python
from setuptools import setup
import cv2, os

opencv_data = cv2.data.haarcascades
haar_file = os.path.join(opencv_data, 'haarcascade_frontalface_default.xml')

APP = ['face_record_gui.py']
DATA_FILES = [('haarcascades', [haar_file])]
OPTIONS = {
    'argv_emulation': False,
    'packages': ['numpy', 'cv2', 'mediapipe', 'tkinter'],
    'plist': {
        'CFBundleName': 'Face Recognition & Attendance',
        'NSCameraUsageDescription': 'Camera access for face recognition.',
    }
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
```

---

## 🐛 Troubleshooting

### Camera Not Opening

**Problem:** Camera window doesn't appear

**Solutions:**
1. Check camera permissions in System Preferences → Security & Privacy
2. Ensure no other app is using the camera
3. Try restarting the application
4. Check if camera is properly connected

### Face Not Recognized

**Problem:** System shows "Face not recognized"

**Solutions:**
1. Ensure you've recorded at least 100 images
2. Check lighting conditions (avoid backlighting)
3. Face the camera directly
4. Adjust confidence threshold in code
5. Re-record face images with better quality

### Import Errors

**Problem:** `ModuleNotFoundError: No module named 'cv2'`

**Solution:**
```bash
pip install opencv-python opencv-contrib-python
pip install mediapipe numpy
```

### Application Won't Launch

**Problem:** .app file won't open on macOS

**Solutions:**
1. Right-click → Open (first time only)
2. System Preferences → Security & Privacy → Allow
3. Check Console.app for error messages
4. Rebuild with `python3 setup.py py2app`

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

### Development Guidelines

- Follow PEP 8 style guide
- Add comments for complex logic
- Test on multiple macOS versions
- Update documentation for new features

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2025 Latifa Amar Said Al-Nahdy

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

## 🎓 Use Cases

- 🏫 **Educational Institutions** - Student attendance tracking
- 🏢 **Corporate Offices** - Employee time management
- 🎪 **Events** - Quick check-in for conferences
- 🔒 **Security** - Access control systems
- 🏥 **Healthcare** - Patient check-in

---

## 🚀 Future Enhancements

- [ ] Database integration (SQLite/PostgreSQL)
- [ ] Multi-face recognition for groups
- [ ] Cloud synchronization
- [ ] Mobile app companion
- [ ] Advanced analytics dashboard
- [ ] Windows and Linux support
- [ ] REST API for integration
- [ ] Email notifications
- [ ] Export to Excel/PDF

---

## 🙏 Acknowledgments

- [OpenCV](https://opencv.org/) - Computer vision library
- [MediaPipe](https://mediapipe.dev/) - Google's ML solutions
- [py2app](https://py2app.readthedocs.io/) - Python to macOS app
- [Tkinter](https://docs.python.org/3/library/tkinter.html) - GUI framework

---



<div align="center">

**Made with ❤️ by Tifa**



[⬆ Back to Top](#-face-recognition--attendance-system)

</div>