from config import Config
from sensor import SensorCollector
from processor import DataProcessor
from model import Predictor
from report import Reporter

def main():
    
    	print("=" * 40)
    	print("Plant Moisture Monitering System")
    	print("=" * 40)
    
    	Config.setup_dirs()
    
    	while True:
        	print("\nPlease Choose Operation:")
        	print("1. Data Collection")
        	print("2. Data Processing & Visualization")
        	print("3. Train Models")
        	print("4. Generate Report")
        	print("5. Exit")
        	
        	choice = input("Enter choice (1-5): ").strip()
        
        	if choice == '1':
            		collector = SensorCollector()
            
            		try:
                		hours = int(input("Collection Hours (default 48): ") or "48")
            		except:
                		hours = 48
            
            		collector.collect(hours)
            
        	elif choice == '2':
            		processor = DataProcessor()
            		data = processor.load_and_process()
            
            		if data is not None:
                		processor.plot_data()
                
                
                		stats = {
                    			'count': len(data),
                    			'mean_moisture': data['moisture'].mean(),
                    			'mean_temp': data['temperature'].mean()
                		}
                		print(f"Average Moisture: {stats['mean_moisture']:.1f}%")
                		print(f"Average Temperature: {stats['mean_temp']:.1f}°C")
        
        	elif choice == '3':
            		processor = DataProcessor()
            		processor.load_and_process()
            		x, y = processor.prepare_sequences()
            
            		if len(x) > 0:
                		predictor = Predictor()
                		linear_mse = predictor.train_linear(X, y)
                		lstm_loss = predictor.train_lstm(X, y)
                
                		print(f"\nFinish Choice!")
                		print(f"Linear MSE: {linear_mse:.6f}")
                		print(f"LSTM Loss: {lstm_loss:.6f}")
        
        	elif choice == '4':
           		reporter = Reporter()
            		reporter.generate_report()
        
        	elif choice == '5':
            		print("Exiting System")
            		break
        
        	else:
            		print("Unvalid choice")
        
        	input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
