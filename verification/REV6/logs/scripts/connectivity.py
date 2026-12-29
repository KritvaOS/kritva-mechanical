"""Which physical solids touch? Read-only. usage: connectivity.py <repo_root> <concept>"""
import sys,itertools,cadquery as cq,json
root,con=sys.argv[1:3]
a=cq.Assembly.importStep(f'{root}/feasibility/concepts/{con}/REV6_DESIGN/{con}_REV6_ASSEMBLY.step')
S={}
for n,o in a.objects.items():
    if o.obj is not None:
        s=o.obj if isinstance(o.obj,cq.Shape) else o.obj.val(); nm=n.split('/')[-1]
        if 'KEEP_OUT' in nm or 'RESERVATION' in nm: continue
        loc=a.findLocation(n) if hasattr(a,'findLocation') else o.loc
        S[nm]=s.moved(o.loc) 
B={k:v.BoundingBox() for k,v in S.items()}
par={k:k for k in S}
def f(x):
    while par[x]!=x: x=par[x]
    return x
def gap(p,q): return max(0,*[max(getattr(p,c+'min')-getattr(q,c+'max'),getattr(q,c+'min')-getattr(p,c+'max')) for c in 'xyz'])
for p,q in itertools.combinations(S,2):
    if f(p)!=f(q) and gap(B[p],B[q])<=0.01 and S[p].distance(S[q])<=0.01: par[f(p)]=f(q)
G={}
for k in S: G.setdefault(f(k),[]).append(k)
G=sorted(G.values(),key=len,reverse=True); print(con,'physical solids',len(S),'connected groups (gap <= 0.01 mm):',len(G))
for i,g in enumerate(G):
    if i==0: base=g
    o=min((S[x].distance(S[y]),x,y) for j,h in enumerate(G) if j!=i for x in g for y in h) if len(G)>1 else None
    print('  group',i+1,len(g),'solids',g if len(g)<7 else g[:3]+['...']+g[-2:],'| nearest other group:',o and (round(o[0],2),o[1],o[2]))
