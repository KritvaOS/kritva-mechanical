import Part,sys,os,FreeCAD
print('FreeCAD','.'.join(FreeCAD.Version()[:3]),'OCC',Part.OCC_VERSION)
for c in ('DA-01','DA-04','QR-02','QR-04'):
    s=Part.Shape(); s.read(f"<CHECKOUT>/repo/feasibility/concepts/{c}/REV6_DESIGN/{c}_REV6_ASSEMBLY.step")
    b=s.BoundBox; bad=0
    for x in s.Solids:
        try: x.check(True)
        except Exception as e: bad+=1
    print(c,'null',s.isNull(),'valid',s.isValid(),'solids',len(s.Solids),'solids failing BOP check',bad,'volume_mm3',round(sum(x.Volume for x in s.Solids),1),'closed',all(x.isClosed() for x in s.Solids),'bbox',[round(v,3) for v in (b.XMin,b.XMax,b.YMin,b.YMax,b.ZMin,b.ZMax)])
print('DONE')
