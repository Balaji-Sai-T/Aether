import unittest
from aether.dag import DAGNode

class TestDAGNode(unittest.TestCase):
    def test_add_child(self):
        a = DAGNode("A")
        b = DAGNode("B")
        a.add_child(b)
        self.assertIn(b, a.children)
        self.assertEqual(a.children[0].node_id, "B")

    def test_repr(self):
        a = DAGNode("A")
        b = DAGNode("B")
        a.add_child(b)
        self.assertIn("B", repr(a))

if __name__ == "__main__":
    unittest.main()
