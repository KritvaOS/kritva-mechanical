"""Independent geometric connectivity check of the KiCad board (exact shapes, shapely). Not KiCad DRC.
Written without reusing the earlier findings scripts. usage: board_check.py <KMECH dir>"""
import sys,re,csv,collections,itertools,xml.etree.ElementTree as ET
from shapely.geometry import Point,LineString,box
from shapely import affinity
D=sys.argv[1]; t=open(D+'/KMECH-CIB-16.kicad_pcb').read()
def parse(s):
    st=[[]]
    for m in re.finditer(r'"((?:[^"\\]|\\.)*)"|([()])|([^\s()"]+)',s):
        if m[2]=='(': st.append([])
        elif m[2]==')': x=st.pop(); st[-1].append(x)
        else: st[-1].append(m[1] if m[1] is not None else m[3])
    return st[0][0]
r=parse(t); G=lambda n,k:[x for x in n if isinstance(x,list) and x and x[0]==k]
net={x[1]:x[2] for x in G(r,'net') if x[2]}
print('version',G(r,'version'),'generator',G(r,'generator'),G(r,'generator_version')); print('counts',dict(collections.Counter(x[0] for x in r if isinstance(x,list))))
items=[];pads={}
for f in G(r,'footprint'):
    a=G(f,'at')[0]; ax,ay=float(a[1]),float(a[2]); assert len(a)==3 or float(a[3])==0
    ref=[p[2] for p in G(f,'property') if p[1]=='Reference'][0]
    for p in G(f,'pad'):
        x,y=[float(v) for v in G(p,'at')[0][1:3]]; w,h=[float(v) for v in G(p,'size')[0][1:3]]; x+=ax;y+=ay
        sh=Point(x,y).buffer(w/2,64) if p[3]=='circle' else box(x-w/2,y-h/2,x+w/2,y+h/2)
        n=G(p,'net'); ly=G(p,'layers')[0][1:]; dr=G(p,'drill')
        L={'F.Cu','B.Cu'} if '*.Cu' in ly else {l for l in ly if l.endswith('.Cu')}
        pads[ref,p[1]]=dict(xy=(round(x,4),round(y,4)),type=p[2],shape=p[3],size=(w,h),drill=float(dr[0][1]) if dr else None,net=net.get(n[0][1]) if n else None,L=L)
        if p[2]!='np_thru_hole': items.append((f'{ref}.{p[1]}',pads[ref,p[1]]['net'],L,sh,'pad'))
for i,s in enumerate(G(r,'segment')):
    a,b=[tuple(float(v) for v in G(s,k)[0][1:3]) for k in('start','end')]; items.append((f'track{i}{a}-{b}',net[G(s,'net')[0][1]],{G(s,'layer')[0][1]},LineString([a,b]).buffer(float(G(s,'width')[0][1])/2,16),'track'))
par=list(range(len(items)))
def fd(i):
    while par[i]!=i: i=par[i]
    return i
viol=[];close=[]
for i,j in itertools.combinations(range(len(items)),2):
    A,B=items[i],items[j]
    if A[2]&B[2]:
        d=A[3].distance(B[3])
        if d==0:
            if A[1]!=B[1]: viol.append((A[4]+'-'+B[4],A[1],B[1],A[0],B[0],sorted(A[2]&B[2]),round(A[3].intersection(B[3]).area,3)))
            a,b=fd(i),fd(j); par[a]=b
        elif A[1]!=B[1] and d<0.2-1e-6: close.append((round(d,4),A[0],B[0]))
def groups(drop=None):
    g=collections.defaultdict(set)
    for i,it in enumerate(items): g[fd(i)].add(it[1])
    return sorted(g.values(),key=len,reverse=True)
g=groups(); multi=[x for x in g if len(x)>1]
print('nets on board',len(net),'copper items',len(items))
print('groups joining more than one net:',[len(x) for x in multi])
for x in multi: print('  ',len(x),'nets; has GND',('GND' in x),'has +5V',('+5V_LOGIC' in x), sorted(x) if len(x)<5 else sorted(x)[:4]+['...'])
sh=set().union(*multi) if multi else set(); print('nets shorted to another net',len(sh),'of',len(net),'; clean:',sorted(set(net.values())-sh))
print('contacts between different nets by type',collections.Counter(v[0] for v in viol)); print('gaps under 0.2 mm, different nets, not touching:',len(close),collections.Counter(c[0] for c in close).most_common(5))
import json; json.dump({'violations':viol,'close':close},open(sys.argv[2],'w'),indent=0)
# subset effect
def grp(filter_):
    p2=list(range(len(items)))
    def f(i):
        while p2[i]!=i: i=p2[i]
        return i
    keep=[i for i,it in enumerate(items) if filter_(it)]
    for i,j in itertools.combinations(keep,2):
        if items[i][2]&items[j][2] and items[i][3].distance(items[j][3])==0: p2[f(i)]=f(j)
    c=collections.defaultdict(set); [c[f(i)].add(items[i][1]) for i in keep]; return sorted((len(x) for x in c.values() if len(x)>1),reverse=True)
print('if the B.Cu trunk is ignored: groups',grp(lambda it:not(it[4]=='track' and 'B.Cu' in it[2]))); print('if the F.Cu tracks are ignored: groups',grp(lambda it:not(it[4]=='track' and 'F.Cu' in it[2])))
# same-net islands (unconnected)
isl=collections.defaultdict(lambda:collections.defaultdict(list))
for i,it in enumerate(items):
    if it[4]=='pad': isl[it[1]][fd(i)].append(it[0])
for n,v in isl.items():
    if len(v)>1: print('UNCONNECTED net',n,'islands',[x if len(x)<5 else x[:3]+[f'+{len(x)-3}'] for x in v.values()])
print('pads with no net:',[k for k,p in pads.items() if p['net'] is None and p['type']!='np_thru_hole'])
# netlist / pinout
N=ET.parse(D+'/KMECH-CIB-16.net').getroot(); nn={(x.get('ref'),x.get('pin')):n.get('name') for n in N.iter('net') for x in n.iter('node')}
bp={k:p['net'] for k,p in pads.items() if p['net']}
print('netlist nodes',len(nn),'board pads with net',len(bp),'mismatch',[(k,nn.get(k),bp.get(k)) for k in sorted(set(nn)|set(bp)) if nn.get(k)!=bp.get(k)])
bad=0;rows=list(csv.DictReader(open(D+'/CIB16_PINOUT.csv')))
for x in rows:
    J,s=re.match(r'(J\d) pins (\d+)-',x['controller_connector']).groups(); ch=x['channel']; k1=(J,str(int(s)+int(x['pin'])-1)); k2=(x['driver_connector'],x['pin']); a,b=bp.get(k1),bp.get(k2)
    ok=a==b and a and (a==x['signal'] or (ch in a or ch.replace('CH0','CH') in a) and x['signal'] in a); bad+=not ok
    if not ok: print('PINOUT mismatch',x['channel'],x['pin'],x['signal'],a,b)
print('pinout rows',len(rows),'mismatches',bad)
# footprint libs
for lib in ('HDR_1x02_P2.54','HDR_2x3_P2.54','HDR_2x24_P2.54','MOUNT_HOLE_3.2'):
    q=parse(open(f'{D}/Kritva_Interfaces.pretty/{lib}.kicad_mod').read()); lp={p[1]:(p[2],p[3],tuple(map(float,G(p,'at')[0][1:3])),tuple(map(float,G(p,'size')[0][1:3])),float(G(p,'drill')[0][1])) for p in G(q,'pad')}
    diffs=collections.Counter()
    for f in G(r,'footprint'):
        if f[1].split(':')[-1]==lib:
            for p in G(f,'pad'):
                b=(p[2],p[3],tuple(map(float,G(p,'at')[0][1:3])),tuple(map(float,G(p,'size')[0][1:3])),float(G(p,'drill')[0][1])); l=lp.get(p[1])
                if l is None: diffs['pad number missing in library']+=1
                else:
                    for i,k in enumerate(('type','shape','position','size','drill')):
                        if b[i]!=l[i]: diffs[f'{k} board={b[i]} lib={l[i]}' if k!='position' else 'position']+=1
    print('footprint',lib,'uses',sum(f[1].split(':')[-1]==lib for f in G(r,'footprint')),'diffs',dict(diffs))
print('footprint ids',collections.Counter(f[1] for f in G(r,'footprint')))
print('drills',collections.Counter((p['type'],p['drill']) for p in pads.values()))
edge=[(x[0],G(x,'start')[0][1:],G(x,'end')[0][1:]) for k in('gr_line','gr_rect') for x in G(r,k) if G(x,'layer')[0][1]=='Edge.Cuts']; print('Edge.Cuts',edge)
bd=box(0,0,200,160); print('min copper to board edge',min((round(it[3].distance(bd.exterior),3),it[0]) for it in items),'outside',[it[0] for it in items if not bd.contains(it[3])])
print('mount holes',[(k[0],p['xy'],p['drill'],p['type']) for k,p in pads.items() if k[0][0]=='H'])
print('zones',[(G(z,'net_name'),G(z,'layer'),G(z,'connect_pads'),G(z,'min_thickness'),len(G(z,'filled_polygon'))) for z in G(r,'zone')],'vias',len(G(r,'via')))
off=[];disp=[]
for f in G(r,'footprint'):
    a=G(f,'at')[0]; ax,ay=float(a[1]),float(a[2])
    for p in G(f,'property'):
        if p[1]=='Reference':
            x,y=[float(v) for v in G(p,'at')[0][1:3]]; (off if not(0<=x+ax<=200 and 0<=y+ay<=160) else disp).append((p[2],round(x+ax,1),round(y+ay,1),'offset',x,y))
print('reference text off board',len(off),off); print('reference text on board',len(disp),disp)
print('gr_text',[(x[1],G(x,'at')[0][1:],G(x,'layer')[0][1]) for x in G(r,'gr_text')])
print('pad1 shapes',collections.Counter((k[0][0],p['shape']) for k,p in pads.items() if k[1]=='1'))
