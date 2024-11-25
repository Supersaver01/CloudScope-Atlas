from cloudscope_atlas.rules.base import BaseRule


class Rule06(BaseRule):
    rule_id = "CLOUDSCOPE_ATLAS-006"
    title = 'Review Mfa enabled control'
    severity = 'critical'
    field = 'mfa_enabled'
    operator = 'falsey'
    expected = 'Multi-factor authentication is not enforced'
    description = 'Detects risky value for mfa_enabled'
    remediation = 'Require MFA for privileged and interactive identities.'
