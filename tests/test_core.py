import unittest
from aether.core import AetherCore

class TestAetherCore(unittest.TestCase):
    def test_run(self):
        core = AetherCore({"test": True})
        try:
            core.run()
        except Exception as e:
            self.fail(f"AetherCore.run() raised {e}")

if __name__ == "__main__":
    unittest.main()
