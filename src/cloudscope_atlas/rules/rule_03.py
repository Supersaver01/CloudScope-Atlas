from cloudscope_atlas.rules.base import BaseRule


class Rule03(BaseRule):
    rule_id = "CLOUDSCOPE_ATLAS-003"
    title = 'Review Logging enabled control'
    severity = 'high'
    field = 'logging_enabled'
    operator = 'falsey'
    expected = 'Security or access logging is disabled'
    description = 'Detects risky value for logging_enabled'
    remediation = 'Enable centralized audit and access logging with retention.'
