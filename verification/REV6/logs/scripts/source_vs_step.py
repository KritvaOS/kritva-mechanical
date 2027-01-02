"""Paper comparison of model.py with the submitted STEP. model.py runs against a recording stub, NOT CadQuery:
no CAD geometry is generated. Expected bbox/volume are closed-form formulas.
usage: source_vs_step.py <repo_root> <concept> <step_check.json>"""
import sys,types,math,json,csv
root,con,js=sys.argv[1:4]
class V:
    def __init__(s,*a): s.v=tuple(map(float,a)) if len(a)==3 else tuple(a[0].v)
    def sub(s,o): return V(*(a-b for a,b in zip(s.v,o.v)))
    def add(s,o): return V(*(a+b for a,b in zip(s.v,o.v)))
    def multiply(s,k): return V(*(a*k for a in s.v))
    Length=property(lambda s:math.sqrt(sum(a*a for a in s.v)))
    def normalized(s): return s.multiply(1/s.Length)
    def toTuple(s): return s.v
class Sh:
    def __init__(s,**k): s.__dict__.update(k); s.cuts=[]
    def cut(s,o): n=Sh(**{k:v for k,v in s.__dict__.items() if k!='cuts'}); n.cuts=s.cuts+[o]; return n
    def val(s): return s
    def translate(s,c): return Sh(kind='box',dim=s.dim,c=c)
class WP:
    def __init__(s,*a): pass
    def box(s,l,w,h): return Sh(kind='box',dim=(l,w,h),c=(0,0,0))
class Solid:
    @staticmethod
    def makeCylinder(r,L,p,d): d=d.normalized(); return Sh(kind='cyl',r=r,L=L,d=d.v,c=p.add(d.multiply(L/2)).v)
    @staticmethod
    def makeSphere(r,p,*a): return Sh(kind='sph',r=r,c=p.v)
class Asm:
    def __init__(s,name=''): s.items=[]
    def add(s,sh,name=''): s.items.append((name,sh))
m=types.ModuleType('cadquery'); m.Vector=V; m.Workplane=WP; m.Solid=Solid; m.Assembly=Asm; sys.modules['cadquery']=m
src=f'{root}/feasibility/concepts/{con}/REV6_DESIGN/model.py'; ns={'__name__':'m','__file__':src}
exec(compile(open(src).read(),src,'exec'),ns)
asm,parts=ns['build_'+con.lower().replace('-','')]()
def lens(R,r,d):
    if d>=R+r: return 0
    if d<=R-r: return math.pi*r*r
    a=math.acos((d*d+r*r-R*R)/(2*d*r));b=math.acos((d*d+R*R-r*r)/(2*d*R))
    return r*r*a+R*R*b-.5*math.sqrt((-d+r+R)*(d+r-R)*(d-r+R)*(d+r+R))
def vol(s):
    if s.kind=='box': return s.dim[0]*s.dim[1]*s.dim[2]
    if s.kind=='sph': return 4/3*math.pi*s.r**3
    A=math.pi*s.r**2
    for q in s.cuts:
        off=[a-b for a,b in zip(q.c,s.c)]; ax=sum(a*b for a,b in zip(off,s.d)); d=math.sqrt(max(0,sum(a*a for a in off)-ax*ax)); A-=lens(s.r,q.r,d)
    return A*s.L
def bb(s):
    h=[x/2 for x in s.dim] if s.kind=='box' else [s.r]*3 if s.kind=='sph' else [abs(s.d[i])*s.L/2+s.r*math.sqrt(max(0,1-s.d[i]**2)) for i in range(3)]
    return [x for i in range(3) for x in (s.c[i]-h[i],s.c[i]+h[i])]
S={p['name']:p for p in json.load(open(js))['parts']}
mxv=mxb=mxc=0;bad=[]
for n,s in asm.items:
    p=S.get(n)
    if not p: bad.append((n,'missing')); continue
    dv=abs(vol(s)-p['volume'])/p['volume']; db=max(abs(a-b) for a,b in zip(bb(s),p['bbox']))
    mxv=max(mxv,dv); mxb=max(mxb,db)
    if dv>1e-4 or db>0.02: bad.append((n,'dV%%=%.4f dBbox=%.3f'%(dv*100,db)))
print(con,'source parts',len(asm.items),'STEP parts',len(S),'names equal',{n for n,_ in asm.items}==set(S),'max rel volume diff %.2e'%mxv,'max bbox diff mm %.4f'%mxb)
print('  outside tolerance (0.01% volume, 0.02 mm bbox):',len(bad)); [print('   ',*b) for b in bad]
