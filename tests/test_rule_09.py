import unittest
from cloudscope_atlas.models.asset import Asset
from cloudscope_atlas.rules.rule_09 import Rule09
class TestRule09(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'public_snapshot': True}); self.assertIsNotNone(Rule09().evaluate(asset))
