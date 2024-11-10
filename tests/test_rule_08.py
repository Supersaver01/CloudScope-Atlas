import unittest
from cloudscope_atlas.models.asset import Asset
from cloudscope_atlas.rules.rule_08 import Rule08
class TestRule08(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'tls_min_version': 0.19999999999999996}); self.assertIsNotNone(Rule08().evaluate(asset))
