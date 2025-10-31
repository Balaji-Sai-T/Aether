import unittest
from aether.task_model import DAGTaskNode
from aether.task_registry import TaskRegistry
from aether.task_executor import LocalTaskExecutor

class TestLocalTaskExecutor(unittest.TestCase):
    def test_run_task(self):
        registry = TaskRegistry(storage_dir='test_outputs')
        node = DAGTaskNode('t1', [], {'command': 'echo test'}, {})
        executor = LocalTaskExecutor(registry)
        result_node = executor.run_task(node)
        self.assertEqual(result_node.status, 'completed')
        self.assertIn('test', result_node.output)

if __name__ == "__main__":
    unittest.main()
