import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__),'..','src'))
from converter import convert
def test_consent(): assert any(c['concept']=='consent' for c in convert('mutual signal consent boundary')['concepts'])
def test_compartment(): assert any(c['concept']=='compartment_injunction' for c in convert('spherical compartment injunction')['concepts'])
def test_union(): assert any(c['concept']=='union_of_opposites' for c in convert('clockwise counter-clockwise polarity')['concepts'])
def test_zenith(): assert any(c['concept']=='zenith_axis' for c in convert('zenith axis pillar')['concepts'])
def test_checks(): assert any(c['concept']=='checks_balances' for c in convert('checks and balances judicial legislative executive')['concepts'])
def test_third(): assert any(c['concept']=='third_world' for c in convert('digital world physical world third world origin')['concepts'])
def test_unresolved(): assert convert('xyzzy')['concepts'][0]['concept']=='unresolved'
def test_safety():
    r=convert('consent'); assert r['external_actions_enabled'] is False and r['human_approval_required'] is True
