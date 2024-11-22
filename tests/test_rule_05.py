import unittest
from cloudscope_atlas.models.asset import Asset
from cloudscope_atlas.rules.rule_05 import Rule05
class TestRule05(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'exposure': 'internet'}); self.assertIsNotNone(Rule05().evaluate(asset))
