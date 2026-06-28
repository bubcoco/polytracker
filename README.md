# PolyTracker: Automated Arbitrage & Whale Tracker

A high-performance hybrid architecture for Algorithmic Trading and Market Analysis on Polymarket.

## Microservice Folder Structure

The project is split into two specialized microservices to utilize the best language for each job:

```
PolyTracker/
│
├── go-engine/                  # (Golang) Data Ingestion & Pipeline
│   ├── ingestion/              # Polls Polymarket API, pushes to Kafka
│   ├── processing/             # Consumes Kafka, sanitizes data
│   ├── sink/                   # Routes clean data to DB or another Topic
│   └── main.go                 # Go Engine Entrypoint
│
├── python-brain/               # (Python) Quantitative Analysis & ML
│   ├── arbitrage/              # Statistical Arbitrage Z-Score Models
│   ├── ml_whale/               # DBSCAN Clustering for Whale Detection
│   ├── kafka_consumer.py       # Reads stream from Go Engine
│   └── main.py                 # Python Brain Entrypoint
│
└── docker-compose.yml          # Kafka & Zookeeper Cluster
```

## Why this Architecture?

- **Go Engine (`go-engine`)**: Golang is used for the data ingestion layer because of its unmatched concurrency (Goroutines) and low latency. It can handle hundreds of websocket streams or HTTP polling loops with virtually zero memory overhead. It ensures the raw data hits Kafka instantly.
- **Python Brain (`python-brain`)**: Python is used for the analysis layer because of its elite Data Science ecosystem (`scikit-learn`, `numpy`, `pandas`). Writing complex DBSCAN clustering algorithms or vector-based math is significantly easier and more standard in Python.

## Setup Instructions

1. **Start Kafka Platform**
   ```bash
   docker-compose up -d
   ```

2. **Run the Go Engine (Data Pipeline)**
   *Requires Go installed*
   ```bash
   cd go-engine
   go run main.go
   ```

3. **Run the Python Brain (Analytics)**
   ```bash
   cd python-brain
   # Ensure polyenv is activated!
   pip install -r requirements.txt
   python main.py
   ```
