from cloudscope_atlas.rules.base import BaseRule


class Rule05(BaseRule):
    rule_id = "CLOUDSCOPE_ATLAS-005"
    title = 'Review Exposure control'
    severity = 'high'
    field = 'exposure'
    operator = 'eq'
    expected = 'internet'
    description = 'Detects risky value for exposure'
    remediation = 'Limit network exposure to approved entry points.'
