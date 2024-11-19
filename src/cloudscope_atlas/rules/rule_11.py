from cloudscope_atlas.rules.base import BaseRule


class Rule11(BaseRule):
    rule_id = "CLOUDSCOPE_ATLAS-011"
    title = 'Review Owner control'
    severity = 'low'
    field = 'owner'
    operator = 'missing'
    expected = None
    description = 'Detects risky value for owner'
    remediation = 'Assign a responsible technical owner and escalation contact.'
