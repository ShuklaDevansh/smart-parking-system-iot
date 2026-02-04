# 🚗 Smart Parking System with License Plate Recognition

A comprehensive IoT-based smart parking system that uses computer vision to detect and recognize license plates in real-time using Raspberry Pi and OpenCV. The system automatically uploads detection data to ThingSpeak for cloud-based monitoring and analytics.

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.0+-green.svg)
![Raspberry Pi](https://img.shields.io/badge/Raspberry%20Pi-Compatible-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 Table of Contents

- [Features](#features)
- [System Architecture](#system-architecture)
- [Hardware Requirements](#hardware-requirements)
- [Software Requirements](#software-requirements)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Data Visualization](#data-visualization)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgments](#acknowledgments)

## ✨ Features

- **Real-time License Plate Detection**: Uses Haar Cascade classifier for accurate plate detection
- **OCR Recognition**: Extracts license plate numbers using Tesseract OCR
- **Smart Tracking**: Prevents duplicate entries with 5-second confirmation threshold
- **Cloud Integration**: Automatic upload to ThingSpeak IoT platform
- **Data Logging**: CSV export for further analysis
- **Visualization**: R-based hourly analysis charts
- **Raspberry Pi Optimized**: Designed for efficient operation on embedded systems

## 🏗️ System Architecture

```
┌─────────────────┐
│  Raspberry Pi   │
│   Camera Module │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  License Plate  │
│    Detection    │
│   (OpenCV +     │
│  Haar Cascade)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   OCR Engine    │
│  (Tesseract)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Data Storage   │
│   (CSV File)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   ThingSpeak    │
│  Cloud Upload   │
└─────────────────┘
```

## 🔧 Hardware Requirements

- **Raspberry Pi** (Model 3B+ or higher recommended)
- **Raspberry Pi Camera Module** (v2 or HQ Camera)
- **Power Supply** (5V, 3A minimum)
- **MicroSD Card** (32GB or larger, Class 10)
- **Optional**: Case with camera mount

## 💻 Software Requirements

- **Operating System**: Raspberry Pi OS (Bullseye or newer)
- **Python**: 3.7 or higher
- **Libraries**:
  - OpenCV (`opencv-python`)
  - Tesseract OCR (`pytesseract`)
  - PiCamera2 (`picamera2`)
  - Pandas (`pandas`)
  - Requests (`requests`)
  - NumPy (`numpy`)
- **Additional Tools**:
  - R (for data visualization)
  - Tesseract OCR Engine

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/smart-parking-system.git
cd smart-parking-system
```

### 2. System Dependencies

```bash
# Update system packages
sudo apt-get update && sudo apt-get upgrade -y

# Install Tesseract OCR
sudo apt-get install tesseract-ocr -y

# Install Python dependencies
pip3 install -r requirements.txt

# Install R (optional, for visualization)
sudo apt-get install r-base -y
```

### 3. Enable Camera Interface

```bash
sudo raspi-config
# Navigate to: Interfacing Options > Camera > Enable
sudo reboot
```

### 4. Verify Installation

```bash
# Check Python version
python3 --version

# Check OpenCV installation
python3 -c "import cv2; print(cv2.__version__)"

# Check camera
libcamera-hello
```

## ⚙️ Configuration

### 1. ThingSpeak Setup

1. Create a free account at [ThingSpeak.com](https://thingspeak.com/)
2. Create a new channel with 2 fields:
   - **Field 1**: Timestamp
   - **Field 2**: License Plate Number
3. Copy your **Write API Key**

### 2. Update Configuration

Edit `src/cloud_uploader.py`:

```python
API_KEY = 'YOUR_THINGSPEAK_API_KEY'
```

**Better approach**: Use environment variables:

```bash
export THINGSPEAK_API_KEY='your_api_key_here'
```

### 3. Adjust Detection Parameters (Optional)

Edit `src/license_plate_detector.py`:

```python
detection_threshold=5  # Seconds before confirming detection
scaleFactor=1.2       # Detection sensitivity
minNeighbors=5        # Detection accuracy
minSize=(25, 25)      # Minimum plate size
```

## 🚀 Usage

### Running the Detection System

```bash
cd src
python3 license_plate_detector.py
```

The system will:
1. Initialize the camera
2. Start detecting license plates
3. Log detections to `../data/detected_plates.csv`
4. Display real-time detection count

**Exit**: Press `q` to stop the system

### Uploading Data to Cloud

```bash
cd src
python3 cloud_uploader.py
```

This will upload all detected plates from the CSV file to ThingSpeak.

### Generating Visualizations

```bash
cd visualization
Rscript hourly_analysis.r
```

This creates `hourly_plate_count.png` with hourly detection statistics.

## 📁 Project Structure

```
smart-parking-system/
│
├── src/
│   ├── license_plate_detector.py    # Main detection script
│   └── cloud_uploader.py            # ThingSpeak uploader
│
├── data/
│   └── detected_plates.csv          # Detection logs (generated)
│
├── models/
│   └── haarcascade_russian_plate_number.xml  # Haar Cascade model
│
├── visualization/
│   └── hourly_analysis.r            # R visualization script
│
├── docs/
│   └── SETUP_GUIDE.md               # Detailed setup instructions
│
├── requirements.txt                 # Python dependencies
├── .gitignore                       # Git ignore file
├── LICENSE                          # MIT License
└── README.md                        # This file
```

## 🔍 How It Works

### 1. **Plate Detection**
- Captures video frames from Raspberry Pi camera
- Converts to grayscale for processing
- Uses Haar Cascade classifier to detect rectangular plate regions

### 2. **OCR Recognition**
- Extracts detected plate region
- Applies Tesseract OCR with PSM mode 8 (single word)
- Normalizes text (uppercase, alphanumeric only)

### 3. **Smart Tracking**
- Tracks each unique plate with first/last seen timestamps
- Requires 5 consecutive seconds of detection before storing
- Prevents duplicate entries from the same vehicle

### 4. **Data Storage**
- Saves confirmed detections to CSV with timestamp
- Format: `created_at, field1, field2`

### 5. **Cloud Sync**
- Uploads CSV data to ThingSpeak via REST API
- Respects 15-second rate limit
- Provides upload status for each entry

## 📊 Data Visualization

The system includes R-based visualization tools for analyzing parking patterns:

- **Hourly Distribution**: Bar chart showing vehicle count by hour
- **Peak Hours**: Identifies busiest parking times
- **Statistics**: Average, min, max detections per hour

Sample output:
```
=== Summary Statistics ===
Total plates detected: 96
Average per hour: 4.00
Peak hour: 13:00 (7 plates)
Minimum hour: 02:00 (2 plates)
```

## 🐛 Troubleshooting

### Camera Not Detected
```bash
# Check camera connection
vcgencmd get_camera

# Expected output: supported=1 detected=1
```

### OCR Not Working
```bash
# Verify Tesseract installation
tesseract --version

# Test OCR manually
tesseract image.jpg output
```

### Low Detection Accuracy
- Improve lighting conditions
- Adjust `scaleFactor` and `minNeighbors` parameters
- Clean camera lens
- Increase camera resolution in configuration

### ThingSpeak Upload Failures
- Verify API key is correct
- Check internet connection
- Ensure 15-second delay between uploads
- Verify ThingSpeak channel configuration

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 🙏 Acknowledgments

- **OpenCV Community** - For excellent computer vision tools
- **Tesseract OCR** - Google's open-source OCR engine
- **ThingSpeak** - MathWorks IoT platform
- **Raspberry Pi Foundation** - For affordable embedded computing

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**⭐ If you find this project useful, please consider giving it a star!**
