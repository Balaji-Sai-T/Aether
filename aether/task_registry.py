import os
import json
from aether.task_model import DAGTaskNode

class TaskRegistry:
    def __init__(self, storage_dir='task_outputs'):
        self.storage_dir = storage_dir
        os.makedirs(self.storage_dir, exist_ok=True)
        self.status_map = {}

    def store_result(self, node: DAGTaskNode):
        self.status_map[node.node_id] = node.status
        output_path = os.path.join(self.storage_dir, f'{node.node_id}_output.json')
        with open(output_path, 'w') as f:
            f.write(node.to_json())

    def get_status(self, node_id):
        return self.status_map.get(node_id, 'unknown')

    def get_output(self, node_id):
        output_path = os.path.join(self.storage_dir, f'{node_id}_output.json')
        if os.path.exists(output_path):
            with open(output_path, 'r') as f:
                return json.load(f)
        return None
