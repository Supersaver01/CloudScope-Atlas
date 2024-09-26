import unittest
from cloudscope_atlas.models.asset import Asset
from cloudscope_atlas.rules.rule_12 import Rule12
class TestRule12(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'default_network': True}); self.assertIsNotNone(Rule12().evaluate(asset))
