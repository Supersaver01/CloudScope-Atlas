import unittest
from cloudscope_atlas.engine.orchestrator import Scanner
class TestEndToEnd(unittest.TestCase):
    def test_sample_rule_detects(self):
        data=[{"id":"x","type":"demo","name":"demo","attributes":{'public_access': True}}]
        self.assertGreaterEqual(len(Scanner().scan(data).findings),1)
