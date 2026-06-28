package sink

import (
	"fmt"
)

// WriteToSink acts as the final destination. In production, this would write to
// TimescaleDB, PostgreSQL, Redis, or another Kafka topic.
func WriteToSink(data map[string]interface{}) {
	fmt.Printf("[Sink Layer] Saved cleaned event: %s (ID: %s)\n", data["title"], data["event_id"])
}
