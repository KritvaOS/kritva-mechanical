"""Read-only inspection of one submitted STEP assembly. Builds and saves no design geometry.
usage: step_check.py <repo_root> <concept> <out.json>"""
import sys,json,csv,re,hashlib,struct,itertools,time
import numpy as np
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TDocStd import TDocStd_Document
from OCP.TCollection import TCollection_ExtendedString
from OCP.XCAFDoc import XCAFDoc_DocumentTool,XCAFDoc_ShapeTool
from OCP.TDF import TDF_LabelSequence,TDF_Label
from OCP.TDataStd import TDataStd_Name
from OCP.IFSelect import IFSelect_RetDone
import cadquery as cq
root,con,out=sys.argv[1:4]
d=f'{root}/feasibility/concepts/{con}'; sp=f'{d}/REV6_DESIGN/{con}_REV6_ASSEMBLY.step'
raw=open(sp,'rb').read(); txt=raw.decode('latin1')
R={'concept':con,'step_sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)}
R['header']=re.findall(r"FILE_NAME\((.*?)\);|FILE_SCHEMA\((.*?)\);",txt[:4000],re.S)
R['length_units']=sorted(set(re.findall(r"SI_UNIT\(\s*(\.\w+\.)\s*,\s*\.METRE\.\s*\)",txt)))
doc=TDocStd_Document(TCollection_ExtendedString('x')); rd=STEPCAFControl_Reader(); rd.SetNameMode(True)
st=rd.ReadFile(sp); R['read_done']=st==IFSelect_RetDone; R['transfer']=bool(rd.Transfer(doc))
stool=XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
def nm(l):
    a=TDataStd_Name(); return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(),a) else None
parts=[]
def walk(l,loc):
    if XCAFDoc_ShapeTool.IsAssembly_s(l):
        cs=TDF_LabelSequence(); XCAFDoc_ShapeTool.GetComponents_s(l,cs)
        for i in range(1,cs.Length()+1):
            c=cs.Value(i); ref=TDF_Label(); XCAFDoc_ShapeTool.GetReferredShape_s(c,ref)
            L=loc.Multiplied(XCAFDoc_ShapeTool.GetLocation_s(c)); 
            if XCAFDoc_ShapeTool.IsAssembly_s(ref): walk(ref,L)
            else: parts.append((nm(ref),nm(c),XCAFDoc_ShapeTool.GetShape_s(ref).Moved(L)))
    else: parts.append((nm(l),None,XCAFDoc_ShapeTool.GetShape_s(l).Moved(loc)))
fr=TDF_LabelSequence(); stool.GetFreeShapes(fr)
from OCP.TopLoc import TopLoc_Location
R['free_shapes']=[nm(fr.Value(i)) for i in range(1,fr.Length()+1)]
for i in range(1,fr.Length()+1): walk(fr.Value(i),TopLoc_Location())
P=[];S={}
for n,cn,s in parts:
    sh=cq.Shape.cast(s); so=sh.Solids(); b=sh.BoundingBox(tolerance=1e-4) if False else sh.BoundingBox()
    cyl=[]
    for f in sh.Faces():
        if f.geomType()=='CYLINDER':
            c=f._geomAdaptor().Cylinder(); a=c.Axis(); cyl.append(([round(x,4) for x in (a.Location().X(),a.Location().Y(),a.Location().Z())],[round(x,4) for x in (a.Direction().X(),a.Direction().Y(),a.Direction().Z())],round(c.Radius(),4)))
    key=n if n not in S else n+'#dup'
    S[key]=sh
    P.append(dict(name=n,null=s.IsNull(),valid=bool(sh.isValid()),type=sh.ShapeType(),solids=len(so),closed=all(x.Closed() for x in sh.Shells()),faces=len(sh.Faces()),volume=sh.Volume(),centre=[round(x,4) for x in sh.Center().toTuple()],bbox=[round(x,3) for x in (b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax)],cyl=cyl))
R['parts']=P; R['n_parts']=len(P); R['n_solids']=sum(p['solids'] for p in P); R['all_valid']=all(p['valid'] for p in P); R['any_null']=any(p['null'] for p in P); R['all_positive_volume']=all(p['volume']>0 for p in P); R['all_closed']=all(p['closed'] for p in P)
bb=np.array([p['bbox'] for p in P]); R['bbox']=[float(bb[:,0].min()),float(bb[:,1].max()),float(bb[:,2].min()),float(bb[:,3].max()),float(bb[:,4].min()),float(bb[:,5].max())]
R['size']=[round(R['bbox'][2*i+1]-R['bbox'][2*i],3) for i in range(3)]; R['sum_volume']=sum(p['volume'] for p in P)
names=[p['name'] for p in P]; reg=[r['part_id'] for r in csv.DictReader(open(f'{d}/REV6_DESIGN/PART_REGISTER.csv'))]
R['register_vs_step']={'register_only':sorted(set(reg)-set(names)),'step_only':sorted(set(names)-set(reg)),'register_rows':len(reg),'duplicate_names':len(names)-len(set(names))}
# STL
b=open(sp[:-5]+'.stl','rb').read(); n=struct.unpack('<I',b[80:84])[0]
a=np.frombuffer(b[84:],dtype=np.dtype([('n','<3f4'),('v','<9f4'),('a','<u2')]),count=n)['v'].reshape(-1,3,3).astype(float)
R['stl']={'sha256':hashlib.sha256(b).hexdigest(),'triangles':n,'size_ok':len(b)==84+50*n,'bbox':[round(float(x),3) for k in range(3) for x in (a[:,:,k].min(),a[:,:,k].max())],'signed_volume':float(np.einsum('ij,ij->i',a[:,0],np.cross(a[:,1],a[:,2])).sum()/6)}
# static interference between non-reservation solids (measured only, nothing saved)
skip=('KEEP_OUT','RESERVATION'); I=[]; t=time.time()
ks=[k for k in S if not any(s in k for s in skip)]
bbd={p['name']:p['bbox'] for p in P}
def ov(p,q): return all(min(p[2*i+1],q[2*i+1])-max(p[2*i],q[2*i])>1e-3 for i in range(3))
for p,q in itertools.combinations(ks,2):
    if ov(bbd[p],bbd[q]):
        v=S[p].intersect(S[q]).Volume()
        if v>0.5: I.append([p,q,round(v,1)])
R['static_overlaps']=sorted(I,key=lambda x:-x[2]); R['overlap_seconds']=round(time.time()-t,1)
json.dump(R,open(out,'w'),indent=1)
print(con,'read',R['read_done'],'transfer',R['transfer'],'schema/header',R['header'],'units',R['length_units'])
print(' parts',R['n_parts'],'solids',R['n_solids'],'null',R['any_null'],'valid',R['all_valid'],'closed',R['all_closed'],'vol>0',R['all_positive_volume'])
print(' bbox',R['bbox'],'size',R['size'],'sum volume mm3',round(R['sum_volume'],1)); print(' register',R['register_vs_step']); print(' stl',R['stl']); print(' overlaps',len(I),'in',R['overlap_seconds'],'s'); [print('  ',*x) for x in R['static_overlaps'][:400]]
