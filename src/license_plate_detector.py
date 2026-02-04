"""
Smart Parking System - License Plate Detection Module
Detects and recognizes license plates using Raspberry Pi camera and OpenCV
"""

import cv2
import numpy as np
import pytesseract
import csv
import logging
from datetime import datetime, timedelta
from picamera2 import Picamera2

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('parking_system.log'),
        logging.StreamHandler()
    ]
)

class LicensePlateDetector:
    """Main class for detecting and tracking license plates"""
    
    def __init__(self, cascade_path='../models/haarcascade_russian_plate_number.xml',
                 output_csv='../data/detected_plates.csv',
                 detection_threshold=5):
        """
        Initialize the license plate detector
        
        Args:
            cascade_path: Path to Haar Cascade XML file
            output_csv: Path to output CSV file
            detection_threshold: Time in seconds before storing a plate
        """
        self.cascade_path = cascade_path
        self.output_csv = output_csv
        self.detection_threshold = timedelta(seconds=detection_threshold)
        self.detected_plates = {}
        self.counter = 0
        
        # Initialize plate detector
        try:
            self.plate_detector = cv2.CascadeClassifier(cascade_path)
            if self.plate_detector.empty():
                raise ValueError(f"Failed to load cascade classifier from {cascade_path}")
            logging.info("Cascade classifier loaded successfully")
        except Exception as e:
            logging.error(f"Error loading cascade classifier: {e}")
            raise
        
        # Configure Tesseract OCR
        pytesseract.pytesseract.tesseract_cmd = r"/usr/bin/tesseract"
        
        # Initialize Raspberry Pi Camera
        try:
            self.picam2 = Picamera2()
            self.picam2.configure(
                self.picam2.create_preview_configuration(
                    main={"format": 'XRGB8888', "size": (640, 480)}
                )
            )
            self.picam2.start()
            logging.info("Camera initialized successfully")
        except Exception as e:
            logging.error(f"Error initializing camera: {e}")
            raise
    
    def normalize_plate_text(self, text):
        """
        Normalize OCR text by removing unwanted characters
        
        Args:
            text: Raw OCR text
            
        Returns:
            Normalized uppercase alphanumeric text
        """
        return ''.join(e for e in text if e.isalnum()).upper()
    
    def detect_plate_text(self, plate_region):
        """
        Perform OCR on license plate region
        
        Args:
            plate_region: Image region containing the plate
            
        Returns:
            Normalized plate text
        """
        try:
            # Perform OCR with specific configuration
            raw_text = pytesseract.image_to_string(plate_region, config='--psm 8')
            normalized_text = self.normalize_plate_text(raw_text)
            return normalized_text
        except Exception as e:
            logging.warning(f"OCR error: {e}")
            return ""
    
    def update_tracking(self, plate_text, current_time, writer):
        """
        Update plate tracking dictionary and store if threshold met
        
        Args:
            plate_text: Detected plate text
            current_time: Current timestamp
            writer: CSV writer object
        """
        if plate_text in self.detected_plates:
            # Update last seen timestamp
            self.detected_plates[plate_text]['last_seen'] = current_time
            
            # Check if plate has been detected for threshold duration
            time_diff = current_time - self.detected_plates[plate_text]['first_seen']
            
            if time_diff >= self.detection_threshold and not self.detected_plates[plate_text]['stored']:
                # Store the plate in CSV
                timestamp_str = current_time.strftime("%Y-%m-%d %H:%M:%S")
                writer.writerow([timestamp_str, timestamp_str, plate_text])
                self.detected_plates[plate_text]['stored'] = True
                logging.info(f"Plate stored: {plate_text} at {timestamp_str}")
        else:
            # Add new plate to tracking
            self.detected_plates[plate_text] = {
                'first_seen': current_time,
                'last_seen': current_time,
                'stored': False
            }
            logging.info(f"New plate detected: {plate_text}")
    
    def cleanup_old_entries(self, current_time):
        """
        Remove old entries from tracking dictionary
        
        Args:
            current_time: Current timestamp
        """
        for plate, info in list(self.detected_plates.items()):
            if current_time - info['last_seen'] > self.detection_threshold:
                del self.detected_plates[plate]
    
    def run(self):
        """Main detection loop"""
        logging.info("Starting license plate detection system...")
        
        try:
            with open(self.output_csv, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["created_at", "field1", "field2"])
                
                while True:
                    # Capture frame from camera
                    frame = self.picam2.capture_array()
                    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                    
                    # Detect license plates
                    plates = self.plate_detector.detectMultiScale(
                        gray_frame,
                        scaleFactor=1.2,
                        minNeighbors=5,
                        minSize=(25, 25)
                    )
                    
                    current_time = datetime.now()
                    
                    # Process each detected plate
                    for (x, y, w, h) in plates:
                        plate_region = frame[y:y+h, x:x+w]
                        plate_text = self.detect_plate_text(plate_region)
                        
                        # Draw rectangle and text on frame
                        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
                        cv2.putText(frame, plate_text, (x, y - 10),
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                        
                        self.counter += 1
                        
                        if plate_text:
                            self.update_tracking(plate_text, current_time, writer)
                    
                    # Cleanup old tracking entries
                    self.cleanup_old_entries(current_time)
                    
                    # Optional: Display frame (comment out for headless operation)
                    # cv2.imshow("License Plate Detection", frame)
                    
                    # Exit on 'q' key press
                    if cv2.waitKey(1) & 0xFF == ord('q'):
                        logging.info("Exit signal received")
                        break
                        
        except KeyboardInterrupt:
            logging.info("Detection stopped by user")
        except Exception as e:
            logging.error(f"Error in main loop: {e}")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Cleanup resources"""
        logging.info("Cleaning up resources...")
        cv2.destroyAllWindows()
        logging.info("System shutdown complete")


if __name__ == "__main__":
    detector = LicensePlateDetector()
    detector.run()