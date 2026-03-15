import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from datetime import datetime, timedelta

class SalesAI:
    @staticmethod
    def predict_next_day_sales(historical_data):
        """
        historical_data: List of dicts [{'date': '2026-03-01', 'sales': 10}, ...]
        """
        df = pd.DataFrame(historical_data)
        df['date'] = pd.to_datetime(df['date'])
        df['day_index'] = np.arange(len(df)) # দিনগুলোকে ক্রমানুসারে ইনডেক্স করা
        
        # Features (X) and Target (y)
        X = df[['day_index']]
        y = df['sales']
        
        # Train Model
        model = LinearRegression()
        model.fit(X, y)
        
        # Predict for the next day
        next_day_index = np.array([[len(df)]])
        prediction = model.predict(next_day_index)
        
        return max(0, round(prediction[0], 2)) # নেগেটিভ সেলস এড়াতে max(0, ...)