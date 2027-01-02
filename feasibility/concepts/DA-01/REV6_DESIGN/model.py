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
def build_da01():
    asm=cq.Assembly(name='DA-01_Fixed_Tabletop_Dual_Arm')
    parts=[]
    # Front is +X and left is +Y (D-192; confirmed by the owner 2026-12-31).
    # Base target: 300 mm wide (Y) x 250 mm deep (X). The enclosure and cover keep their 30 and 35 mm margins to it.
    add_block(asm,parts,(250,300,12),(0,0,12/2),'DA01-001_BASE_PLATE','base plate','CONCEPT_TARGET plan envelope; thickness is assumed for visual layout only.')
    add_block(asm,parts,(190,240,215),(0,0,12+215/2),'DA01-002_CENTRAL_ENCLOSURE','central enclosure','Concept electronics volume; internal board and thermal package not defined.')
    add_block(asm,parts,(180,230,8),(0,0,12+215+4),'DA01-003_TOP_COVER','cover','Concept cover surface; fasteners and access not defined.')
    # Electronics reservation only, deliberately not a PCB mounting pattern.
    add_block(asm,parts,(100,150,18),(0,0,12+65),'DA01-004_ELECTRONICS_RESERVATION','reservation only','Illustrative volume; not a board outline or mounting interface.')
    shoulder_z=292
    for side,sgn in [('L',1),('R',-1)]:
        y0=sgn*105
        make_joint(asm,parts,(0,y0,shoulder_z),31,'Z',f'DA01-{side}-J1_SHOULDER')
        p1=(0,sgn*255,shoulder_z)
        arm_link(asm,parts,(0,y0,shoulder_z),p1,42,30,f'DA01-{side}-A1_UPPER_ARM')
        make_joint(asm,parts,p1,28,'X',f'DA01-{side}-J2_ELBOW')
        p2=(0,sgn*405,shoulder_z)
        arm_link(asm,parts,p1,p2,36,28,f'DA01-{side}-A2_FOREARM')
        make_joint(asm,parts,p2,23,'Y',f'DA01-{side}-J3_WRIST')
        add_block(asm,parts,(45,30,28),(0,sgn*420,shoulder_z),f'DA01-{side}-TOOL_FLANGE','tool flange','Placeholder; gripper interface unresolved.')
        add_block(asm,parts,(65,40,42),(0,sgn*435,shoulder_z),f'DA01-{side}-OPTIONAL_GRIPPER','optional end-effector','Optional illustrative volume; reach datum at 350 mm from shoulder is the tool tip; gripper body not an approved part.')
    # Optional sensor mast.
    add_block(asm,parts,(22,22,145),(0,0,307.5),'DA01-OPTIONAL-MAST','optional mast','Optional, artwork-level configuration. Stands on the top cover; section and fixing TBD.')
    add_block(asm,parts,(70,48,20),(0,0,390),'DA01-OPTIONAL-CAMERA','optional camera','Placeholder sensor envelope; top at 400 mm; no model selected.')
    return asm,parts


if __name__ == "__main__":
    assembly, parts = build_da01()
    here = Path(__file__).resolve().parent
    assembly.save(str(here / "DA-01_REV6_ASSEMBLY.step"), exportType="STEP")
    solids = [obj.obj for obj in assembly.objects.values() if obj.obj is not None]
    cq.exporters.export(cq.Compound.makeCompound(solids), str(here / "DA-01_REV6_ASSEMBLY.stl"), exportType="STL")
