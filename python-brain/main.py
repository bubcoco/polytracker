import threading
import time
import random
from kafka_consumer import PolymarketConsumer
from arbitrage.stat_arb import StatArbModel
from ml_whale.whale_clustering import WhaleTracker

def process_event(event_data, arb_model, whale_tracker):
    # In a full production setup, 'event_data' would be the cleansed data 
    # produced by the Go Engine. For now, we assume it's the structure from API.
    
    title = event_data.get('title', 'Unknown Event')
    print(f"\n[+] Analyzing Event: {title}")

    markets = event_data.get('markets', [])
    for market in markets:
        # Standardize for the Arbitrage Model
        market_info = {
            'market_id': market.get('id'),
            'question': market.get('question'),
            'price': float(market.get('price', 0)),
            'volume': float(market.get('volume', 0))
        }

        # 1. Check for Arbitrage / Mispricing
        signal = arb_model.analyze_mispricing(market_info)
        if signal:
            print(f"    -> [ARB SIGNAL] Market {signal['market_id']} | Type: {signal['signal']} | Z-Score: {signal['z_score']:.2f} | Price: {signal['price']}")
        
        # 2. Simulate Whale Tracking
        # Simulating random users for demonstration
        mock_user = f"user_{random.randint(1, 100)}"
        whale_tracker.add_transaction(mock_user, market_info['volume'])
    
    # 3. Detect Whales
    whales = whale_tracker.detect_whales()
    if whales:
        print(f"    -> [WHALE ALERT] Suspected Manipulators/Whales detected: {whales[:5]}...")

def run_brain():
    arb_model = StatArbModel()
    whale_tracker = WhaleTracker()
    
    # Listens to the Kafka topic populated by the Go Engine
    consumer = PolymarketConsumer(topic='polymarket_raw_events_go')
    
    print("Starting Python Brain (Arbitrage & ML Engine)...")
    consumer.consume_events(lambda data: process_event(data, arb_model, whale_tracker))

if __name__ == "__main__":
    run_brain()
