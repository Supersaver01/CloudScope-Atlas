import unittest
from cloudscope_atlas.engine.orchestrator import Scanner
from cloudscope_atlas.reports.html_report import render_html
class TestReports(unittest.TestCase):
    def test_html_output(self): self.assertIn("Security Assessment", render_html(Scanner().scan([])))
