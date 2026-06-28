import numpy as np

class StatArbModel:
    def __init__(self):
        # We can store historical prices or z-scores here
        self.market_history = {}

    def analyze_mispricing(self, market_data):
        """
        Analyze mispricing using Statistical Arbitrage strategies.
        For example, mean reversion on implied probabilities.
        """
        market_id = market_data['market_id']
        price = market_data['price']
        
        if market_id not in self.market_history:
            self.market_history[market_id] = []
            
        self.market_history[market_id].append(price)
        
        # Keep window size limited
        if len(self.market_history[market_id]) > 50:
            self.market_history[market_id].pop(0)
            
        history = self.market_history[market_id]
        
        if len(history) >= 10:
            mean = np.mean(history)
            std = np.std(history)
            
            # Prevent division by zero
            if std > 0:
                z_score = (price - mean) / std
                
                # Signal if z-score is highly unusual
                if z_score > 2.0:
                    return {"market_id": market_id, "signal": "SELL", "z_score": z_score, "price": price}
                elif z_score < -2.0:
                    return {"market_id": market_id, "signal": "BUY", "z_score": z_score, "price": price}
        
        return None
