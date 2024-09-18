from cloudscope_atlas.rules.base import BaseRule


class Rule07(BaseRule):
    rule_id = "CLOUDSCOPE_ATLAS-007"
    title = 'Review Wildcard permissions control'
    severity = 'critical'
    field = 'wildcard_permissions'
    operator = 'truthy'
    expected = 'Wildcard permissions are present'
    description = 'Detects risky value for wildcard_permissions'
    remediation = 'Replace wildcard permissions with least-privilege actions and resources.'
