import subprocess
import json
from aether.task_model import DAGTaskNode

class LocalTaskExecutor:
    def __init__(self, registry):
        self.registry = registry

    def run_task(self, node: DAGTaskNode):
        # Example: run a shell command from payload
        cmd = node.payload.get('command')
        if cmd:
            try:
                result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
                node.status = 'completed' if result.returncode == 0 else 'failed'
                node.output = result.stdout
            except Exception as e:
                node.status = 'failed'
                node.output = str(e)
        # Example: run a Python function via gRPC (stub)
        # TODO: Implement gRPC Python function execution
        self.registry.store_result(node)
        return node
