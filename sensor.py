import time
import csv
import datetime
import numpy as np
import pandas as pd
from config import Config

class SensorCollector:
	def __init__(self):
		self.config = Config()
        	self.data_file = self.config.get_root() / "data" / self.config.DATA_FILE
    
	def read_sensor(self):
        	now = datetime.datetime.now()
        	hour = now.hour
        
        	base_moisture = 50 + 15 * np.sin(2 * np.pi * (hour - 6) / 24)
        	moisture = base_moisture + np.random.normal(0, 3)
        
        	return {
			'timestamp': now,
            		'moisture': max(10, min(90, moisture)),
           		'temperature': 22 + np.random.uniform(-2, 2)
        	}
    
    	def collect(self, hours=48):
        
        	print(f"Begin Collecting {hours} Data...")
        
        	with open(self.data_file, 'w', newline='', encoding='utf-8') as f:
            		writer = csv.writer(f)
            		writer.writerow(['timestamp', 'moisture', 'temperature'])
        
        	samples = int(hours * 3600 / self.config.SAMPLING_INTERVAL)
        
        try:
            	for i in range(samples):
                	data = self.read_sensor()
                
                	with open(self.data_file, 'a', newline='', encoding='utf-8') as f:
                    		writer = csv.writer(f)
                    		writer.writerow([
                        		data['timestamp'].isoformat(),
                        		f"{data['moisture']:.1f}",
                        		f"{data['temperature']:.1f}"
                    		])
                
                	if i % 4 == 0:
                    		print(f"Sample {i+1}/{samples}: Moisture = {data['moisture']:.1f}%")
                
                	time.sleep(self.config.SAMPLING_INTERVAL)
                
        except KeyboardInterrupt:
            	print("\nBreak Collecting")
        
        print(f"Finish Collecting: {self.data_file}")
        return self.load_data()
    
    	def load_data(self):
        	if not self.data_file.exists():
            		return None
        	df = pd.read_csv(self.data_file)
        	df['timestamp'] = pd.to_datetime(df['timestamp'])
        	return df
