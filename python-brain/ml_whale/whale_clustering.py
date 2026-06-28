import pandas as pd
from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler

class WhaleTracker:
    def __init__(self):
        # Transaction history: user_id, amount, size, frequency
        self.transactions = pd.DataFrame(columns=['user_id', 'volume', 'trade_count'])
        self.scaler = StandardScaler()
        # DBSCAN for clustering outliers (Whales/Manipulation)
        self.model = DBSCAN(eps=1.5, min_samples=3)

    def add_transaction(self, user_id, volume):
        """Update transaction history for a user."""
        if user_id in self.transactions['user_id'].values:
            idx = self.transactions.index[self.transactions['user_id'] == user_id][0]
            self.transactions.at[idx, 'volume'] += volume
            self.transactions.at[idx, 'trade_count'] += 1
        else:
            new_row = pd.DataFrame([{'user_id': user_id, 'volume': volume, 'trade_count': 1}])
            self.transactions = pd.concat([self.transactions, new_row], ignore_index=True)

    def detect_whales(self):
        """
        Cluster users to detect Whales and potential Market Manipulation.
        Returns a list of suspected whale/manipulator user IDs.
        """
        if len(self.transactions) < 5:
            return [] # Not enough data to cluster
            
        features = self.transactions[['volume', 'trade_count']].astype(float)
        scaled_features = self.scaler.fit_transform(features)
        
        clusters = self.model.fit_predict(scaled_features)
        
        # DBSCAN labels -1 as outliers (Whales or abnormal behavior)
        self.transactions['cluster'] = clusters
        whales = self.transactions[self.transactions['cluster'] == -1]
        
        return whales['user_id'].tolist()
