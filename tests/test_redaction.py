import unittest
from cloudscope_atlas.utils.redaction import redact_secrets
class TestRedaction(unittest.TestCase):
    def test_secret(self): self.assertIn("[REDACTED]", redact_secrets("api_key=abc123"))
