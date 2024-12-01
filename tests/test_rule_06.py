import unittest
from cloudscope_atlas.models.asset import Asset
from cloudscope_atlas.rules.rule_06 import Rule06
class TestRule06(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'mfa_enabled': False}); self.assertIsNotNone(Rule06().evaluate(asset))
