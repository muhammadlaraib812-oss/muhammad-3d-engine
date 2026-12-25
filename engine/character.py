"""Blocky character with real limb pivots. Every joint is an Empty you can keyframe:
root, torso, head, arm_l/arm_r (shoulder), fore_l/fore_r (elbow), leg_l/leg_r (hip), shin_l/shin_r (knee)."""
import bpy, math
def empty(name,loc,parent=None):
    o=bpy.data.objects.new(name,None); o.location=loc; bpy.context.collection.objects.link(o)
    if parent:o.parent=parent
    return o
def box(name,loc,scale,material,parent=None,bevel=.03):
    bpy.ops.mesh.primitive_cube_add(location=loc); o=bpy.context.object; o.name=name; o.scale=scale
    if bevel:
        m=o.modifiers.new('bev','BEVEL'); m.width=bevel; m.segments=3
    o.data.materials.append(material)
    if parent:o.parent=parent
    return o
def sphere(name,loc,scale,material,parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale; bpy.ops.object.shade_smooth()
    o.data.materials.append(material)
    if parent:o.parent=parent
    return o
def build_character(name,P,shadow=False,loc=(0,0,0)):
    skin=P['shadow'] if shadow else P['skin']; shirt=P['shadow'] if shadow else P['shirt']
    pants=P['shadow'] if shadow else P['pants']; hair=P['shadow'] if shadow else P['hair']
    root=empty(name+'_root',loc)
    torso=empty(name+'_torso',(0,0,1.05),root)
    box(name+'_body',(0,0,0.25),(.34,.22,.42),shirt,torso,.08)
    head=empty(name+'_head',(0,0,0.85),torso)
    box(name+'_skull',(0,0,0.28),(.34,.32,.34),skin,head,.12)
    box(name+'_hair',(0,0.03,0.58),(.36,.34,.14),hair,head,.06)
    if not shadow:
        from .materials import mat
        face=mat(name+'_face',(1,1,1),.6,tex='face_smile.png')
        bpy.ops.mesh.primitive_plane_add(location=(0,-0.325,0.28),rotation=(math.radians(90),0,math.radians(180)))
        f=bpy.context.object; f.name=name+'_faceplane'; f.scale=(.3,.3,1); f.data.materials.append(face); f.parent=head
    joints={'root':root,'torso':torso,'head':head}
    for side,sx in (('l',-1),('r',1)):
        sh=empty(f'{name}_arm_{side}',(sx*0.42,0,0.55),torso)
        box(f'{name}_upperarm_{side}',(sx*0.05,0,-0.22),(.11,.11,.26),shirt,sh,.05)
        el=empty(f'{name}_fore_{side}',(sx*0.08,0,-0.45),sh)
        box(f'{name}_forearm_{side}',(0,0,-0.18),(.10,.10,.22),skin,el,.05)
        sphere(f'{name}_hand_{side}',(0,0,-0.42),(.11,.11,.11),skin,el)
        hip=empty(f'{name}_leg_{side}',(sx*0.18,0,1.0),root)
        box(f'{name}_thigh_{side}',(0,0,-0.24),(.14,.14,.28),pants,hip,.05)
        knee=empty(f'{name}_shin_{side}',(0,0,-0.5),hip)
        box(f'{name}_shinmesh_{side}',(0,0,-0.2),(.12,.12,.24),pants,knee,.05)
        box(f'{name}_shoe_{side}',(0,-0.06,-0.45),(.13,.2,.08),P['shadow'] if shadow else P['shoe'],knee,.04)
        joints[f'arm_{side}']=sh; joints[f'fore_{side}']=el; joints[f'leg_{side}']=hip; joints[f'shin_{side}']=knee
    return joints
