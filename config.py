import os
import sys
from pathlib import Path

class ProjectConfig:
	PROJECT_NAME = "Raspberry Pi Plant Moisture Sensor Prediction"
	VERSION = "1.0.0"

	SENSOR_CHANNEL = 0
	SAMPLE_INTERVAL = 1800

	MOVING_AVERAGE_WINDOWS = 5
	NORMALIZATION_RANGE = (0，1)

	LOOKBACK_WINDOW = 24   
	FORECAST_HORIZON = 12
	TRAIN_TEST_SPLIT = 0.8
	
	LSTM_UNITS = [64, 32]
	EPOCHS = 50
	BATCH_SIZE = 32

	def get_project_root():
	        return Path.home() / "ProjectSem3_2025"
	
	def setup_directories():
		directories = [
			'data', 'models', 'plots', 'reports'
		]

	for dir_name in directions:
		dir_path = ProjectConfig.get_project_root() / dir.name
		dir_path.mldir(parents = True, exit_ok = Ture)

