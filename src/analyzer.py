# File: src/analyzer.py

import pandas as pd
import numpy as np
from datetime import datetime

class CEFAnalyzer:
    """Class for analyzing CEF data"""
    def __init__(self):
        self.analysis_results = {}
        
    def analyze_fund(self, fund):
        """Analyze individual fund metrics"""
        if fund.data is None or fund.data.empty:
            return
            
        try:
            self.analyze_price_trends(fund)
            self.analyze_distribution_stability(fund)
            self.analyze_nav_trends(fund)
            self.calculate_risk_metrics(fund)
        except Exception as e:
            print(f"Error analyzing {fund.ticker}: {str(e)}")
        
    def analyze_price_trends(self, fund):
        """Analyze price trends and returns"""
        try:
            price_data = fund.data['Price'].dropna()
            if len(price_data) > 1:
                fund.metrics.update({
                    'total_return': (price_data.iloc[-1] / price_data.iloc[0] - 1) * 100 \
                        if price_data.iloc[0] != 0 else 0,
                    'volatility': price_data.pct_change().std() * np.sqrt(252) * 100 \
                        if not price_data.empty else 0,
                    'max_drawdown': self.calculate_max_drawdown(price_data)
                })
        except Exception as e:
            print(f"Error in price trends for {fund.ticker}: {str(e)}")
        
    def analyze_distribution_stability(self, fund):
        """Analyze distribution stability"""
        try:
            dist_data = fund.data['Distribution'].dropna()
            if len(dist_data) > 1:
                fund.metrics.update({
                    'distribution_stability': 1 - dist_data.pct_change().std() \
                        if not dist_data.empty else 0,
                    'distribution_growth': (dist_data.iloc[-1] / dist_data.iloc[0] - 1) * 100 \
                        if dist_data.iloc[0] != 0 else 0
                })
        except Exception as e:
            print(f"Error in distribution analysis for {fund.ticker}: {str(e)}")
        
    def analyze_nav_trends(self, fund):
        """Analyze NAV trends"""
        try:
            nav_data = fund.data['NAV'].dropna()
            if len(nav_data) > 1:
                fund.metrics.update({
                    'nav_return': (nav_data.iloc[-1] / nav_data.iloc[0] - 1) * 100 \
                        if nav_data.iloc[0] != 0 else 0,
                    'average_premium': ((fund.data['Price'] / nav_data) - 1).mean() * 100 \
                        if not nav_data.empty else 0
                })
        except Exception as e:
            print(f"Error in NAV analysis for {fund.ticker}: {str(e)}")
        
    def calculate_risk_metrics(self, fund):
        """Calculate risk metrics"""
        try:
            price_data = fund.data['Price'].dropna()
            if len(price_data) > 1:
                fund.metrics.update({
                    'sharpe_ratio': self.calculate_sharpe_ratio(price_data),
                    'sortino_ratio': self.calculate_sortino_ratio(price_data)
                })
        except Exception as e:
            print(f"Error in risk metrics for {fund.ticker}: {str(e)}")
        
    @staticmethod
    def calculate_max_drawdown(prices):
        """Calculate maximum drawdown"""
        try:
            peak = prices.expanding(min_periods=1).max()
            drawdown = (prices - peak) / peak
            return drawdown.min() * 100
        except:
            return 0
        
    @staticmethod
    def calculate_sharpe_ratio(prices, risk_free_rate=0.03):
        """Calculate Sharpe ratio"""
        try:
            returns = prices.pct_change().dropna()
            if len(returns) > 1:
                excess_returns = returns - risk_free_rate/252
                return np.sqrt(252) * excess_returns.mean() / returns.std()
            return 0
        except:
            return 0
        
    @staticmethod
    def calculate_sortino_ratio(prices, risk_free_rate=0.03):
        """Calculate Sortino ratio"""
        try:
            returns = prices.pct_change().dropna()
            if len(returns) > 1:
                excess_returns = returns - risk_free_rate/252
                downside_returns = returns[returns < 0]
                if len(downside_returns) > 0:
                    return np.sqrt(252) * excess_returns.mean() / downside_returns.std()
            return 0
        except:
            return 0