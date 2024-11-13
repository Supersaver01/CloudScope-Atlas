import unittest
from cloudscope_atlas.api.routes import health
class TestAPI(unittest.TestCase):
    def test_health(self): self.assertEqual(health()["status"], "ok")
