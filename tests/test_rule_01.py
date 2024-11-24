import unittest
from cloudscope_atlas.models.asset import Asset
from cloudscope_atlas.rules.rule_01 import Rule01
class TestRule01(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'public_access': True}); self.assertIsNotNone(Rule01().evaluate(asset))
