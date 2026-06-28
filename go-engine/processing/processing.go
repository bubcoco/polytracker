package processing

import (
	"encoding/json"
	"fmt"
	"github.com/confluentinc/confluent-kafka-go/kafka"
	"polytracker_go/sink"
)

const inputTopic = "polymarket_raw_events_go"

func StartProcessing(broker string) {
	c, err := kafka.NewConsumer(&kafka.ConfigMap{
		"bootstrap.servers": broker,
		"group.id":          "polytracker_go_group",
		"auto.offset.reset": "earliest",
	})
	if err != nil {
		panic(err)
	}
	defer c.Close()

	c.SubscribeTopics([]string{inputTopic}, nil)
	fmt.Println("Starting Go Processing Layer (Consuming, cleansing, and forwarding to Sink)...")

	for {
		msg, err := c.ReadMessage(-1)
		if err == nil {
			var rawEvent map[string]interface{}
			if err := json.Unmarshal(msg.Value, &rawEvent); err == nil {
				// 1. Cleansing Logic here
				// Extract fields, handle types
				title, _ := rawEvent["title"].(string)
				id, _ := rawEvent["id"].(string)

				cleanedData := map[string]interface{}{
					"event_id": id,
					"title":    title,
					// Parse more fields as needed...
				}

				// 2. Forward to Sink Layer
				sink.WriteToSink(cleanedData)
			}
		} else {
			fmt.Printf("Consumer error: %v (%v)\n", err, msg)
		}
	}
}
