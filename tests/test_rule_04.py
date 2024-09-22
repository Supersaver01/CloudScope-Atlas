import unittest
from cloudscope_atlas.models.asset import Asset
from cloudscope_atlas.rules.rule_04 import Rule04
class TestRule04(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'backup_enabled': False}); self.assertIsNotNone(Rule04().evaluate(asset))
