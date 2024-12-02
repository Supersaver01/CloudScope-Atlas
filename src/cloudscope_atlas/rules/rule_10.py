from cloudscope_atlas.rules.base import BaseRule


class Rule10(BaseRule):
    rule_id = "CLOUDSCOPE_ATLAS-010"
    title = 'Review Region allowed control'
    severity = 'medium'
    field = 'region_allowed'
    operator = 'falsey'
    expected = 'Resource is deployed outside the approved region set'
    description = 'Detects risky value for region_allowed'
    remediation = 'Move or approve the resource under the organization region policy.'
