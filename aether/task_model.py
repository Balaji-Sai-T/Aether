import json
from typing import List, Dict, Any

class DAGTaskNode:
    def __init__(self, node_id: str, dependencies: List[str], payload: Dict[str, Any], resources: Dict[str, Any]):
        self.node_id = node_id
        self.dependencies = dependencies
        self.payload = payload
        self.resources = resources
        self.status = 'pending'
        self.output: str = ''

    def to_json(self):
        return json.dumps({
            'id': self.node_id,
            'dependencies': self.dependencies,
            'payload': self.payload,
            'resources': self.resources,
            'status': self.status,
            'output': self.output
        })

    @staticmethod
    def from_json(data: str):
        obj = json.loads(data)
        node = DAGTaskNode(
            node_id=obj['id'],
            dependencies=obj['dependencies'],
            payload=obj['payload'],
            resources=obj['resources']
        )
        node.status = obj.get('status', 'pending')
        node.output = obj.get('output', None)
        return node
