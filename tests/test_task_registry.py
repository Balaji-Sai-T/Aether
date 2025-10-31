import unittest
from aether.task_model import DAGTaskNode
from aether.task_registry import TaskRegistry

class TestTaskRegistry(unittest.TestCase):
    def test_store_and_get(self):
        # type: () -> None
        registry = TaskRegistry(storage_dir='test_outputs')
        node = DAGTaskNode('t2', [], {'command': 'echo test2'}, {})
        node.status = 'completed'
        node.output = 'output2'
        registry.store_result(node)
        self.assertEqual(registry.get_status('t2'), 'completed')
    output: dict = registry.get_output('t2')  # type: ignore
    self.assertIsNotNone(output, 'Output file not found or empty')
    self.assertIsInstance(output, dict, 'Output is not a dictionary')
    self.assertIn('output', output, "Output dictionary does not contain 'output' key")
    self.assertEqual(output['output'], 'output2')

if __name__ == "__main__":
    unittest.main()
