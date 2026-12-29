"""Numbers quoted in the mechanical report, from STEP measurements only. usage: mech_numbers.py <out dir>"""
import json,sys,math
O=sys.argv[1]; A={c:{p['name']:p for p in json.load(open(f'{O}/{c}.json'))['parts']} for c in('DA-01','DA-04','QR-02','QR-04')}
f=lambda b:'X[%g,%g] Y[%g,%g] Z[%g,%g]'%tuple(b)
for c,k in (('QR-02','QR02'),('QR-04','QR04')):
    P=A[c]; B=P[f'{k}-001_BODY']['bbox']; T=P[f'{k}-002_INTERNAL_TRAY']['bbox']; print(c,'body',f(B),'tray',f(T),'tray below body by',B[4]-T[4])
    pod=P.get(f'{k}-OPTIONAL_SENSOR_POD'); print('  sensor pod',pod and (f(pod['bbox']),'gap to body',pod['bbox'][4]-B[5]))
    for l in('FL','FR','RL','RR'):
        c1=P[f'{k}-{l}-J1_HAA_KEEP_OUT_ENVELOPE']['centre'];c2=P[f'{k}-{l}-J2_HFE_KEEP_OUT_ENVELOPE']['centre'];c3=P[f'{k}-{l}-J3_KFE_KEEP_OUT_ENVELOPE']['centre'];ft=P[f'{k}-{l}-FOOT_PAD']['centre']
        g1=P[f'{k}-{l}-J1_HAA_MOTOR_GEARCASE']['bbox'];g2=P[f'{k}-{l}-J2_HFE_MOTOR_GEARCASE']['bbox']; r1=g1 and (P[f'{k}-{l}-J1_HAA_KEEP_OUT_ENVELOPE']['bbox'][5]-c1[2]); r2=P[f'{k}-{l}-J2_HFE_KEEP_OUT_ENVELOPE']['bbox'][5]-c2[2]
        th=[b-a for a,b in zip(c2,c3)]; L=math.hypot(*th); s=(c2[2]-B[4])/-th[2]; y=(B[3]-abs(c2[1]))/abs(th[1]); x=(B[1]-abs(c2[0]))/abs(th[0]); t=min(1,s,x,y); sk=[ft[i]-c3[i] for i in range(2)]+[P[f'{k}-{l}-L2_SHANK']['centre'][2]*2-2*c3[2]]
        lean=math.degrees(math.asin(abs(th[1])/L)); shc=P[f'{k}-{l}-L2_SHANK']; d=[abs(v) for v in shc['cyl'][0][1]]; lean2=math.degrees(math.asin(d[1]))
        pads=P[f'{k}-{l}-FOOT_PAD']['bbox']
        print(f"  {l} HAA {c1} HFE {c2} KFE {c3} foot {ft} pad {f(pads)}; gearcase overlap in Z {g2[5]-g1[4]:.2f}; keep-out overlap {r1+r2-math.dist(c1,c2):.1f}; thigh {L:.1f} mm of which inside body {t*L:.1f}; lean out of XZ plane thigh {lean:.1f} shank {lean2:.1f} deg")
P=A['DA-01']; print('DA-01 base',f(P['DA01-001_BASE_PLATE']['bbox']),'enclosure',f(P['DA01-002_CENTRAL_ENCLOSURE']['bbox']))
for s in 'LR': print('  ',s,'gearcase J1',f(P[f'DA01-{s}-J1_SHOULDER_MOTOR_GEARCASE']['bbox']),'wrist shaft',f(P[f'DA01-{s}-J3_WRIST_OUTPUT_SHAFT']['bbox']),'flange',f(P[f'DA01-{s}-TOOL_FLANGE']['bbox']),'gripper',f(P[f'DA01-{s}-OPTIONAL_GRIPPER']['bbox']),'forearm',f(P[f'DA01-{s}-A2_FOREARM']['bbox']))
P=A['DA-04']; print('DA-04 chassis',f(P['DA04-001_MOBILE_CHASSIS']['bbox']),'deck',f(P['DA04-002_UPPER_DECK']['bbox']),'torso',f(P['DA04-003_TORSO']['bbox']),'plate',f(P['DA04-004_TORSO_BASE_PLATE']['bbox']))
print('  wheels',{n:f(p['bbox']) for n,p in P.items() if 'WHEEL' in n})
for s in 'LR':
    c=[P[f'DA04-{s}-{j}_KEEP_OUT_ENVELOPE']['centre'] for j in('J1_SHOULDER_YAW','J2_SHOULDER_PITCH','J3_ELBOW_PITCH','J4_WRIST_PITCH')]; print('  ',s,'joint centres',c,'spacings',[round(math.dist(a,b),1) for a,b in zip(c,c[1:])],'upper arm',f(P[f'DA04-{s}-A1_UPPER_ARM']['bbox']),'forearm',f(P[f'DA04-{s}-A2_FOREARM']['bbox']),'tool flange',f(P[f'DA04-{s}-TOOL_FLANGE']['bbox']),'wrist shaft',f(P[f'DA04-{s}-J4_WRIST_PITCH_OUTPUT_SHAFT']['bbox']))
for c,P in A.items():
    m=[]
    for k,p in P.items():
        if k.endswith('OUTPUT_FLANGE'):
            R=max(x[2] for x in p['cyl']); a=p['cyl'][0][1]; C=[x for x in p['cyl'] if x[2]==R][0][0]; r=min(x[2] for x in p['cyl'])
            for q in p['cyl']:
                if q[2]==r:
                    o=[i-j for i,j in zip(q[0],C)]; ax=sum(i*j for i,j in zip(o,a)); d=math.sqrt(sum(i*i for i in o)-ax*ax); m.append((k,tuple(round(v,2) for v in o),(d+r)/R))
    u={}
    for k,o,q in m:
        # one hole can be split into two faces; group by flange and hole axis position
        u[k,tuple(0.0 if abs(v)<1e-9 else round(v,1) for v in o)]=q
    print(c,'flanges',len({k for k,_ in u}),'distinct hole axis positions',len(u),'breaking the flange edge',sum(q>1 for q in u.values()),'hole outer edge / flange radius max %.4f'%max(u.values()))
