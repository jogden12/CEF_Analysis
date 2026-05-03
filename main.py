from src.models import CEFFund, CEFPortfolio
from src.data_manager import CEFDataManager
from src.analyzer import CEFAnalyzer

def main():
    # Initialize components
    data_manager = CEFDataManager()
    analyzer = CEFAnalyzer()
    portfolio = CEFPortfolio()
    
    # Your list of fund tickers
    fund_tickers = ['AGD', 'ASGI', 'BDJ', 'BOE', 'BUI', 'CGO', 'CII', 'CSQ', 'ETJ', 
                    'ETV', 'ETY', 'FFA', 'GAB', 'GGZ', 'GRX', 'HEQ', 'HQH', 'HTD', 
                    'IGR', 'IHD', 'JRI', 'JRS', 'NIE', 'NMAI', 'PGZ', 'QQQX', 'RQI', 
                    'SCD', 'SPE', 'THW', 'USA', 'UTG']
    
    # Process each fund
    for ticker in fund_tickers:
        print(f"Processing {ticker}...")
        
        # Create fund object
        fund = CEFFund(ticker)
        
        # Get data
        fund.data = data_manager.fetch_fund_data(ticker)
        if fund.data is None:
            print(f"Could not fetch data for {ticker}")
            continue
            
        # Calculate metrics
        fund.calculate_basic_metrics()
        analyzer.analyze_fund(fund)
        portfolio.add_fund(fund)
    
    # Calculate portfolio metrics
    portfolio.calculate_portfolio_metrics()
    
    # Print results
    print("\nPortfolio Analysis Results:")
    print("-" * 30)
    for metric, value in portfolio.portfolio_metrics.items():
        if isinstance(value, float):
            print(f"{metric}: {value:.2f}")
        else:
            print(f"{metric}: {value}")
    
    print("\nIndividual Fund Results:")
    print("-" * 30)
    for ticker, fund in portfolio.funds.items():
        print(f"\n{ticker}:")
        for metric, value in fund.metrics.items():
            if isinstance(value, float):
                print(f"{metric}: {value:.2f}")
            else:
                print(f"{metric}: {value}")

if __name__ == "__main__":
    main()