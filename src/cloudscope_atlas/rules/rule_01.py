from cloudscope_atlas.rules.base import BaseRule


class Rule01(BaseRule):
    rule_id = "CLOUDSCOPE_ATLAS-001"
    title = 'Review Public access control'
    severity = 'critical'
    field = 'public_access'
    operator = 'truthy'
    expected = 'Public storage or resource access is enabled'
    description = 'Detects risky value for public_access'
    remediation = 'Restrict public access and verify the resource exposure boundary.'
