# File: src/data_manager.py

import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta

class CEFDataManager:
    """Class for managing CEF data collection and storage"""
    def __init__(self):
        self.data_cache = {}
        
    def fetch_fund_data(self, ticker, start_date=None, end_date=None):
        """Fetch fund data from Yahoo Finance"""
        if start_date is None:
            start_date = datetime.now() - timedelta(days=365)
        if end_date is None:
            end_date = datetime.now()
            
        try:
            fund = yf.Ticker(ticker)
            hist_data = fund.history(start=start_date, end=end_date)
            info = fund.info
            
            # Combine historical and current data
            data = pd.DataFrame({
                'Date': hist_data.index,
                'Price': hist_data['Close'],
                'NAV': hist_data.get('NAV', None),
                'Distribution': info.get('yield', 0) / 12,  # Monthly distribution
                'Leverage_Ratio': info.get('leverageRatio', 0),
                'Return_Of_Capital': 0,  # Need to get from fund documents
                'Coverage_Ratio': 1.0,  # Need to calculate from financial statements
            })
            
            self.data_cache[ticker] = data
            return data
            
        except Exception as e:
            print(f"Error fetching data for {ticker}: {str(e)}")
            return None
            
    def load_from_csv(self, file_path):
        """Load fund data from CSV file"""
        try:
            data = pd.read_csv(file_path)
            ticker = file_path.split('/')[-1].split('_')[0]
            self.data_cache[ticker] = data
            return data
        except Exception as e:
            print(f"Error loading data from {file_path}: {str(e)}")
            return None
            
    def save_to_csv(self, ticker, file_path=None):
        """Save fund data to CSV"""
        if ticker not in self.data_cache:
            return False
            
        if file_path is None:
            file_path = f"data/{ticker}_data.csv"
            
        try:
            self.data_cache[ticker].to_csv(file_path, index=True)
            return True
        except Exception as e:
            print(f"Error saving data for {ticker}: {str(e)}")
            return False
    