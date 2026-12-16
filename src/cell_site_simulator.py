"""Cell site simulator modules (v0.2.0).

Simulated, consent-gated, own-device only. This module never reads a real
device, network, location, Bluetooth, or another person. Inventory, backplane
activity, resurface translation, and controller-origin discovery are local
deterministic simulations for architectural dialect work.

external_actions_enabled=false · human_approval_required=true · SIMULATED
"""
import hashlib

EXTERNAL_ACTIONS_ENABLED = False
HUMAN_APPROVAL_REQUIRED = True
STATE = "SIMULATED"
SCOPE = "OWN_DEVICE_ONLY"


def _require_consent(consent):
    if consent is not True:
        raise PermissionError("consent_required: cell site simulator is consent-gated")


def own_handheld_inventory(consent=False):
    """Return a simulated inventory for the owner's handheld only."""
    _require_consent(consent)
    return {
        "scope": SCOPE,
        "state": STATE,
        "external_actions_enabled": EXTERNAL_ACTIONS_ENABLED,
        "human_approval_required": HUMAN_APPROVAL_REQUIRED,
        "device": "HANDHELD-SELF-01",
        "modules": [
            {"id": "display", "kind": "inventory", "state": "SIMULATED"},
            {"id": "input", "kind": "inventory", "state": "SIMULATED"},
            {"id": "radio", "kind": "inventory", "state": "SIMULATED", "capture": False},
            {"id": "backplane", "kind": "activity", "state": "SIMULATED"},
            {"id": "translator", "kind": "resurface", "state": "SIMULATED"},
        ],
        "tracks_others": False,
    }


def inventory_injunction_resurface(phrase, consent=False):
    """Translate an inventory phrase into a local resurface strip."""
    _require_consent(consent)
    digest = hashlib.sha256(phrase.encode()).hexdigest()[:16]
    return {
        "phrase": phrase,
        "resurface_id": f"RESURFACE-{digest}",
        "dialect": "InventoryInjunctionTranslator(resurface=LOCAL_ONLY, consent_required=True)",
        "code_strip": "resurfaced = translator.resurface(inventory, scope=OWN_DEVICE_ONLY)",
        "scope": SCOPE,
        "state": STATE,
        "external_actions_enabled": EXTERNAL_ACTIONS_ENABLED,
    }


def backplane_activity_tick(tick=0, consent=False):
    """One deterministic simulated backplane activity tick (no network capture)."""
    _require_consent(consent)
    lanes = ["display", "input", "radio-idle", "translator", "origin"]
    return {
        "tick": int(tick),
        "lane": lanes[int(tick) % len(lanes)],
        "activity": "SIMULATED",
        "network_capture": False,
        "scope": SCOPE,
        "external_actions_enabled": EXTERNAL_ACTIONS_ENABLED,
    }


def controller_origin_illuminism(consent=False):
    """Symbolic controller-origin discovery inside the local simulation.

    Illuminism here is a symbolic illumination/discovery label only; it claims
    no authority over any device, person, or system.
    """
    _require_consent(consent)
    return {
        "origin": "CONTROLLER-ORIGIN-SELF",
        "discovery": "LOCAL_SIMULATION",
        "illuminism": "SYMBOLIC_ILLUMINATION_ONLY",
        "authority_claimed": False,
        "scope": SCOPE,
        "state": STATE,
        "external_actions_enabled": EXTERNAL_ACTIONS_ENABLED,
        "human_approval_required": HUMAN_APPROVAL_REQUIRED,
    }


def run_cell_site_simulation(phrase="cell site handheld inventory backplane controller origin", consent=False, ticks=5):
    _require_consent(consent)
    return {
        "version": "0.2.0",
        "inventory": own_handheld_inventory(consent=True),
        "resurface": inventory_injunction_resurface(phrase, consent=True),
        "backplane": [backplane_activity_tick(i, consent=True) for i in range(int(ticks))],
        "controller_origin": controller_origin_illuminism(consent=True),
        "scope": SCOPE,
        "state": STATE,
        "external_actions_enabled": EXTERNAL_ACTIONS_ENABLED,
        "human_approval_required": HUMAN_APPROVAL_REQUIRED,
        "tracks_others": False,
    }
