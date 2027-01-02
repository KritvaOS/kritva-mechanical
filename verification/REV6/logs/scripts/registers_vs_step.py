"""Compare joint, channel and interface registers with the submitted STEP (measurements from step_check.py).
usage: registers_vs_step.py <repo_root> <concept> <step_check.json>"""
import sys,json,csv,re,math
root,con,js=sys.argv[1:4]; d=f'{root}/feasibility/concepts/{con}'
S={p['name']:p for p in json.load(open(js))['parts']}
J=list(csv.DictReader(open(f'{d}/REV6_JOINT_FRAME_REGISTER.csv')))
K={}
for n,p in S.items():
    m=re.match(r'(.*-J\d_\w+?)_(KEEP_OUT_ENVELOPE|MOTOR_GEARCASE|OUTPUT_SHAFT)$',n)
    if m: K.setdefault(m[1],{})[m[2]]=p
print(con,'joints in register',len(J),'joint modules in STEP',len(K))
used=set()
for r in J:
    o=[float(r[f'origin_{a}_mm']) for a in 'xyz']; ax=[float(r[f'axis_{a}']) for a in 'xyz']
    k=[(math.dist(o,v['KEEP_OUT_ENVELOPE']['centre']),n) for n,v in K.items()]; dist,n=min(k)
    if dist>0.01: print(f"  {r['joint_id']}: origin {o} matches no joint module (nearest {n} at {dist:.1f} mm)"); continue
    used.add(n); g=K[n]; c0=g['KEEP_OUT_ENVELOPE']['centre']; s=g['OUTPUT_SHAFT']['centre']; v=[b-a for a,b in zip(c0,s)]; L=math.hypot(*v); out=[round(x/L,3) for x in v]
    dot=sum(a*b for a,b in zip(ax,out)); 
    res='AGREE' if dot>.999 else 'OPPOSITE SIGN' if dot<-.999 else 'DIFFERENT AXIS'
    tag=n.split('-')[1]; idt=r['joint_id'].split('_')[0]
    quad=('front' if o[0]>0 else 'rear')+'-'+('left' if o[1]>0 else 'right') if con[0]=='Q' else ''
    side='' if con[0]=='Q' else ('left' if o[1]>0 else 'right')
    print(f"  {r['joint_id']:<18}{r['cib_channel']} origin {o} register axis {ax} STEP output shaft {out} -> {res}; label {idt}/{tag} position {quad or side}; chain {r['parent_link']}->{r['child_link']}")
print('  modules without a register row:',sorted(set(K)-used))
ch={r['parent_link'] for r in J}; cl={r['child_link'] for r in J}; print('  parents never defined as a child (excluding root):',sorted(ch-cl))
C=list(csv.DictReader(open(f'{d}/REV6_CHANNEL_MAP.csv'))); print('  channel map cols',list(C[0])); jm={r['cib_channel']:r['joint_id'] for r in J}
for r in C:
    v=list(r.values()); 
    print('   ',v[:7])
from itertools import islice
for f in ('REV6_MECHANICAL_INTERFACE_REGISTER.csv',):
    for r in csv.DictReader(open(f'{d}/{f}')): print('   IF',r['interface_id'],r['parent'],'->',r['child'],'|',r['geometry_reference'],'|',r['open_input'])
