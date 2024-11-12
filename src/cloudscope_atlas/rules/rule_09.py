from cloudscope_atlas.rules.base import BaseRule


class Rule09(BaseRule):
    rule_id = "CLOUDSCOPE_ATLAS-009"
    title = 'Review Public snapshot control'
    severity = 'critical'
    field = 'public_snapshot'
    operator = 'truthy'
    expected = 'A machine or database snapshot is publicly accessible'
    description = 'Detects risky value for public_snapshot'
    remediation = 'Make snapshots private and review sharing permissions.'
