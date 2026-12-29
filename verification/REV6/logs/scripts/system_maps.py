"""Channel map / harness / load schedule / CIB pinout consistency. usage: system_maps.py <repo_root>"""
import csv,sys,re,collections
R=sys.argv[1]; E=R+'/engineering/electrical/KMECH-CIB-16'; rd=lambda p:list(csv.DictReader(open(p)))
load=collections.defaultdict(dict); [load[r['concept']].__setitem__(r['channel'],r['actuator_or_load']) for r in rd(E+'/ELECTRICAL_LOAD_SCHEDULE_TEMPLATE.csv')]
con={r['channel']:r['driver_connector'] for r in rd(E+'/CIB16_PINOUT.csv')}
for c in ('DA-01','DA-04','QR-02','QR-04'):
    d=f'{R}/feasibility/concepts/{c}'; cm={r['cib_channel']:r['function'] for r in rd(d+'/REV6_CHANNEL_MAP.csv')}; jf={r['cib_channel']:r['joint_id'] for r in rd(d+'/REV6_JOINT_FRAME_REGISTER.csv')}
    ln={k:v for k,v in load[c].items()}
    print(c,'channels',len(cm),'| joint register vs channel map mismatch',[(k,v,cm.get(k)) for k,v in jf.items() if cm.get(k)!=v],'| load schedule vs channel map mismatch',[(k,v,cm.get(k)) for k,v in ln.items() if cm.get(k)!=v],'| non-spare channels absent from load schedule',[k for k,v in cm.items() if 'SPARE' not in v and k not in ln])
    h=rd(d+'/REV6_HARNESS_CONNECTOR_REGISTER.csv'); print('  harness cols',list(h[0])); 
    for r in h: print('   ',' | '.join(list(r.values())[1:9]))
