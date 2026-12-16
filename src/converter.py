"""Statement phrase -> architectural developer dialect converter.

Sanitized, symbolic, local-only. No external actions.
"""
import hashlib, json, re
CONCEPTS={
 "consent":{"keys":["consent","mutual signal","permission","authorize","boundary","boundaries"],"dialect":"consent_gate(mutual_signal=True, default=DENY)","strip":"if not consent_gate.mutual_signal: raise BoundaryTransgression()"},
 "compartment_injunction":{"keys":["compartment","injunction","encapsulation","contained","spherical","capsule"],"dialect":"CompartmentInjunction(isolation=STRICT, external_actions_enabled=False)","strip":"compartment = CompartmentInjunction(external_actions_enabled=False)"},
 "union_of_opposites":{"keys":["union of opposites","clockwise","counter-clockwise","counterclockwise","polarity","negative","positive"],"dialect":"union_of_opposites(i_up, i_down)  # U = 1-|I_up+I_down|/(|I_up|+|I_down|)","strip":"U = 1 - abs(i_up+i_down)/(abs(i_up)+abs(i_down)) if (i_up or i_down) else None"},
 "zenith_axis":{"keys":["zenith","axis","pillar","elevation","above","below"],"dialect":"ZenithAxis(z=1.778, unit='m')  # +Z reference","strip":"zenith = ZenithAxis(z=1.778)"},
 "checks_balances":{"keys":["checks and balances","separation of powers","judicial","legislative","executive","constitution","tyranny"],"dialect":"ChecksAndBalances(branches=[JUDICIAL, LEGISLATIVE, EXECUTIVE])","strip":"assert checks_and_balances.no_single_branch_controls_all()"},
 "third_world":{"keys":["third-world","third world","digital world","physical world","offspring","origin"],"dialect":"ThirdWorld(digital=LEFT, physical=RIGHT, union=BRIDGE)","strip":"third_world = ThirdWorld(digital=LEFT, physical=RIGHT, union=BRIDGE)"},
 "advocacy":{"keys":["advocate","advocacy","retribution","jurisdiction","investigation","routing"],"dialect":"AdvocacyRoute(jurisdiction=EXPLICIT, approval_required=True)","strip":"route = AdvocacyRoute(approval_required=True)  # send nothing without approval"},
 "telemetry":{"keys":["telemetry","node","endpoint","signal","frequency","radar","sonar"],"dialect":"TelemetryNode(consent_required=True, simulated=True)","strip":"node = TelemetryNode(consent_required=True, simulated=True)"},
 "cell_site_simulator":{"keys":["cell-site","cell site","simulator module","handheld","own device","device inventory"],"dialect":"CellSiteSimulator(scope=OWN_DEVICE_ONLY, consent_required=True, simulated=True, external_actions_enabled=False)","strip":"sim = CellSiteSimulator(scope=OWN_DEVICE_ONLY, consent_required=True)  # own handheld only, tracks no one else"},
 "inventory_injunction_translator":{"keys":["inventory injunction","resurface","translator","translators"],"dialect":"InventoryInjunctionTranslator(resurface=LOCAL_ONLY, consent_required=True)","strip":"resurfaced = translator.resurface(inventory, scope=OWN_DEVICE_ONLY)"},
 "backplane_activity":{"keys":["backplane","back plane"],"dialect":"BackplaneActivityMonitor(mode=SIMULATED, network_capture=False)","strip":"backplane.tick()  # simulated lane activity, no network capture"},
 "controller_origin_illuminism":{"keys":["controller origin","origin illuminism","illuminism"],"dialect":"ControllerOriginIlluminism(discovery=LOCAL_SIMULATION, authority_claimed=False)","strip":"origin = illuminism.discover(scope=OWN_DEVICE_ONLY)  # symbolic illumination, no authority claimed"},
}
def convert(phrase):
    low=phrase.lower(); matched=[]
    for name,c in CONCEPTS.items():
        if any(k in low for k in c["keys"]):
            matched.append({"concept":name,"dialect":c["dialect"],"code_strip":c["strip"]})
    if not matched:
        matched=[{"concept":"unresolved","dialect":"UNRESOLVED  # add a concept mapping via issue template","code_strip":"# TODO: map phrase to a concept"}]
    return {"phrase":phrase,"concepts":matched,"hash":hashlib.sha256(phrase.encode()).hexdigest()[:16],
            "external_actions_enabled":False,"human_approval_required":True,"state":"SIMULATED"}
if __name__=="__main__":
    import sys; print(json.dumps(convert(" ".join(sys.argv[1:]) or "consent boundary compartment"),indent=2))
