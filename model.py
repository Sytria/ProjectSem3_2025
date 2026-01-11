import numpy as np
import joblib
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from config import Config

class Predictor:
    	def __init__(self):

        	self.config = Config()
        	self.linear_model = None
        	self.lstm_model = None
    
    	def train_linear(self, X, y):

        	print("Train Linear...")
        
        	y_single = y[:, 0]
        	split = int(len(X) * self.config.TRAIN_RATIO)
        
        	X_train, X_test = X[:split], X[split:]
        	y_train, y_test = y_single[:split], y_single[split:]
        
        	X_train_flat = X_train.reshape(X_train.shape[0], -1)
        	X_test_flat = X_test.reshape(X_test.shape[0], -1)
        
        	self.linear_model = LinearRegression()
        	self.linear_model.fit(X_train_flat, y_train)
        
        	y_pred = self.linear_model.predict(X_test_flat)
        	mse = mean_squared_error(y_test, y_pred)
        	
        	print(f"MSE: {mse:.6f}")
        
        	model_path = self.config.get_root() / "models" / "linear.pkl"
        	joblib.dump(self.linear_model, model_path)
        
        	return mse
    
    	def train_lstm(self, X, y):

        	print("Train LSTM...")
        
        	X_reshaped = X.reshape(X.shape[0], X.shape[1], 1)
        	split = int(len(X) * self.config.TRAIN_RATIO)
        	
        	X_train, X_test = X_reshaped[:split], X_reshaped[split:]
        	y_train, y_test = y[:split], y[split:]
        
        	self.lstm_model = Sequential([
            		LSTM(self.config.LSTM_UNITS, return_sequences=False, input_shape=(self.config.LOOKBACK, 1)),
            		Dropout(0.2),
            		Dense(self.config.FORECAST)
        	])
        
        	self.lstm_model.compile(optimizer='adam', loss='mse')
        
        	self.lstm_model.fit(
        	    	X_train, y_train,
            		epochs=self.config.EPOCHS,
            		batch_size=32,
            		validation_split=0.2,
            		verbose=1
        	)
        
        	test_loss = self.lstm_model.evaluate(X_test, y_test, verbose=0)
        	print(f"LSTM Test_Loss: {test_loss:.6f}")
        
        	model_path = self.config.get_root() / "models" / "lstm.h5"
        	self.lstm_model.save(model_path)
        
        	return test_loss
    
    	def predict(self, recent_data, model_type='lstm'):

        	if model_type == 'linear' and self.linear_model:
        	    	pred = self.linear_model.predict([recent_data.flatten()])
            		return pred[0]
        	elif model_type == 'lstm' and self.lstm_model:
            		pred = self.lstm_model.predict(recent_data.reshape(1, self.config.LOOKBACK, 1))
            		return pred[0][0]
        	return None
