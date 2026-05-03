import pandas as pd

# File: src/models.py

class CEFFund:
    """Base class for CEF fund data"""
    def __init__(self, ticker, name=None):
        self.ticker = ticker
        self.name = name or ticker
        self.data = None
        self.metrics = {}
        
    def calculate_basic_metrics(self):
        """Calculate basic fund metrics"""
        if self.data is None:
            return
            
        # Safe division function
        def safe_divide(a, b):
            try:
                if b == 0 or pd.isna(b):
                    return 0
                return a / b
            except:
                return 0
            
        # Get latest valid price
        latest_price = self.data['Price'].dropna().iloc[-1] if not self.data['Price'].empty else 0
        latest_dist = self.data['Distribution'].dropna().iloc[-1] if not self.data['Distribution'].empty else 0
        
        # Calculate ROC percentage safely
        roc_pct = 0
        if not self.data['Distribution'].empty:
            dist_sum = self.data['Distribution'].sum()
            if dist_sum > 0:
                roc_pct = safe_divide(self.data['Return_Of_Capital'].sum(), dist_sum) * 100
            
        self.metrics.update({
            'current_price': latest_price,
            'nav': self.data['NAV'].dropna().iloc[-1] if not self.data['NAV'].empty else 0,
            'distribution_rate': safe_divide(latest_dist * 12, latest_price) * 100 if latest_price > 0 else 0,
            'leverage_ratio': self.data['Leverage_Ratio'].dropna().iloc[-1] if not self.data['Leverage_Ratio'].empty else 0,
            'coverage_ratio': self.data['Coverage_Ratio'].dropna().iloc[-1] if not self.data['Coverage_Ratio'].empty else 0,
            'roc_percentage': roc_pct
        })

class CEFPortfolio:
    """Class for managing multiple CEF funds"""
    def __init__(self):
        self.funds = {}
        self.portfolio_metrics = {}
        
    def add_fund(self, fund):
        """Add a fund to the portfolio"""
        self.funds[fund.ticker] = fund
        
    def calculate_portfolio_metrics(self):
        """Calculate portfolio-level metrics"""
        if not self.funds:
            return
            
        total_value = sum(fund.metrics.get('current_price', 0) for fund in self.funds.values())
        num_funds = len(self.funds)
        
        self.portfolio_metrics = {
            'total_value': total_value,
            'average_distribution': sum(fund.metrics.get('distribution_rate', 0) 
                                     for fund in self.funds.values()) / num_funds,
            'average_leverage': sum(fund.metrics.get('leverage_ratio', 0) 
                                  for fund in self.funds.values()) / num_funds
        }