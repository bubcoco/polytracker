import json
from confluent_kafka import Consumer, KafkaError

class PolymarketConsumer:
    def __init__(self, bootstrap_servers='localhost:9092', group_id='python_brain_group', topic='polymarket_raw_events_go'):
        self.c = Consumer({
            'bootstrap.servers': bootstrap_servers,
            'group.id': group_id,
            'auto.offset.reset': 'earliest'
        })
        self.c.subscribe([topic])

    def consume_events(self, process_callback):
        """Consumes events and passes them to a processing callback."""
        print(f"Starting Python Brain Kafka Consumer...")
        try:
            while True:
                msg = self.c.poll(1.0)

                if msg is None:
                    continue
                if msg.error():
                    if msg.error().code() == KafkaError._PARTITION_EOF:
                        continue
                    else:
                        print(f"Consumer error: {msg.error()}")
                        break

                raw_data = json.loads(msg.value().decode('utf-8'))
                process_callback(raw_data)
        except KeyboardInterrupt:
            pass
        finally:
            self.c.close()
