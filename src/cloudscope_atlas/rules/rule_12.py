from cloudscope_atlas.rules.base import BaseRule


class Rule12(BaseRule):
    rule_id = "CLOUDSCOPE_ATLAS-012"
    title = 'Review Default network control'
    severity = 'medium'
    field = 'default_network'
    operator = 'truthy'
    expected = 'Resource uses an unrestricted default network'
    description = 'Detects risky value for default_network'
    remediation = 'Use a segmented network with explicit ingress and egress rules.'
