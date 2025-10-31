# Example Workflows

## Sample DAG (JSON)
```
[
  {"id": "task1", "dependencies": [], "payload": {"command": "echo Task1"}, "resources": {"cpu": 1}},
  {"id": "task2", "dependencies": ["task1"], "payload": {"command": "echo Task2"}, "resources": {"cpu": 1}}
]
```

## Sample Cluster Config (YAML)
```
cluster:
  nodes:
    - id: node1
      addr: 127.0.0.1:9001
    - id: node2
      addr: 127.0.0.1:9002
    - id: node3
      addr: 127.0.0.1:9003
```
