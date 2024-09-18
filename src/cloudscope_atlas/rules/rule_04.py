from cloudscope_atlas.rules.base import BaseRule


class Rule04(BaseRule):
    rule_id = "CLOUDSCOPE_ATLAS-004"
    title = 'Review Backup enabled control'
    severity = 'high'
    field = 'backup_enabled'
    operator = 'falsey'
    expected = 'Backup or recovery protection is disabled'
    description = 'Detects risky value for backup_enabled'
    remediation = 'Configure tested backups and recovery objectives.'
