import unittest
from aether.task_model import DAGTaskNode

class TestDAGTaskNode(unittest.TestCase):
    def test_json_serialization(self):
        node = DAGTaskNode('n1', ['n0'], {'command': 'echo hi'}, {'cpu': 1})
        json_str = node.to_json()
        node2 = DAGTaskNode.from_json(json_str)
        self.assertEqual(node2.node_id, 'n1')
        self.assertEqual(node2.dependencies, ['n0'])
        self.assertEqual(node2.payload['command'], 'echo hi')
        self.assertEqual(node2.resources['cpu'], 1)

if __name__ == "__main__":
    unittest.main()
