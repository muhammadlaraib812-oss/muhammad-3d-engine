"""v4 character: better proportions/detail + expression faces + lip-sync mouth +
brows, finger joints (hand poses), hair tufts / shirt hem / scarf (secondary
motion), held props (apple/cup/ball). Every joint is an Empty you can keyframe:
root, torso, head, arm/fore/hand, finger_* (3 per hand), leg/shin,
hair_0..2, hem, scarf, brow_l/r, mouth."""
import bpy, math, os
def empty(name,loc,parent=None):
    o=bpy.data.objects.new(name,None); o.location=loc; bpy.context.collection.objects.link(o)
    if parent:o.parent=parent
    return o
def box(name,loc,scale,material,parent=None,bevel=.03):
    bpy.ops.mesh.primitive_cube_add(location=loc); o=bpy.context.object; o.name=name; o.scale=scale
    if bevel:
        m=o.modifiers.new('bev','BEVEL'); m.width=bevel; m.segments=2  # v9: 3-seg bevel on 300+ boxes stalled software-GL
    o.data.materials.append(material)
    if parent:o.parent=parent
    return o
def sphere(name,loc,scale,material,parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,location=loc)  # v9 smoother than v8 20x14, CPU-safe  # v9 smoother spheres
    o=bpy.context.object; o.name=name; o.scale=scale; bpy.ops.object.shade_smooth()
    o.data.materials.append(material)
    if parent:o.parent=parent
    return o
EXPRESSIONS=('smile','happy','surprise','sleep')
def build_character(name,P,shadow=False,loc=(0,0,0)):
    skin=P['shadow'] if shadow else P['skin']; shirt=P['shadow'] if shadow else P['shirt']
    pants=P['shadow'] if shadow else P['pants']; hair=P['shadow'] if shadow else P['hair']
    root=empty(name+'_root',loc)
    torso=empty(name+'_torso',(0,0,1.02),root)
    # v4 proportions: tapered torso (chest+waist), hips, neck, shoulders
    box(name+'_chest',(0,0,0.34),(.35,.23,.30),shirt,torso,.09)
    box(name+'_waist',(0,0,0.02),(.30,.20,.16),shirt,torso,.07)
    box(name+'_hips',(0,0,-0.12),(.31,.21,.10),pants,torso,.06)
    box(name+'_belt',(0,0,-0.03),(.315,.215,.035),P['shadow'] if shadow else P['yellow'],torso,.02)
    sphere(name+'_neck',(0,0,0.66),(.11,.11,.12),skin,torso)
    hem=empty(name+'_hem',(0,0.10,-0.10),torso)  # shirt hem flap, secondary motion
    box(name+'_hemmesh',(0,0.06,-0.10),(.30,.05,.13),shirt,hem,.03)
    scarf=empty(name+'_scarf',(0,0.16,0.62),torso)  # scarf tail, secondary motion
    if not shadow:
        box(name+'_scarfmesh',(0,0.05,-0.22),(.10,.04,.26),P['red'],scarf,.03)
        box(name+'_scarfband',(0,-0.02,0.02),(.20,.20,.07),P['red'],torso,.05)
    if not shadow:  # v6 outfit detail: collar, buttons, pocket, stripe
        box(name+'_collar',(0,-0.10,0.58),(.20,.14,.06),P['teal'],torso,.03)
        for i,bz in enumerate((0.42,0.28,0.14)):
            sphere(f'{name}_button{i}',(0,-0.245,bz),(.035,.02,.035),P['yellow'],torso)
        box(name+'_pocket',(0.18,-0.22,0.30),(.09,.03,.11),P['teal'],torso,.02)
        box(name+'_stripe',(0,-0.235,-0.02),(.31,.02,.05),P['red'],torso,.01)
    head=empty(name+'_head',(0,0,0.78),torso)
    box(name+'_skull',(0,0,0.32),(.38,.35,.38),skin,head,.15)  # v8 chibi bigger head
    box(name+'_jaw',(0,-0.03,0.02),(.28,.27,.10),skin,head,.06)
    sphere(name+'_nose',(0,-0.37,0.28),(.05,.045,.05),skin,head)
    for sx in (-1,1):
        sphere(name+'_ear',(sx*0.36,0,0.30),(.06,.08,.10),skin,head)
        if not shadow:
            pass  # v9 no 3D cheek spheres (double-cheek with texture blush)
    box(name+'_haircap',(0,0.04,0.66),(.40,.37,.16),hair,head,.08)
    if not shadow: box(name+'_hairshine',(-0.14,-0.18,0.76),(.16,.16,.05),P['yellow'],head,.03)
    box(name+'_fringe',(0,-0.26,0.58),(.34,.10,.12),hair,head,.05)
    for sx in (-1,1):  # v6 hair side panels
        box(name+'_hairside',(sx*0.34,0.02,0.42),(.08,.30,.28),hair,head,.04)
    joints={'root':root,'torso':torso,'head':head,'hem':hem,'scarf':scarf}
    for i,dx in enumerate((-0.2,0.0,0.2)):  # hair tufts, secondary motion
        tuft=empty(f'{name}_hair_{i}',(dx,0.05,0.72),head)
        box(f'{name}_tuftmesh_{i}',(0,0.03,0.10),(.09,.09,.13),hair,tuft,.04)
        joints[f'hair_{i}']=tuft
    # brows + lip-sync mouth (dark ellipse, scale = openness)
    for side,sx in (('l',-1),('r',1)):
        brow=empty(f'{name}_brow_{side}',(sx*0.16,-0.372,0.50),head)
        if not shadow:
            box(f'{name}_browmesh_{side}',(0,0,0),(.10,.02,.025),hair,brow,.01)
        joints[f'brow_{side}']=brow
    mouth=empty(name+'_mouth',(0,-0.395,0.12),head)
    if not shadow:
        from .materials import mat
        sphere(name+'_mouthmesh',(0,0,0),(.10,.035,.06),mat(name+'_mouthmat',(0.35,0.08,0.10),.5,bump=0),mouth)
    mouth.scale=(0.001,0.001,0.001)
    joints['mouth']=mouth
    # expression face planes (switch by scale keyframes in movements.py)
    faces={}; eyes={}
    if not shadow:
        from .materials import mat
        for expr in EXPRESSIONS:  # v9 separate 2048px base + eyes layers (blink = eyes only)
            for layer,y,store in (('face',-0.368,faces),('eyes',-0.376,eyes)):
                m=mat(f'{name}_{layer}_{expr}',(1,1,1),.6,tex=f'{layer}_{expr}.png',bump=0)
                bpy.ops.mesh.primitive_plane_add(location=(0,y,0.32),
                    rotation=(math.radians(90),0,math.radians(180)))
                f=bpy.context.object; f.name=f'{name}_{layer}_{expr}'
                s=0.34 if expr=='smile' else 0.001
                f.scale=(s,s,1); f.data.materials.append(m); f.parent=head
                store[expr]=f
    else:  # shadow: glowing eyes, expression via eye scale
        for sx in (-1,1):
            e=sphere(name+'_eye',(sx*0.15,-0.33,0.38),(.055,.03,.085),P['yellow'],head)
            faces.setdefault('eyes',[]).append(e)
    joints['_faces']=faces; joints['_eyes']=eyes
    for side,sx in (('l',-1),('r',1)):
        sphere(f'{name}_shoulder_{side}',(sx*0.40,0,0.52),(.13,.13,.13),shirt,torso)
        sh=empty(f'{name}_arm_{side}',(sx*0.42,0,0.52),torso)
        box(f'{name}_upperarm_{side}',(sx*0.04,0,-0.20),(.11,.11,.24),shirt,sh,.05)
        el=empty(f'{name}_fore_{side}',(sx*0.07,0,-0.42),sh)
        sphere(f'{name}_elbow_{side}',(0,0,0),(.10,.10,.10),skin,el)
        box(f'{name}_forearm_{side}',(0,0,-0.17),(.095,.095,.21),skin,el,.05)
        box(f'{name}_cuffarm_{side}',(0,0,-0.05),(.115,.115,.07),P['teal'] if not shadow else shirt,el,.03)  # v8 sleeve cuff
        hand=empty(f'{name}_hand_{side}',(0,0,-0.38),el)
        sphere(f'{name}_wrist_{side}',(0,0,0.01),(.085,.075,.085),skin,hand)  # v9 wrist joint
        sphere(f'{name}_palm_{side}',(0,0,-0.05),(.115,.065,.115),skin,hand)
        # v9 real hand: 4 fingers + thumb, each 2 segments + knuckle + nail
        for fi,(fx,flen) in enumerate(((-0.082,.105),(-0.028,.125),(0.028,.115),(0.082,.09))):
            fg=empty(f'{name}_finger_{side}{fi}',(fx,-0.01,-0.14),hand)
            sphere(f'{name}_knuckle_{side}{fi}',(0,0,0),(.034,.034,.034),skin,fg)
            box(f'{name}_fingermesh_{side}{fi}',(0,0,-flen/2),(.030,.030,flen/2),skin,fg,.014)
            tip=empty(f'{name}_fingertip_{side}{fi}',(0,0,-flen),fg)
            box(f'{name}_tipmesh_{side}{fi}',(0,0,-0.038),(.027,.027,.042),skin,tip,.013)
            box(f'{name}_nail_{side}{fi}',(0,-0.028,-0.055),(.022,.008,.030),P['pink'] if not shadow else skin,tip,.006)
            joints[f'finger_{side}{fi}']=fg; joints[f'fingertip_{side}{fi}']=tip
        thumb=empty(f'{name}_finger_{side}4',(-sx*0.105,-0.035,-0.06),hand)
        box(f'{name}_thumbmesh_{side}',(0,0,-0.05),(.034,.034,.055),skin,thumb,.015)
        ttip=empty(f'{name}_fingertip_{side}4',(0,0,-0.10),thumb)
        box(f'{name}_thumbtip_{side}',(0,0,-0.035),(.030,.030,.040),skin,ttip,.014)
        box(f'{name}_thumbnail_{side}',(0,-0.030,-0.05),(.024,.008,.028),P['pink'] if not shadow else skin,ttip,.006)
        joints[f'finger_{side}4']=thumb; joints[f'fingertip_{side}4']=ttip
        joints[f'hand_{side}']=hand
        hip=empty(f'{name}_leg_{side}',(sx*0.18,0,0.95),root)
        box(f'{name}_thigh_{side}',(0,0,-0.23),(.14,.14,.27),pants,hip,.05)
        knee=empty(f'{name}_shin_{side}',(0,0,-0.48),hip)
        sphere(f'{name}_knee_{side}',(0,0,0),(.11,.11,.11),pants,knee)
        box(f'{name}_shinmesh_{side}',(0,0,-0.19),(.115,.115,.23),pants,knee,.05)
        sphere(f'{name}_ankle_{side}',(0,0,-0.42),(.09,.09,.09),skin,knee)  # v9 ankle joint
        foot=empty(f'{name}_foot_{side}',(0,0,-0.42),knee); joints[f'foot_{side}']=foot
        box(f'{name}_shoe_{side}',(0,-0.07,-0.01),(.13,.21,.08),P['shadow'] if shadow else P['shoe'],foot,.04)
        box(f'{name}_sole_{side}',(0,-0.07,-0.08),(.135,.22,.025),P['white'] if not shadow else P['shadow'],foot,.01)
        box(f'{name}_lace_{side}',(0,-0.16,0.075),(.09,.10,.02),P['white'] if not shadow else P['shadow'],foot,.01)
        sphere(f'{name}_shoetoe_{side}',(0,-0.26,-0.02),(.12,.08,.07),P['white'] if not shadow else P['shadow'],foot)
        cyl_cuff=None
        box(f'{name}_cuff_{side}',(0,0,-0.34),(.125,.125,.06),P['teal'] if not shadow else P['shadow'],knee,.02)  # v6 pant cuff
        joints[f'arm_{side}']=sh; joints[f'fore_{side}']=el; joints[f'leg_{side}']=hip; joints[f'shin_{side}']=knee
    # held props on right hand (scale 0 = hidden, movements show them)
    props={}
    hand_r=joints['hand_r']
    apple=sphere(name+'_prop_apple',(0,-0.05,-0.16),(.11,.11,.11),P['red'],hand_r)
    cup=empty(name+'_prop_cup',(0,-0.05,-0.14),hand_r)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16,radius=.09,depth=.18,location=(0,0,0))
    cm=bpy.context.object; cm.name=name+'_cupmesh'; cm.data.materials.append(P['teal']); cm.parent=cup
    ball=sphere(name+'_prop_ball',(0,-0.05,-0.18),(.14,.14,.14),P['yellow'],hand_r)
    for k,o in (('apple',apple),('cup',cup),('ball',ball)):
        o.scale=(0.001,0.001,0.001); props[k]=o
    # world ball for throw arcs
    tb=sphere(name+'_throw_ball',(0,0,-5),(.14,.14,.14),P['yellow'])
    tb.scale=(0.001,0.001,0.001); props['throw_ball']=tb
    # v8 fake contact shadow (real ray shadows too slow in software GL;
    # movements keep it grounded + shrink it when airborne)
    from .materials import mat as _mat
    blob=sphere(name+'_blobshadow',(0,0,0.02),(.52,.40,.02),
                _mat(name+'_blobmat',(0.08,0.08,0.14),.95,alpha=.38,bump=0),root)
    try: blob.data.materials[0].surface_render_method='BLENDED'  # smooth, no dither speckle
    except Exception: pass
    joints['_blob']=blob
    joints['_props']=props
    joints['_shadow']=shadow
    joints['_name']=name
    return joints
