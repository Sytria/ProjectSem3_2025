import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from config import Config

class DataProcessor:
    	def __init__(self):
        	self.config = Config()
        	self.data = None
        	self.scaler = MinMaxScaler()
    
    	def load_and_process(self):
      
        	data_file = self.config.get_root() / "data" / self.config.DATA_FILE
        
        	if not data_file.exists():
            		print("Data File not Exists")
            		return None
        
        	self.data = pd.read_csv(data_file)
        	self.data['timestamp'] = pd.to_datetime(self.data['timestamp'])
        
        	self.data['moisture_smooth'] = self.data['moisture'].rolling(
        	    	window=self.config.MOVING_WINDOW, center=True
        	).mean()
        
        	self.data[['moisture_norm', 'temp_norm']] = self.scaler.fit_transform(
            		self.data[['moisture_smooth', 'temperature']]
        	)
        
        	print(f"Data Finish Loading: {len(self.data)} records")
        	return self.data
    
    1	def plot_data(self):
        	
        	fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6))
        
        	ax1.plot(self.data['timestamp'], self.data['moisture'], 'b-', alpha=0.5, label='origin')
        	ax1.plot(self.data['timestamp'], self.data['moisture_smooth'], 'r-', label='smooth')
        	ax1.set_title('The Change of Moisture')
        	ax1.set_ylabel('Moisture (%)')
        	ax1.legend()
        	ax1.grid(True, alpha=0.3)
        
        	ax2.plot(self.data['timestamp'], self.data['temperature'], 'g-')
        	ax2.set_title('The Change of Temperature')
        	ax2.set_ylabel('Temperature (°C)')
        	ax2.grid(True, alpha=0.3)
        
        	plt.tight_layout()
        	plot_path = self.config.get_root() / "plots" / "data_plot.png"
        	plt.savefig(plot_path, dpi=120)
        	plt.close()
        	print(f"Save: {plot_path}")
    
    	def prepare_sequences(self):
        	
        	values = self.data['moisture_norm'].values
        
        	x, y = [], []
        	for i in range(len(values) - self.config.LOOKBACK - self.config.FORECAST):
        	    	x.append(values[i:i + self.config.LOOKBACK])
            		y.append(values[i + self.config.LOOKBACK:i + self.config.LOOKBACK + self.config.FORECAST])
        
        	return np.array(x), np.array(y)
