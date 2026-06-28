package main

import (
	"fmt"
	"polytracker_go/ingestion"
	"polytracker_go/processing"
	"time"
)

const broker = "localhost:9092"

func main() {
	fmt.Println("Initializing Go Pipeline (Ingestion -> Processing -> Sink)")

	// Run Ingestion layer in a goroutine (background)
	go ingestion.StartIngestion(broker)

	// Run Processing layer in a goroutine
	go processing.StartProcessing(broker)

	// Keep main thread alive
	for {
		time.Sleep(1 * time.Second)
	}
}
