from cloudscope_atlas.engine.orchestrator import Scanner
from cloudscope_atlas.reports.json_report import render_json

def health(): return {"status": "ok"}
def scan(payload): return render_json(Scanner().scan(payload))
