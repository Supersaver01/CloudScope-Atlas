import unittest
from cloudscope_atlas.models.asset import Asset
from cloudscope_atlas.rules.rule_11 import Rule11
class TestRule11(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{}); self.assertIsNotNone(Rule11().evaluate(asset))
