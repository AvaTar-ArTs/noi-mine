from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True, slots=True)
class Capability:
    capability_id: str
    action: str
    risk: str
    evidence_state: str


@dataclass(frozen=True, slots=True)
class CapabilityRegistry:
    capabilities: Tuple[Capability, ...]

    def get(self, capability_id: str) -> Capability:
        for capability in self.capabilities:
            if capability.capability_id == capability_id:
                return capability
        raise KeyError(capability_id)


def approval_decision(capability: Capability) -> str:
    if capability.evidence_state != "canonical-source":
        return "hold"
    if capability.action in {"publish", "delete", "remote-write"} or capability.risk == "high":
        return "confirm"
    if capability.action in {"modify", "execute"} or capability.risk == "medium":
        return "confirm"
    return "allow"
