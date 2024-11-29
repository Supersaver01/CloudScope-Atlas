from cloudscope_atlas.models.asset import Asset
from cloudscope_atlas.models.scan import ScanResult
from cloudscope_atlas.engine.evaluator import Evaluator
from cloudscope_atlas.engine.normalizer import normalize_inventory
from cloudscope_atlas.engine.dedupe import deduplicate

class Scanner:
    def __init__(self, evaluator=None): self.evaluator = evaluator or Evaluator()
    def scan(self, raw_assets):
        normalized = normalize_inventory(raw_assets)
        assets = [Asset.from_dict(item) for item in normalized]
        findings = []
        for asset in assets: findings.extend(self.evaluator.evaluate(asset))
        return ScanResult(scanned_assets=len(assets), findings=deduplicate(findings))
