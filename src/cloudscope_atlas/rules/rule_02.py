from cloudscope_atlas.rules.base import BaseRule


class Rule02(BaseRule):
    rule_id = "CLOUDSCOPE_ATLAS-002"
    title = 'Review Encryption enabled control'
    severity = 'high'
    field = 'encryption_enabled'
    operator = 'falsey'
    expected = 'Encryption at rest is disabled'
    description = 'Detects risky value for encryption_enabled'
    remediation = 'Enable provider-managed or customer-managed encryption at rest.'
