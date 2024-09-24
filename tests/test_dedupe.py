import unittest
from cloudscope_atlas.engine.dedupe import deduplicate
from cloudscope_atlas.models.finding import Finding
class TestDedupe(unittest.TestCase):
    def test_duplicate_rule_asset(self):
        f=Finding("R","low","t","d","a","a","e","r"); self.assertEqual(len(deduplicate([f,f])),1)
