"""
Configuration file for Smart Parking System
Copy this file to config.py and update with your settings
"""

# ThingSpeak Configuration
THINGSPEAK_API_KEY = 'YOUR_API_KEY_HERE'
THINGSPEAK_CHANNEL_ID = 'YOUR_CHANNEL_ID'

# Detection Parameters
DETECTION_THRESHOLD = 5  # Seconds before confirming a plate
SCALE_FACTOR = 1.2      # Haar Cascade scale factor
MIN_NEIGHBORS = 5        # Haar Cascade min neighbors
MIN_SIZE = (25, 25)     # Minimum plate size in pixels

# Camera Settings
CAMERA_RESOLUTION = (640, 480)
CAMERA_FORMAT = 'XRGB8888'
CAMERA_FRAMERATE = 30

# File Paths
CASCADE_PATH = '../models/haarcascade_russian_plate_number.xml'
OUTPUT_CSV = '../data/detected_plates.csv'
LOG_FILE = 'parking_system.log'

# OCR Settings
TESSERACT_CMD = '/usr/bin/tesseract'
OCR_CONFIG = '--psm 8'  # Page segmentation mode

# Logging
LOG_LEVEL = 'INFO'  # DEBUG, INFO, WARNING, ERROR, CRITICAL