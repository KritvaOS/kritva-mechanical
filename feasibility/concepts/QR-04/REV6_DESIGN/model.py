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
def build_qr04():
    asm=cq.Assembly(name='QR-04_Agile_Long_Leg_Quadruped')
    parts=[]
    add_block(asm,parts,(450,280,320),(0,0,600),'QR04-001_BODY','central body','CONCEPT_TARGET body envelope: 450 × 280 × 320 mm; body centre z=600 mm chosen for neutral layout.')
    add_block(asm,parts,(330,190,10),(0,0,445),'QR04-002_INTERNAL_TRAY','internal tray','Space reservation only; exact board outline and mount pattern TBD.')
    # Front is +X and left is +Y (D-192; confirmed by the owner 2026-12-31).
    for code,sx,sy in [('FL',1,1),('FR',1,-1),('RL',-1,1),('RR',-1,-1)]:
        hip=(sx*170,sy*100,630)
        hip_hfe=(sx*170,sy*100,600)
        knee=(sx*225,sy*170,300)
        foot=(sx*275,sy*230,20)
        make_joint(asm,parts,hip,26,'X',f'QR04-{code}-J1_HAA')
        make_joint(asm,parts,hip_hfe,23,'Y',f'QR04-{code}-J2_HFE')
        arm_link(asm,parts,hip_hfe,knee,40,38,f'QR04-{code}-L1_THIGH')
        make_joint(asm,parts,knee,24,'Y',f'QR04-{code}-J3_KFE')
        arm_link(asm,parts,knee,foot,34,32,f'QR04-{code}-L2_SHANK')
        add_block(asm,parts,(70,60,20),(foot[0],foot[1],10),f'QR04-{code}-FOOT_PAD','replaceable foot pad','Outer pad footprint 620 × 520 mm across the four stance extremities; pad material/contact TBD.')
    add_block(asm,parts,(120,90,55),(0,0,787.5),'QR04-OPTIONAL_SENSOR_POD','optional sensor pod','RGB-D/IMU option envelope only; no sensor part selected.')
    return asm,parts

BUILDERS={}
MODEL_META={
'DA-01':{'label':'Fixed tabletop dual-arm','channels':6,'optional_channels':2,'reported_envelope_mm':'911 × 250 × 387 (rendered view; axis/datum not independently established)','assumptions':'300 × 250 base, 350 mm reach per arm and 400 mm height are artwork targets. Assumed 150 + 150 mm link centres plus 50 mm wrist/tool reach produce 350 mm from shoulder datum to tool tip. With 210 mm shoulder spacing the outboard full-span envelope is about 910 mm, not the printed 700 mm overall-width target; owner must reconcile this conflict.'},
'QR-02':{'label':'Standard quadruped','channels':12,'optional_channels':0,'reported_envelope_mm':'478 × 518 × 477 (rendered view; X/Y remap not independently established)','assumptions':'Body target 350 × 260 × 250 mm; leg-extended outer-footprint target 520 × 480 mm. Foot pads are 70 × 60 mm with centres at ±225 × ±210 mm so outer edges align to the target; link sections and joint spacing are assumed.'},
'DA-04':{'label':'Humanoid mobile dual-arm','channels':10,'optional_channels':2,'reported_envelope_mm':'1,588 × 610 × 1,165 (rendered view; axis/datum not independently established)','assumptions':'500 × 600 mm base, 1,200 mm height, 400 mm torso width and 450 mm reach per arm. Four wheels are grouped into left/right drive channels. Assumed shoulder separation is 400 mm, so fully outboard 450 mm reaches produce about 1,300 mm span, not the 1,200 mm target; datum/configuration needs owner confirmation.'},
'QR-04':{'label':'Agile long-leg quadruped','channels':12,'optional_channels':0,'reported_envelope_mm':'512 × 617 × 801 (rendered view; axis mapping not independently established)','assumptions':'450 × 280 × 320 mm body target; 620 × 520 mm leg-extended outer-footprint target. 70 × 60 mm pads are centred at ±275 × ±230 mm. Vertical envelope emerges from assumed neutral geometry and is not a source target.'}}



if __name__ == "__main__":
    assembly, parts = build_qr04()
    here = Path(__file__).resolve().parent
    assembly.save(str(here / "QR-04_REV6_ASSEMBLY.step"), exportType="STEP")
    solids = [obj.obj for obj in assembly.objects.values() if obj.obj is not None]
    cq.exporters.export(cq.Compound.makeCompound(solids), str(here / "QR-04_REV6_ASSEMBLY.stl"), exportType="STL")
