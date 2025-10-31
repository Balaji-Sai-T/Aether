package main

import (
	"fmt"
	"math/rand"
	"net"
	"os"
	"sync"
	"time"
)

type NodeState string

const (
	Alive   NodeState = "alive"
	Suspect NodeState = "suspect"
	Dead    NodeState = "dead"
)

type Node struct {
	ID    string
	Addr  string
	State NodeState
	CPU   int
	Mem   int
	Tasks map[string]*Task // tasks owned by this node
}

type Task struct {
	ID     string
	Status string
	Owner  string
}

type Cluster struct {
	Nodes map[string]*Node
	Mutex sync.RWMutex
	Tasks map[string]*Task // CRDT-like shared map
}

func NewCluster() *Cluster {
	return &Cluster{Nodes: make(map[string]*Node), Tasks: make(map[string]*Task)}
}

func (c *Cluster) AddNode(id, addr string) {
	c.Mutex.Lock()
	defer c.Mutex.Unlock()
	c.Nodes[id] = &Node{ID: id, Addr: addr, State: Alive, CPU: rand.Intn(8) + 1, Mem: rand.Intn(32) + 1, Tasks: make(map[string]*Task)}
}

func (c *Cluster) RemoveNode(id string) {
	c.Mutex.Lock()
	defer c.Mutex.Unlock()
	delete(c.Nodes, id)
}

func (c *Cluster) MarkSuspect(id string) {
	c.Mutex.Lock()
	defer c.Mutex.Unlock()
	if node, ok := c.Nodes[id]; ok {
		node.State = Suspect
	}
}

func (c *Cluster) MarkDead(id string) {
	c.Mutex.Lock()
	defer c.Mutex.Unlock()
	if node, ok := c.Nodes[id]; ok {
		node.State = Dead
	}
}

func (c *Cluster) PrintState() {
	c.Mutex.RLock()
	defer c.Mutex.RUnlock()
	fmt.Println("Cluster State:")
	for _, node := range c.Nodes {
		fmt.Printf("Node %s (%s): %s | CPU: %d | Mem: %d | Tasks: %d\n", node.ID, node.Addr, node.State, node.CPU, node.Mem, len(node.Tasks))
	}
	fmt.Println("Tasks:")
	for _, task := range c.Tasks {
		fmt.Printf("Task %s: Owner=%s Status=%s\n", task.ID, task.Owner, task.Status)
	}
}

// Simulate periodic health pings and gossip
func (c *Cluster) GossipLoop(selfID string) {
	for {
		time.Sleep(time.Second * 2)
		c.PrintState()
		// Simulate random node failure
		if rand.Float32() < 0.1 {
			for id, node := range c.Nodes {
				if id != selfID && node.State == Alive {
					c.MarkSuspect(id)
					fmt.Printf("Node %s marked suspect\n", id)
					break
				}
			}
		}
		// Work-stealing: idle nodes pull unassigned tasks
		c.Mutex.Lock()
		for _, node := range c.Nodes {
			if node.ID == selfID && len(node.Tasks) == 0 {
				// Find unassigned tasks
				for _, task := range c.Tasks {
					if task.Owner == "" {
						task.Owner = selfID
						task.Status = "assigned"
						node.Tasks[task.ID] = task
						fmt.Printf("Node %s stole task %s\n", selfID, task.ID)
						break
					}
				}
			}
		}
		c.Mutex.Unlock()
		// Gossip resource offers
		for _, node := range c.Nodes {
			fmt.Printf("Node %s offers CPU=%d Mem=%d\n", node.ID, node.CPU, node.Mem)
		}
		// Fault recovery: re-queue tasks from dead nodes
		c.Mutex.Lock()
		for _, node := range c.Nodes {
			if node.State == Dead {
				for _, task := range node.Tasks {
					task.Owner = ""
					task.Status = "unassigned"
					fmt.Printf("Task %s re-queued due to node %s loss\n", task.ID, node.ID)
				}
				node.Tasks = make(map[string]*Task)
			}
		}
		c.Mutex.Unlock()
	}
}

func main() {
	id := os.Getenv("NODE_ID")
	addr := os.Getenv("NODE_ADDR")
	cluster := NewCluster()
	cluster.AddNode(id, addr)
	// Add static nodes for demo
	cluster.AddNode("node2", "127.0.0.1:9002")
	cluster.AddNode("node3", "127.0.0.1:9003")
	// Add demo tasks
	cluster.Tasks["taskA"] = &Task{ID: "taskA", Status: "unassigned", Owner: ""}
	cluster.Tasks["taskB"] = &Task{ID: "taskB", Status: "unassigned", Owner: ""}
	cluster.Tasks["taskC"] = &Task{ID: "taskC", Status: "unassigned", Owner: ""}
	go cluster.GossipLoop(id)
	// Listen for UDP pings (stub)
	ln, _ := net.ListenPacket("udp", addr)
	defer ln.Close()
	buf := make([]byte, 1024)
	for {
		n, _, _ := ln.ReadFrom(buf)
		fmt.Printf("Received UDP ping: %s\n", string(buf[:n]))
	}
}
