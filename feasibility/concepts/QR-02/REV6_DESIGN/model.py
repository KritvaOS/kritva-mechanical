"""REV6 concept assembly generator. Static concept geometry, not a manufacturing release."""
import cadquery as cq
from cadquery import Vector
from pathlib import Path

# ---------- Shared CAD primitives ----------
def box(l,w,h,cx,cy,cz):
    return cq.Workplane('XY').box(l,w,h).translate((cx,cy,cz)).val()

def cylinder_between(a,b,r):
    va, vb = Vector(*a), Vector(*b)
    d = vb.sub(va)
    return cq.Solid.makeCylinder(r, d.Length, va, d.normalized())

def cylinder_axis(center, radius, length, axis='Z'):
    x,y,z = center
    direction = {'X':Vector(1,0,0),'Y':Vector(0,1,0),'Z':Vector(0,0,1)}[axis]
    return cq.Solid.makeCylinder(radius, length, Vector(x,y,z).sub(direction.multiply(length/2)), direction)

def sphere(center,r):
    return cq.Solid.makeSphere(r, Vector(*center), Vector(0,0,1), -90, 90, 360)

def add(asm, parts, shape, name, kind, note=''):
    asm.add(shape, name=name)
    parts.append({'part_id':name,'type':kind,'geometry':'concept solid','material':'TBD_OWNER','manufacturing':'NOT_DEFINED','note':note})
    return shape

def arm_link(asm, parts, start, end, width=38, depth=28, name='LINK'):
    a,b=Vector(*start),Vector(*end)
    d=b.sub(a)
    # Rod centre-line with a rectangular section in the global XZ plane; neutral-pose envelope only.
    mid=a.add(b).multiply(0.5)
    shape=cylinder_between(start,end,min(width,depth)/2)
    add(asm,parts,shape,name,'link / simplified round envelope','Cross-section is a placeholder; no material or strength claim.')

def make_joint(asm, parts, center, radius=28, axis='Y', name='JOINT'):
    """Parametric joint-cartridge visual package; dimensions scale with envelope radius.

    Hole pattern and shaft/bearing sizes are visualization assumptions only. They are
    deliberately tagged as TBD interfaces and must not be used as production dimensions.
    """
    add(asm,parts,sphere(center,radius),name+'_KEEP_OUT_ENVELOPE','joint keep-out / envelope','Overall joint envelope only; exact actuator product not selected. Reference volume for packaging review, not a physical component.')
    # Motor/gearbox shell inside the spherical interface envelope.
    case=cylinder_axis(center,radius*0.74,radius*0.92,axis)
    add(asm,parts,case,name+'_MOTOR_GEARCASE','motor/gearbox case envelope','Scaled visual shell; product housing, thermal limits and mounting are TBD.')
    # Bearing cartridge is an annulus within the case.
    direction={'X':Vector(1,0,0),'Y':Vector(0,1,0),'Z':Vector(0,0,1)}[axis]
    bearing_center=Vector(*center).sub(direction.multiply(radius*0.26))
    outer=cylinder_axis(tuple(bearing_center.toTuple()),radius*0.64,radius*0.18,axis)
    inner=cylinder_axis(tuple(bearing_center.toTuple()),radius*0.34,radius*0.20,axis)
    bearing=outer.cut(inner)
    add(asm,parts,bearing,name+'_BEARING_CARTRIDGE','bearing cartridge envelope','Annular placeholder; bearing type, fit, preload and rating not selected.')
    # Output face flange with an indicative bore and four visual fastening holes.
    face_center=Vector(*center).add(direction.multiply(radius*0.47))
    flange_outer=cylinder_axis(tuple(face_center.toTuple()),radius*0.84,radius*0.14,axis)
    flange_bore=cylinder_axis(tuple(face_center.toTuple()),radius*0.25,radius*0.16,axis)
    flange=flange_outer.cut(flange_bore)
    if axis=='X': u,v=Vector(0,1,0),Vector(0,0,1)
    elif axis=='Y': u,v=Vector(1,0,0),Vector(0,0,1)
    else: u,v=Vector(1,0,0),Vector(0,1,0)
    # Visual pattern centred between the bore (0.25 R) and the flange edge (0.84 R), so no hole breaks an edge.
    hole_offset=radius*(0.25+0.84)/2/2**0.5
    for idx,(su,sv) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)],1):
        hole_ctr=face_center.add(u.multiply(su*hole_offset)).add(v.multiply(sv*hole_offset))
        hole=cylinder_axis(tuple(hole_ctr.toTuple()),radius*0.075,radius*0.18,axis)
        flange=flange.cut(hole)
    add(asm,parts,flange,name+'_OUTPUT_FLANGE','output flange envelope','Four-hole visual pattern only; bolt circle, thread, edge distance and fastener are TBD.')
    # Stepped output shaft stays inside the defined joint keep-out envelope.
    shaft_center=Vector(*center).add(direction.multiply(radius*0.69))
    shaft=cylinder_axis(tuple(shaft_center.toTuple()),radius*0.19,radius*0.50,axis)
    add(asm,parts,shaft,name+'_OUTPUT_SHAFT','output shaft envelope','Scaled shaft placeholder; spline/key, fit, material and allowable torque TBD.')

def add_block(asm,parts, dims, center, name, kind='housing', note=''):
    add(asm,parts,box(*dims,*center),name,kind,note)

# ---------- Per-concept models ----------
def build_qr02():
    asm=cq.Assembly(name='QR-02_Standard_Quadruped')
    parts=[]
    add_block(asm,parts,(350,260,250),(0,0,352.5),'QR02-001_BODY','central body','CONCEPT_TARGET body envelope: 350 × 260 × 250 mm. Body origin at centre.')
    add_block(asm,parts,(250,170,8),(0,0,231.5),'QR02-002_INTERNAL_TRAY','internal tray','Space reservation only; no PCB mounting / thermal interface released.')
    # Front is +X and left is +Y (D-192; confirmed by the owner 2026-12-31).
    for code,sx,sy in [('FL',1,1),('FR',1,-1),('RL',-1,1),('RR',-1,-1)]:
        hip=(sx*140,sy*100,390)
        hip_hfe=(sx*140,sy*100,360)
        knee=(sx*180,sy*140,205)
        foot=(sx*225,sy*210,20)
        make_joint(asm,parts,hip,25,'X',f'QR02-{code}-J1_HAA')
        make_joint(asm,parts,hip_hfe,23,'Y',f'QR02-{code}-J2_HFE')
        arm_link(asm,parts,hip_hfe,knee,38,36,f'QR02-{code}-L1_THIGH')
        make_joint(asm,parts,knee,22,'Y',f'QR02-{code}-J3_KFE')
        arm_link(asm,parts,knee,foot,32,30,f'QR02-{code}-L2_SHANK')
        add_block(asm,parts,(70,60,18),(foot[0],foot[1],9),f'QR02-{code}-FOOT_PAD','replaceable foot pad','Foot-pad outer footprint is 70 × 60 mm; stance envelope target 520 × 480 mm measured to pad edges.')
        add_block(asm,parts,(55,50,28),(hip[0],hip[1],hip[2]+25),f'QR02-{code}-HIP_COVER','joint cover','Simplified cosmetic/service envelope.')
    return asm,parts


if __name__ == "__main__":
    assembly, parts = build_qr02()
    here = Path(__file__).resolve().parent
    assembly.save(str(here / "QR-02_REV6_ASSEMBLY.step"), exportType="STEP")
    solids = [obj.obj for obj in assembly.objects.values() if obj.obj is not None]
    cq.exporters.export(cq.Compound.makeCompound(solids), str(here / "QR-02_REV6_ASSEMBLY.stl"), exportType="STL")
