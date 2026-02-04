# 📘 Smart Parking System - Setup Guide

This guide provides detailed step-by-step instructions for setting up the Smart Parking System on your Raspberry Pi.

## Table of Contents

1. [Raspberry Pi Setup](#raspberry-pi-setup)
2. [Hardware Assembly](#hardware-assembly)
3. [Software Installation](#software-installation)
4. [Camera Configuration](#camera-configuration)
5. [ThingSpeak Configuration](#thingspeak-configuration)
6. [Testing](#testing)
7. [Autostart Configuration](#autostart-configuration)

---

## 1. Raspberry Pi Setup

### Download and Flash OS

1. Download **Raspberry Pi Imager** from [raspberrypi.com](https://www.raspberrypi.com/software/)
2. Insert microSD card (32GB minimum)
3. Flash **Raspberry Pi OS (64-bit)** recommended
4. Configure WiFi and SSH in advanced options

### First Boot

```bash
# Update system
sudo apt-get update
sudo apt-get upgrade -y

# Install essential tools
sudo apt-get install git vim htop -y
```

---

## 2. Hardware Assembly

### Camera Connection

1. **Power off** Raspberry Pi
2. Locate camera connector (between HDMI and audio jack)
3. Pull up black plastic clip gently
4. Insert camera ribbon cable (blue side facing audio jack)
5. Push clip back down to secure
6. Power on Raspberry Pi

### Physical Mounting

- Mount camera at entrance/exit point
- Ensure clear view of license plate area
- Height: 1.5-2 meters recommended
- Angle: 15-30 degrees downward

---

## 3. Software Installation

### Install System Dependencies

```bash
# Install Tesseract OCR
sudo apt-get install tesseract-ocr -y
sudo apt-get install libtesseract-dev -y

# Install Python pip
sudo apt-get install python3-pip -y

# Install system libraries for OpenCV
sudo apt-get install libopencv-dev python3-opencv -y
sudo apt-get install libatlas-base-dev -y
sudo apt-get install libjasper-dev -y
sudo apt-get install libqt4-test -y
sudo apt-get install libhdf5-dev -y
```

### Clone Repository

```bash
cd ~
git clone https://github.com/yourusername/smart-parking-system.git
cd smart-parking-system
```

### Install Python Dependencies

```bash
# Create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate

# Install requirements
pip install -r requirements.txt

# For Raspberry Pi specific packages
pip install picamera2
```

---

## 4. Camera Configuration

### Enable Camera Interface

```bash
sudo raspi-config
```

Navigate: `Interface Options` → `Legacy Camera` → `Enable` → `Finish` → `Reboot`

### Test Camera

```bash
# Test with libcamera
libcamera-hello

# Test with Python
python3 -c "from picamera2 import Picamera2; print('Camera OK')"
```

### Adjust Camera Settings (Optional)

Edit `src/license_plate_detector.py`:

```python
# Modify camera resolution
main={"format": 'XRGB8888', "size": (1280, 720)}  # Higher resolution

# Adjust for low light
# Add brightness/contrast adjustments in camera config
```

---

## 5. ThingSpeak Configuration

### Create Account

1. Visit [thingspeak.com](https://thingspeak.com/)
2. Click "Sign Up" (free account)
3. Verify email address

### Create Channel

1. Click "Channels" → "My Channels"
2. Click "New Channel"
3. Configure:
   - **Name**: Smart Parking System
   - **Field 1**: Detection Timestamp
   - **Field 2**: License Plate Number
4. Click "Save Channel"

### Get API Key

1. Go to "API Keys" tab
2. Copy "Write API Key"
3. Update `src/cloud_uploader.py`:

```python
API_KEY = 'YOUR_API_KEY_HERE'
```

**Secure Method** (recommended):

```bash
# Create environment file
echo "THINGSPEAK_API_KEY=your_key_here" > .env

# Add to .gitignore
echo ".env" >> .gitignore
```

Update script to read from environment:

```python
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv('THINGSPEAK_API_KEY')
```

---

## 6. Testing

### Test Detection System

```bash
cd ~/smart-parking-system/src
python3 license_plate_detector.py
```

**Expected Output:**
```
2025-02-04 10:30:15 - INFO - Cascade classifier loaded successfully
2025-02-04 10:30:16 - INFO - Camera initialized successfully
2025-02-04 10:30:17 - INFO - Starting license plate detection system...
```

### Test OCR Separately

```bash
# Create test image
raspistill -o test_plate.jpg

# Run OCR
tesseract test_plate.jpg output
cat output.txt
```

### Test Cloud Upload

```bash
cd ~/smart-parking-system/src
python3 cloud_uploader.py
```

Check ThingSpeak dashboard for uploaded data.

---

## 7. Autostart Configuration

### Create Systemd Service

```bash
sudo nano /etc/systemd/system/smart-parking.service
```

Add content:

```ini
[Unit]
Description=Smart Parking License Plate Detection
After=network.target

[Service]
Type=simple
User=pi
WorkingDirectory=/home/pi/smart-parking-system/src
ExecStart=/usr/bin/python3 /home/pi/smart-parking-system/src/license_plate_detector.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### Enable and Start Service

```bash
# Reload systemd
sudo systemctl daemon-reload

# Enable service
sudo systemctl enable smart-parking.service

# Start service
sudo systemctl start smart-parking.service

# Check status
sudo systemctl status smart-parking.service
```

### View Logs

```bash
# Real-time logs
sudo journalctl -u smart-parking.service -f

# Recent logs
sudo journalctl -u smart-parking.service -n 50
```

---

## Performance Optimization

### CPU Governor

```bash
# Set to performance mode
echo "performance" | sudo tee /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor
```

### Memory Configuration

Edit `/boot/config.txt`:

```bash
sudo nano /boot/config.txt
```

Add:
```ini
# Increase GPU memory
gpu_mem=256

# Camera settings
start_x=1
```

Reboot:
```bash
sudo reboot
```

---

## Troubleshooting

### Camera Issues

```bash
# Check camera detection
vcgencmd get_camera

# Check camera permissions
ls -l /dev/video0
sudo usermod -a -G video $USER
```

### Import Errors

```bash
# Reinstall OpenCV
pip uninstall opencv-python opencv-contrib-python
pip install opencv-python opencv-contrib-python

# System-wide installation
sudo apt-get install python3-opencv
```

### Permission Denied

```bash
# Fix file permissions
chmod +x src/license_plate_detector.py
chmod +x src/cloud_uploader.py
```

---

## Next Steps

1. Fine-tune detection parameters for your environment
2. Set up automated cloud uploads (cron job)
3. Create custom visualizations
4. Implement mobile notifications
5. Add database integration

For additional support, refer to the main [README.md](../README.md) or open an issue on GitHub.