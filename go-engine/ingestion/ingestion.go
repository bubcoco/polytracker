package ingestion

import (
	"encoding/json"
	"fmt"
	"io/ioutil"
	"net/http"
	"time"

	"github.com/confluentinc/confluent-kafka-go/kafka"
)

const polyMarketURL = "https://gamma-api.polymarket.com/events?active=true&limit=10"
const topic = "polymarket_raw_events_go"

func StartIngestion(broker string) {
	p, err := kafka.NewProducer(&kafka.ConfigMap{"bootstrap.servers": broker})
	if err != nil {
		panic(err)
	}
	defer p.Close()

	fmt.Println("Starting Go Ingestion Layer (Fetching from API and publishing to Kafka)...")

	// Delivery report handler for produced messages
	go func() {
		for e := range p.Events() {
			switch ev := e.(type) {
			case *kafka.Message:
				if ev.TopicPartition.Error != nil {
					fmt.Printf("Delivery failed: %v\n", ev.TopicPartition)
				}
			}
		}
	}()

	for {
		resp, err := http.Get(polyMarketURL)
		if err != nil {
			fmt.Println("Error fetching data:", err)
			time.Sleep(10 * time.Second)
			continue
		}

		body, err := ioutil.ReadAll(resp.Body)
		resp.Body.Close()

		if err != nil {
			fmt.Println("Error reading response:", err)
			continue
		}

		// The API returns an array of events
		var events []map[string]interface{}
		json.Unmarshal(body, &events)

		for _, event := range events {
			eventJSON, _ := json.Marshal(event)
			p.Produce(&kafka.Message{
				TopicPartition: kafka.TopicPartition{Topic: &topic, Partition: kafka.PartitionAny},
				Value:          eventJSON,
			}, nil)
		}

		time.Sleep(10 * time.Second)
	}
}
