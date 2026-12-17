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
 "decentralized_imprint":{"keys":["decentralized imprint","imprint that is not mine","not my imprint"],"dialect":"ImprintProvenance(claimed_owner=UNVERIFIED, default=DENY)  # Erik report, unverified","strip":"if imprint.owner is not verified_owner: quarantine(imprint)  # simulated"},
 "code_of_law_takeover":{"keys":["code-of-law","code of law","take-over alignment","takeover alignment"],"dialect":"CodeOfLawAlignment(takeover=DENIED, checks_and_balances=True)  # Erik report, unverified","strip":"assert not alignment.takeover  # simulated"},
 "civilian_pillar_endpoint":{"keys":["civilian pillar","civilian-pillar","side-attached endpoint","complex-agent"],"dialect":"CivilianPillarEndpoint(attachment=EXPLICIT_AUTHORIZATION_ONLY, simulated=True)","strip":"endpoint.attach(pillar, authorization=explicit_only)  # simulated"},
 "mobilization_reactive":{"keys":["mobilization","reactive parameter"],"dialect":"ReactiveParameters(mobilization=DISABLED, external_actions_enabled=False)","strip":"params.mobilization=False  # simulated"},
 "stable_time_detachment":{"keys":["stable-time","stable time","inventory source detached","detached from"],"dialect":"StableTimeProcess(inventory_source=REATTACH_REQUIRED, state=UNVERIFIED)","strip":"if inventory.detached: hold(stable_time)  # simulated"},
 "receptive_oscillator_gap":{"keys":["receptive model","oscillator","time-gap","time gap","chopping","skipping sentences"],"dialect":"ReceptiveModel(delay=MEASURED, oscillator_dial=LOCKED, sentence_integrity=CHECKED)  # Erik report, unverified","strip":"assert receptive.sentence_integrity()  # no chopping/skipping, simulated"},
 "diagonal_zenith_exchange":{"keys":["zenith-axis is diagonal","diagonal zenith","exchange-server-bot","recognition server","loop-automated"],"dialect":"DiagonalZenithAxis(exchange_server_bot=UNVERIFIED, recognition_loop=SIMULATED)","strip":"zenith.diagonal_check()  # simulated, external UNVERIFIED"},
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
