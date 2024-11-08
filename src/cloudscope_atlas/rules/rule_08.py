from cloudscope_atlas.rules.base import BaseRule


class Rule08(BaseRule):
    rule_id = "CLOUDSCOPE_ATLAS-008"
    title = 'Review Tls min version control'
    severity = 'medium'
    field = 'tls_min_version'
    operator = 'lt'
    expected = 1.2
    description = 'Detects risky value for tls_min_version'
    remediation = 'Require TLS 1.2 or newer; prefer TLS 1.3 where supported.'
