"""
Smart Parking System - Cloud Upload Module
Uploads detected license plate data to ThingSpeak IoT platform
"""

import pandas as pd
import requests
import logging
import time
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('cloud_upload.log'),
        logging.StreamHandler()
    ]
)

class ThingSpeakUploader:
    """Class for uploading parking data to ThingSpeak"""
    
    def __init__(self, api_key, csv_file='../data/detected_plates.csv'):
        """
        Initialize ThingSpeak uploader
        
        Args:
            api_key: ThingSpeak Write API key
            csv_file: Path to CSV file containing plate data
        """
        self.api_key = api_key
        self.csv_file = csv_file
        self.thingspeak_url = 'https://api.thingspeak.com/update.json'
        self.upload_delay = 15  # ThingSpeak rate limit: 15 seconds between updates
        
    def validate_csv(self):
        """
        Validate that CSV file exists and has data
        
        Returns:
            bool: True if valid, False otherwise
        """
        csv_path = Path(self.csv_file)
        if not csv_path.exists():
            logging.error(f"CSV file not found: {self.csv_file}")
            return False
        
        try:
            data = pd.read_csv(self.csv_file)
            if data.empty:
                logging.warning("CSV file is empty")
                return False
            return True
        except Exception as e:
            logging.error(f"Error reading CSV: {e}")
            return False
    
    def upload_data(self):
        """Upload all data from CSV to ThingSpeak"""
        if not self.validate_csv():
            return
        
        try:
            # Read CSV file
            data = pd.read_csv(self.csv_file)
            logging.info(f"Loaded {len(data)} records from CSV")
            
            # Upload each row
            success_count = 0
            fail_count = 0
            
            for index, row in data.iterrows():
                try:
                    payload = {
                        'api_key': self.api_key,
                        'field1': row['field1'],  # Timestamp
                        'field2': row['field2'],  # License plate number
                        'created_at': row['created_at']  # Original timestamp
                    }
                    
                    # Make POST request
                    response = requests.post(self.thingspeak_url, params=payload, timeout=10)
                    
                    if response.status_code == 200:
                        success_count += 1
                        logging.info(f"[{index+1}/{len(data)}] Uploaded: {row['field2']} at {row['created_at']}")
                    else:
                        fail_count += 1
                        logging.error(f"[{index+1}/{len(data)}] Failed: {row['field2']} (Status: {response.status_code})")
                    
                    # Respect ThingSpeak rate limit
                    if index < len(data) - 1:
                        time.sleep(self.upload_delay)
                        
                except requests.exceptions.RequestException as e:
                    fail_count += 1
                    logging.error(f"Network error for row {index}: {e}")
                except Exception as e:
                    fail_count += 1
                    logging.error(f"Error processing row {index}: {e}")
            
            # Summary
            logging.info(f"\nUpload Summary:")
            logging.info(f"  Total records: {len(data)}")
            logging.info(f"  Successful: {success_count}")
            logging.info(f"  Failed: {fail_count}")
            
        except Exception as e:
            logging.error(f"Error during upload process: {e}")
    
    def upload_single_entry(self, timestamp, plate_number):
        """
        Upload a single entry to ThingSpeak
        
        Args:
            timestamp: Timestamp of detection
            plate_number: License plate number
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            payload = {
                'api_key': self.api_key,
                'field1': timestamp,
                'field2': plate_number,
                'created_at': timestamp
            }
            
            response = requests.post(self.thingspeak_url, params=payload, timeout=10)
            
            if response.status_code == 200:
                logging.info(f"Single entry uploaded: {plate_number} at {timestamp}")
                return True
            else:
                logging.error(f"Failed to upload: Status {response.status_code}")
                return False
                
        except Exception as e:
            logging.error(f"Error uploading single entry: {e}")
            return False


def main():
    """Main function to run the uploader"""
    # IMPORTANT: Replace with your actual ThingSpeak Write API Key
    API_KEY = 'VSCGY38F7DJUEQML'  # TODO: Move to environment variable or config file
    
    logging.info("Starting ThingSpeak upload process...")
    
    uploader = ThingSpeakUploader(api_key=API_KEY)
    uploader.upload_data()
    
    logging.info("Upload process complete")


if __name__ == "__main__":
    main()