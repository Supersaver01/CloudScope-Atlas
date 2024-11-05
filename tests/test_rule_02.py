import unittest
from cloudscope_atlas.models.asset import Asset
from cloudscope_atlas.rules.rule_02 import Rule02
class TestRule02(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'encryption_enabled': False}); self.assertIsNotNone(Rule02().evaluate(asset))
