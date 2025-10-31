class DAGNode:
    """Represents a node in a Directed Acyclic Graph (DAG) for Aether workflows."""
    def __init__(self, node_id, data=None):
        self.node_id = node_id
        self.data = data
        self.children = []

    def add_child(self, child_node):
        if child_node not in self.children:
            self.children.append(child_node)

    def __repr__(self):
        return f"DAGNode(id={self.node_id}, children={[c.node_id for c in self.children]})"
