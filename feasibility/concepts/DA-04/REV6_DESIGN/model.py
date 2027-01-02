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
def build_da04():
    asm=cq.Assembly(name='DA-04_Humanoid_Mobile_Dual_Arm')
    parts=[]
    # Front is +X and left is +Y (D-192; confirmed by the owner 2026-12-31).
    # Base target: 500 mm wide (Y) x 600 mm long (X). Wheels, drive ends and bays keep their distance
    # from the chassis ends and sides; plates and torso swap X and Y.
    # 4-wheel chassis; two drive groups (left and right) shown as external drive envelopes.
    add_block(asm,parts,(600,500,120),(0,0,145),'DA04-001_MOBILE_CHASSIS','mobile chassis','CONCEPT_TARGET base plan 500 × 600 mm; height/placement assumed for visualization.')
    add_block(asm,parts,(520,440,10),(0,0,210),'DA04-002_UPPER_DECK','chassis deck','Deck interface not dimensionally released.')
    for sx in [-1,1]:
        # Two wheels per side, shared left/right drive channels. Wheel axis along global Y.
        for fx in [-1,1]:
            x=fx*265; y=sx*220; z=72
            wheel=cylinder_axis((x,y,z),72,42,'Y')
            add(asm,parts,wheel,f'DA04-WHEEL-{"L" if sx>0 else "R"}-{"F" if fx>0 else "R"}','wheel envelope','Diameter, width, tread, bearing and load rating are assumptions / TBD.')
            add_block(asm,parts,(90,68,75),(x,y-sx*30,z),f'DA04-DRIVE-END-{sx}-{fx}','drive end envelope','Four wheels grouped into two side drive channels; exact motor/gearbox data TBD.')
        add_block(asm,parts,(250,100,85),(0,sx*155,150),f'DA04-{sx}-SIDE_DRIVE_BAY','drive bay','Two drive channels total; braking and feedback interfaces TBD.')
    add_block(asm,parts,(250,400,650),(0,0,610),'DA04-003_TORSO','torso assembly','Concept torso width 400 mm; vertical placement is an assumed neutral arrangement.')
    add_block(asm,parts,(205,330,18),(0,0,278),'DA04-004_TORSO_BASE_PLATE','torso base plate','Interface to mobile chassis is provisional.')
    # Fills the gap between the deck (z=215) and the torso base plate (z=269) on the plate footprint.
    add_block(asm,parts,(205,330,54),(0,0,242),'DA04-007_TORSO_SUPPORT','torso support envelope','Placeholder for the load path from torso to chassis; section, material, fasteners and strength TBD.')
    # fixed head / no pan.
    add_block(asm,parts,(180,160,70),(0,0,970),'DA04-005_NECK_FIXED','fixed neck','Head pan DOF excluded from current study baseline.')
    add_block(asm,parts,(180,160,180),(0,0,1090),'DA04-006_FIXED_HEAD','fixed head housing','Top at 1180 mm; sensor package optional / unresolved.')
    add_block(asm,parts,(90,70,20),(0,0,1190),'DA04-OPTIONAL_SENSOR_MOUNT','optional sensor mount','Sensor mount provision only; no camera selected; top at 1200 mm.')
    # arms extend laterally in neutral pose; 450 mm shoulder-to-tool each side.
    shoulder_z=800
    for side,sgn in [('L',1),('R',-1)]:
        y0=sgn*200
        make_joint(asm,parts,(0,y0,shoulder_z),33,'Z',f'DA04-{side}-J1_SHOULDER_YAW')
        p1=(0,sgn*400,shoulder_z)
        arm_link(asm,parts,(0,y0,shoulder_z),p1,45,34,f'DA04-{side}-A1_UPPER_ARM')
        make_joint(asm,parts,p1,30,'X',f'DA04-{side}-J2_SHOULDER_PITCH')
        p2=(0,sgn*600,shoulder_z)
        arm_link(asm,parts,p1,p2,40,32,f'DA04-{side}-A2_FOREARM')
        make_joint(asm,parts,p2,26,'X',f'DA04-{side}-J3_ELBOW_PITCH')
        add_block(asm,parts,(48,40,34),(0,sgn*620,shoulder_z),f'DA04-{side}-A3_WRIST_LINK','wrist link','Static neutral pose; wrist axis is shown, not kinematically constrained.')
        make_joint(asm,parts,(0,sgn*620,shoulder_z),22,'Y',f'DA04-{side}-J4_WRIST_PITCH')
        add_block(asm,parts,(72,40,34),(0,sgn*640,shoulder_z),f'DA04-{side}-TOOL_FLANGE','tool flange','End-effector datum at 450 mm from shoulder; flange envelope is illustrative only.')
    return asm,parts


if __name__ == "__main__":
    assembly, parts = build_da04()
    here = Path(__file__).resolve().parent
    assembly.save(str(here / "DA-04_REV6_ASSEMBLY.step"), exportType="STEP")
    solids = [obj.obj for obj in assembly.objects.values() if obj.obj is not None]
    cq.exporters.export(cq.Compound.makeCompound(solids), str(here / "DA-04_REV6_ASSEMBLY.stl"), exportType="STL")
