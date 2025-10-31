# Aether Architecture Diagram

![Architecture Diagram](architecture_diagram.png)

## Structure
- `/core`: Go engine (`main.go`, `engine.go`, `Dockerfile`)
- `/agent`: Node agent (`index.js`, `agent.js`, `Dockerfile`)
- `/scheduler`: Decentralized job orchestration (`main.py`, `scheduler.py`, `Dockerfile`)
- `/sdk/python`: Python client SDK (`client.py`)
- `/cli`: CLI for job control (`main.py`)

## Protocols & Algorithms
- [SWIM Gossip Protocol](swim_gossip.md)
- [CRDT Basics](crdt_basics.md)
- [Work-Stealing Schedulers](work_stealing.md)

## Local Development
Services are containerized using Docker Compose:
- `docker-compose.yml` defines three containers: core, agent, scheduler

## Bootstrap
See `cluster_bootstrap.py` for static node bootstrap example.

See README for more details.