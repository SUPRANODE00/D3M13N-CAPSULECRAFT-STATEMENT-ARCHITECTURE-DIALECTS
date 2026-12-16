// Statement phrase -> architectural developer dialect (browser/Node, local only)
const CONCEPTS={
 consent:{keys:["consent","mutual signal","permission","authorize","boundary","boundaries"],dialect:"consentGate({mutualSignal:true,default:'DENY'})",strip:"if(!consentGate.mutualSignal) throw new BoundaryTransgression();"},
 compartment_injunction:{keys:["compartment","injunction","encapsulation","contained","spherical","capsule"],dialect:"new CompartmentInjunction({isolation:'STRICT',externalActionsEnabled:false})",strip:"const compartment=new CompartmentInjunction({externalActionsEnabled:false});"},
 union_of_opposites:{keys:["union of opposites","clockwise","counter-clockwise","counterclockwise","polarity","negative","positive"],dialect:"unionOfOpposites(iUp,iDown)",strip:"const U=1-Math.abs(iUp+iDown)/(Math.abs(iUp)+Math.abs(iDown));"},
 zenith_axis:{keys:["zenith","axis","pillar","elevation","above","below"],dialect:"new ZenithAxis({z:1.778,unit:'m'})",strip:"const zenith=new ZenithAxis({z:1.778});"},
 checks_balances:{keys:["checks and balances","separation of powers","judicial","legislative","executive","constitution","tyranny"],dialect:"new ChecksAndBalances(['JUDICIAL','LEGISLATIVE','EXECUTIVE'])",strip:"console.assert(checksAndBalances.noSingleBranchControlsAll());"},
 third_world:{keys:["third-world","third world","digital world","physical world","offspring","origin"],dialect:"new ThirdWorld({digital:'LEFT',physical:'RIGHT',union:'BRIDGE'})",strip:"const thirdWorld=new ThirdWorld({digital:'LEFT',physical:'RIGHT',union:'BRIDGE'});"},
 advocacy:{keys:["advocate","advocacy","retribution","jurisdiction","investigation","routing"],dialect:"new AdvocacyRoute({jurisdiction:'EXPLICIT',approvalRequired:true})",strip:"const route=new AdvocacyRoute({approvalRequired:true});"},
 telemetry:{keys:["telemetry","node","endpoint","signal","frequency","radar","sonar"],dialect:"new TelemetryNode({consentRequired:true,simulated:true})",strip:"const node=new TelemetryNode({consentRequired:true,simulated:true});"},
 cell_site_simulator:{keys:["cell-site","cell site","simulator module","handheld","own device","device inventory"],dialect:"new CellSiteSimulator({scope:'OWN_DEVICE_ONLY',consentRequired:true,simulated:true,externalActionsEnabled:false})",strip:"const sim=new CellSiteSimulator({scope:'OWN_DEVICE_ONLY',consentRequired:true}); // own handheld only"},
 inventory_injunction_translator:{keys:["inventory injunction","resurface","translator","translators"],dialect:"new InventoryInjunctionTranslator({resurface:'LOCAL_ONLY',consentRequired:true})",strip:"const resurfaced=translator.resurface(inventory,{scope:'OWN_DEVICE_ONLY'});"},
 backplane_activity:{keys:["backplane","back plane"],dialect:"new BackplaneActivityMonitor({mode:'SIMULATED',networkCapture:false})",strip:"backplane.tick(); // simulated lane activity, no network capture"},
 controller_origin_illuminism:{keys:["controller origin","origin illuminism","illuminism"],dialect:"new ControllerOriginIlluminism({discovery:'LOCAL_SIMULATION',authorityClaimed:false})",strip:"const origin=illuminism.discover({scope:'OWN_DEVICE_ONLY'}); // symbolic, no authority claimed"}
};
function convert(phrase){const low=phrase.toLowerCase();let matched=[];
 for(const [name,c] of Object.entries(CONCEPTS)) if(c.keys.some(k=>low.includes(k))) matched.push({concept:name,dialect:c.dialect,code_strip:c.strip});
 if(!matched.length) matched=[{concept:"unresolved",dialect:"UNRESOLVED",code_strip:"// TODO: map phrase to a concept"}];
 return {phrase,concepts:matched,external_actions_enabled:false,human_approval_required:true,state:"SIMULATED"};}
if(typeof module!=="undefined") module.exports={convert,CONCEPTS};
