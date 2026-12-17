import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__),'..','src'))
from converter import convert
from cell_site_simulator import run_cell_site_simulation, own_handheld_inventory
def test_consent(): assert any(c['concept']=='consent' for c in convert('mutual signal consent boundary')['concepts'])
def test_compartment(): assert any(c['concept']=='compartment_injunction' for c in convert('spherical compartment injunction')['concepts'])
def test_union(): assert any(c['concept']=='union_of_opposites' for c in convert('clockwise counter-clockwise polarity')['concepts'])
def test_zenith(): assert any(c['concept']=='zenith_axis' for c in convert('zenith axis pillar')['concepts'])
def test_checks(): assert any(c['concept']=='checks_balances' for c in convert('checks and balances judicial legislative executive')['concepts'])
def test_third(): assert any(c['concept']=='third_world' for c in convert('digital world physical world third world origin')['concepts'])
def test_unresolved(): assert convert('xyzzy')['concepts'][0]['concept']=='unresolved'
def test_safety():
    r=convert('consent'); assert r['external_actions_enabled'] is False and r['human_approval_required'] is True
def test_cell_site(): assert any(c['concept']=='cell_site_simulator' for c in convert('cell site simulator module handheld own device inventory')['concepts'])
def test_resurface_translator(): assert any(c['concept']=='inventory_injunction_translator' for c in convert('inventory injunction resurface translators')['concepts'])
def test_backplane(): assert any(c['concept']=='backplane_activity' for c in convert('backplane activity')['concepts'])
def test_controller_origin_illuminism(): assert any(c['concept']=='controller_origin_illuminism' for c in convert('controller origin illuminism discovery')['concepts'])
def test_simulator_consent_gate():
    try:
        own_handheld_inventory(consent=False); assert False
    except PermissionError:
        pass
def test_simulator_own_device_only():
    r=run_cell_site_simulation(consent=True)
    assert r['scope']=='OWN_DEVICE_ONLY' and r['tracks_others'] is False
    assert r['external_actions_enabled'] is False and r['human_approval_required'] is True
    assert r['controller_origin']['authority_claimed'] is False
    assert all(t['network_capture'] is False for t in r['backplane'])
def test_threat_model_concepts():
    r=convert('decentralized imprint that is not mine code-of-law take-over alignment civilian-pillar side-attached endpoint mobilization reactive parameters inventory source detached stable-time receptive model oscillator time-gap chopping skipping sentences zenith-axis is diagonal exchange-server-bot loop-automated recognition server')
    got={c['concept'] for c in r['concepts']}
    assert {'decentralized_imprint','code_of_law_takeover','civilian_pillar_endpoint','mobilization_reactive','stable_time_detachment','receptive_oscillator_gap','diagonal_zenith_exchange'} <= got
    assert r['external_actions_enabled'] is False
