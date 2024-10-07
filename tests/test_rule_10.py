import unittest
from cloudscope_atlas.models.asset import Asset
from cloudscope_atlas.rules.rule_10 import Rule10
class TestRule10(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'region_allowed': False}); self.assertIsNotNone(Rule10().evaluate(asset))
