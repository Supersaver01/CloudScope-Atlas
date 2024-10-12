import unittest
from cloudscope_atlas.models.asset import Asset
from cloudscope_atlas.rules.rule_03 import Rule03
class TestRule03(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'logging_enabled': False}); self.assertIsNotNone(Rule03().evaluate(asset))
