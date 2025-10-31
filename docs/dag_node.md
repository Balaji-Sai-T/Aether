# DAGNode in Aether

## Purpose
Represents a node in a Directed Acyclic Graph (DAG) for workflow and data processing.

## Usage Example
See `main.py` for a demonstration of creating and linking DAG nodes.

## API
- `DAGNode(node_id, data=None)`: Create a node with an ID and optional data
- `add_child(child_node)`: Link another node as a child
- `__repr__`: String representation showing node ID and children
