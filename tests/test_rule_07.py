import unittest
from cloudscope_atlas.models.asset import Asset
from cloudscope_atlas.rules.rule_07 import Rule07
class TestRule07(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'wildcard_permissions': True}); self.assertIsNotNone(Rule07().evaluate(asset))
