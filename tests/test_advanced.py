import unittest
from aether.advanced import AdvancedModule

class TestAdvancedModule(unittest.TestCase):
    def test_run(self):
        adv = AdvancedModule([1, 2, 3])
        result = adv.run()
        self.assertEqual(result, [2, 4, 6])

if __name__ == "__main__":
    unittest.main()
