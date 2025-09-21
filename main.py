from AlgorithmImports import *

class MESESTradingStrategy(QCAlgorithm):
    """
    Trading strategy for MES and ES futures using technical indicators
    This strategy uses RSI, SMA, and EMA to generate buy/sell signals
    """
    
    def Initialize(self):
        """Initialize the algorithm"""
        # Set the cash and start date for backtesting
        self.SetCash(100000)  # Starting cash: $100,000
        self.SetStartDate(2024, 1, 1)  # Start date - one year backtest
        self.SetEndDate(2024, 12, 31)   # End date
        
        # Add MES and ES futures data
        self.mes_symbol = self.AddFuture(Futures.Indices.SP500EMini, Resolution.Daily).Symbol
        self.es_symbol = self.AddFuture(Futures.Indices.SP500, Resolution.Daily).Symbol
        
        # Set the primary symbol for trading (MES - Micro E-mini S&P 500)
        self.symbol = self.mes_symbol
        
        # Set benchmark to SPY for comparison
        self.SetBenchmark("SPY")
        
        # Initialize indicators
        self.rsi_period = 14
        self.sma_short_period = 20
        self.sma_long_period = 50
        self.ema_period = 12
        
        # Create technical indicators
        self.rsi = self.RSI(self.symbol, self.rsi_period, MovingAverageType.Wilders)
        self.sma_short = self.SMA(self.symbol, self.sma_short_period)
        self.sma_long = self.SMA(self.symbol, self.sma_long_period)
        self.ema = self.EMA(self.symbol, self.ema_period)
        
        # Strategy parameters
        self.rsi_oversold = 30
        self.rsi_overbought = 70
        
        # Track position status
        self.previous_rsi = None
        self.position_size = 0.8  # Use 80% of available cash for positions
        
        # Warm up period to ensure indicators are ready
        self.SetWarmUp(max(self.rsi_period, self.sma_long_period, self.ema_period))
        
        # Log initial setup
        self.Debug(f"Strategy initialized for MES/ES futures trading")
        
    def OnData(self, data):
        """Main trading logic executed on each data point"""
        
        # Skip if we're in warm-up period or indicators aren't ready
        if self.IsWarmingUp or not self.rsi.IsReady or not self.sma_long.IsReady:
            return
            
        # Skip if we don't have data for our symbol
        if self.symbol not in data:
            return
            
        # Get current indicator values
        current_rsi = self.rsi.Current.Value
        current_price = data[self.symbol].Close
        sma_short_value = self.sma_short.Current.Value
        sma_long_value = self.sma_long.Current.Value
        ema_value = self.ema.Current.Value
        
        # Calculate portfolio value for position sizing
        portfolio_value = self.Portfolio.TotalPortfolioValue
        
        # Generate trading signals
        buy_signal = self.GenerateBuySignal(current_rsi, current_price, sma_short_value, sma_long_value, ema_value)
        sell_signal = self.GenerateSellSignal(current_rsi, current_price, sma_short_value, sma_long_value, ema_value)
        
        # Execute trades based on signals
        if buy_signal and not self.Portfolio[self.symbol].Invested:
            # For futures, calculate contracts based on margin requirements
            # MES has lower margin requirements than ES
            contracts = 1  # Start with 1 contract for safety
            if contracts > 0:
                self.MarketOrder(self.symbol, contracts)
                self.Debug(f"BUY: {contracts} contracts at ${current_price:.2f} | RSI: {current_rsi:.2f}")
                
        elif sell_signal and self.Portfolio[self.symbol].Invested:
            # Close all positions
            self.Liquidate(self.symbol)
            self.Debug(f"SELL: All contracts at ${current_price:.2f} | RSI: {current_rsi:.2f}")
        
        # Store current RSI for next iteration
        self.previous_rsi = current_rsi
        
        # Log key metrics every 30 days
        if self.Time.day % 30 == 0:
            self.LogPortfolioStatus(current_price, current_rsi, sma_short_value, sma_long_value, ema_value)
    
    def GenerateBuySignal(self, rsi, price, sma_short, sma_long, ema):
        """Generate buy signal based on multiple technical indicators"""
        
        # RSI oversold condition
        rsi_buy = rsi < self.rsi_oversold
        
        # Price above short-term moving average (uptrend confirmation)
        price_above_sma_short = price > sma_short
        
        # Short MA above long MA (bullish trend)
        sma_bullish = sma_short > sma_long
        
        # Price above EMA (additional trend confirmation)
        price_above_ema = price > ema
        
        # RSI recovering from oversold (momentum shift)
        rsi_recovering = (self.previous_rsi is not None and 
                         self.previous_rsi < self.rsi_oversold and 
                         rsi > self.previous_rsi)
        
        # Combine signals - require RSI oversold AND at least 2 other bullish signals
        bullish_signals = sum([price_above_sma_short, sma_bullish, price_above_ema, rsi_recovering])
        
        return rsi_buy and bullish_signals >= 2
    
    def GenerateSellSignal(self, rsi, price, sma_short, sma_long, ema):
        """Generate sell signal based on multiple technical indicators"""
        
        # RSI overbought condition
        rsi_sell = rsi > self.rsi_overbought
        
        # Price below short-term moving average (downtrend indication)
        price_below_sma_short = price < sma_short
        
        # Short MA below long MA (bearish trend)
        sma_bearish = sma_short < sma_long
        
        # Price below EMA (trend weakening)
        price_below_ema = price < ema
        
        # RSI declining from overbought (momentum shift)
        rsi_declining = (self.previous_rsi is not None and 
                        self.previous_rsi > self.rsi_overbought and 
                        rsi < self.previous_rsi)
        
        # Combine signals - require RSI overbought AND at least 2 other bearish signals
        bearish_signals = sum([price_below_sma_short, sma_bearish, price_below_ema, rsi_declining])
        
        return rsi_sell and bearish_signals >= 2
    
    def LogPortfolioStatus(self, price, rsi, sma_short, sma_long, ema):
        """Log current portfolio and indicator status"""
        
        portfolio_value = self.Portfolio.TotalPortfolioValue
        contracts = self.Portfolio[self.symbol].Quantity
        cash = self.Portfolio.Cash
        
        self.Debug(f"Date: {self.Time} | Price: ${price:.2f} | Contracts: {contracts}")
        self.Debug(f"Portfolio Value: ${portfolio_value:.2f} | Cash: ${cash:.2f}")
        self.Debug(f"RSI: {rsi:.2f} | SMA20: ${sma_short:.2f} | SMA50: ${sma_long:.2f} | EMA12: ${ema:.2f}")
        self.Debug("=" * 60)
    
    def OnOrderEvent(self, orderEvent):
        """Handle order events for logging and debugging"""
        
        if orderEvent.Status == OrderStatus.Filled:
            self.Debug(f"Order {orderEvent.OrderId} filled: {orderEvent.FillQuantity} contracts at ${orderEvent.FillPrice:.2f}")
    
    def OnEndOfAlgorithm(self):
        """Called at the end of the algorithm for final reporting"""
        
        final_portfolio_value = self.Portfolio.TotalPortfolioValue
        total_return = (final_portfolio_value - 100000) / 100000 * 100
        
        self.Debug("=" * 60)
        self.Debug("BACKTEST RESULTS")
        self.Debug("=" * 60)
        self.Debug(f"Starting Capital: $100,000")
        self.Debug(f"Final Portfolio Value: ${final_portfolio_value:.2f}")
        self.Debug(f"Total Return: {total_return:.2f}%")
        self.Debug(f"MES Final Holdings: {self.Portfolio[self.symbol].Quantity} contracts")
        self.Debug("=" * 60)
