import unittest
from aether.dag_executor import DAGExecutor
from aether.task_model import DAGTaskNode
import json

class TestDAGExecutor(unittest.TestCase):
    def test_execute_dag(self):
        dag_json = json.dumps([
            {
                "id": "task1",
                "dependencies": [],
                "payload": {"command": "echo Task1"},
                "resources": {}
            },
            {
                "id": "task2",
                "dependencies": ["task1"],
                "payload": {"command": "echo Task2"},
                "resources": {}
            }
        ])
        executor = DAGExecutor()
        executor.execute_dag(dag_json)
        # No assertion, just check for errors

if __name__ == "__main__":
    unittest.main()
