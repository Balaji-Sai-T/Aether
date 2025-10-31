package main

import "fmt"

// Work-stealing scheduler stub
func WorkStealing(jobs []string, workers int) {
	fmt.Printf("Distributing %d jobs among %d workers\n", len(jobs), workers)
	// Simulate work stealing
	for i, job := range jobs {
		fmt.Printf("Worker %d processing job: %s\n", i%workers, job)
	}
}
