"""Scene builder presets: kitchen (image 1) and street (image 3). Edit freely - plain boxes."""
import bpy, math
from .character import box, sphere, empty
def cyl(name,loc,r,depth,material,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=r,depth=depth,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; bpy.ops.object.shade_smooth(); o.data.materials.append(material); return o
def build_scene(preset,P):
    if preset=='street':
        box('ground',(0,2,-0.05),(14,12,.05),P['grass'],bevel=0)  # v5 wide: no edge/grey band
        box('skyback',(0,9,5),(16,.1,6),P['house'],bevel=0)
        box('road',(0,0,0.01),(8,1.6,.03),P['road'],bevel=0)
        for i,x in enumerate((-4.5,-1.5,2,5)):
            box(f'house{i}',(x,4.5,1.4),(1.3,1,1.4),P['house'],bevel=.05)
            bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=1.9,radius2=0,depth=1.1,location=(x,4.5,3.3),rotation=(0,0,math.radians(45)))
            r=bpy.context.object; r.data.materials.append(P['roof'])
            box(f'window{i}',(x-0.5,3.45,1.6),(.3,.05,.4),P['yellow'],bevel=.02)
        for x in (-3,0.5,3.5):
            cyl('trunk',(x,2.6,0.7),.12,1.4,P['wood']); sphere('tree',(x,2.6,1.9),(.7,.7,.8),P['green'])
    else: # kitchen (v5 polished: no grey bands, detailed window/cabinets/rug)
        box('floor',(0,1,-0.05),(9,9,.05),P['wood'],bevel=0)
        for i in range(-4,5):  # floor plank seams = texture detail / perspective lines
            box(f'plank{i}',(i*1.4,1,0.005),(.025,9,.006),P['roof'],bevel=0)
        box('rug',(0,-1.1,0.02),(2.6,1.5,.02),P['teal'],bevel=.04)
        box('rugborder',(0,-1.1,0.012),(2.85,1.75,.012),P['yellow'],bevel=.04)
        box('backwall',(0,3.2,4.0),(9,.1,4.2),P['cream'],bevel=0)   # tall/wide: fills frame, no grey band
        box('sidewall',(-4.2,1,4.0),(.1,6,4.2),P['teal'],bevel=0)
        box('sidewall_r',(4.2,1,4.0),(.1,6,4.2),P['cream'],bevel=0)
        box('baseboard',(0,3.05,.18),(9,.06,.18),P['white'],bevel=0)
        # window: white frame + sky pane + cross bars + sill (was flat yellow slab)
        box('windowframe',(1.7,3.02,2.75),(1.25,.07,1.15),P['white'],bevel=.03)
        box('windowpane',(1.7,2.96,2.75),(1.1,.05,1.0),P['sky'],bevel=.01)
        box('windowbar_v',(1.7,2.92,2.75),(.045,.05,1.0),P['white'],bevel=0)
        box('windowbar_h',(1.7,2.92,2.75),(1.1,.05,.045),P['white'],bevel=0)
        box('windowsill',(1.7,2.9,1.55),(1.35,.14,.06),P['white'],bevel=.02)
        sphere('sun_disc',(2.25,2.93,3.25),(.22,.05,.22),P['yellow'])
        # wall art + clock for background interest
        box('artframe',(-1.9,3.05,3.1),(.75,.05,.95),P['wood'],bevel=.02)
        box('art',(-1.9,3.0,3.1),(.62,.04,.82),P['pink'],bevel=.01)
        sphere('art_sun',(-1.9,2.96,3.35),(.2,.04,.2),P['yellow'])
        cyl('clock',(0.1,3.05,3.9),.34,.06,P['white'],rot=(1.5708,0,0))
        box('clockhand',(0.1,2.98,4.02),(.025,.03,.14),P['red'],bevel=0)
        # cabinets + counter detail
        box('counter',(-1.8,2.4,0.55),(1.6,.6,.55),P['teal'],bevel=.04)
        box('countertop',(-1.8,2.35,1.13),(1.7,.68,.05),P['white'],bevel=.02)
        for i,dx in enumerate((-1.05,0,1.05)):
            box(f'cabdoor{i}',(-1.8+dx,1.78,.55),(.45,.03,.42),P['cream'],bevel=.02)
            sphere(f'knob{i}',(-1.8+dx,1.73,.55),(.045,.045,.045),P['yellow'])
        box('uppercab',(-2.6,2.85,3.6),(.9,.35,.8),P['teal'],bevel=.03)
        # pendant lights
        for i,px in enumerate((-1.4,0.6)):
            cyl(f'cord{i}',(px,0.4,4.6),.02,1.2,P['road'])
            bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=.34,radius2=.1,depth=.4,location=(px,0.4,3.9))
            sh=bpy.context.object; sh.name=f'pendant{i}'; sh.data.materials.append(P['red'])
            sphere(f'bulb{i}',(px,0.4,3.68),(.09,.09,.09),P['yellow'])
        box('table',(0.6,0.6,0.75),(1.1,.7,.06),P['wood'],bevel=.03)
        for dx,dy in ((-0.9,-0.5),(0.9,-0.5),(-0.9,0.5),(0.9,0.5)):
            cyl('tableleg',(0.6+dx,0.6+dy,0.37),.05,.74,P['wood'])
        box('chairseat',(-0.85,-0.85,0.48),(.34,.34,.05),P['red'],bevel=.03)
        box('chairback',(-0.85,-0.52,0.85),(.34,.05,.42),P['red'],bevel=.03)
        for dx,dy in ((-0.28,-0.28),(0.28,-0.28),(-0.28,0.28),(0.28,0.28)):
            cyl('chairleg',(-0.85+dx,-0.85+dy,0.24),.04,.48,P['wood'])
        cyl('mug',(0.2,0.4,0.92),.09,.18,P['red']); sphere('fruit',(1.0,0.7,0.92),(.13,.13,.13),P['red'])
        sphere('fruit2',(1.25,0.55,0.92),(.13,.13,.13),P['yellow'])
        box('shelf',(-2.2,2.85,2.4),(1.2,.08,.05),P['wood'],bevel=.02)
        for i in range(3): cyl('jar',(-2.8+i*0.6,2.8,2.65),.13,.4,[P['red'],P['yellow'],P['teal']][i])
        # v6 environment detail: fridge, stove, plant, books, curtains, tiles, fruit bowl
        box('fridge',(3.1,2.5,1.15),(.55,.5,1.15),P['white'],bevel=.05)
        box('fridgedoor',(3.1,1.98,1.55),(.48,.03,.65),P['sky'],bevel=.02)
        sphere('fridgehandle',(2.72,1.93,1.55),(.04,.04,.18),P['road'])
        box('stove',(-0.2,2.55,0.5),(.65,.55,.5),P['white'],bevel=.04)
        for dx,dy in ((-0.3,-0.25),(0.3,-0.25),(-0.3,0.25),(0.3,0.25)):
            cyl('burner',(-0.2+dx,2.55+dy,1.02),.14,.03,P['road'])
        cyl('kettle',(-0.45,2.35,1.18),.16,.28,P['red'])
        for i in range(6):  # backsplash tiles
            box(f'tile{i}',(-3.0+i*1.05,3.08,1.45),(.48,.04,.30),P['sky'] if i%2 else P['teal'],bevel=.01)
        for sx in (-1,1):  # curtains
            box('curtain',(1.7+sx*1.35,2.9,2.75),(.22,.06,1.2),P['red'],bevel=.05)
        cyl('plantpot',(2.9,0.2,0.25),.28,.5,P['red'])
        for i,(dx,dz) in enumerate(((-0.25,0.85),(0,1.1),(0.25,0.9),(-0.12,1.25),(0.15,1.3))):
            sphere(f'leaf{i}',(2.9+dx,0.2,dz),(.22,.22,.30),P['green'])
        for i in range(4):  # books on shelf
            box(f'book{i}',(-1.55+i*0.22,2.82,2.68),(.09,.14,.24),[P['red'],P['yellow'],P['teal'],P['pink']][i],bevel=.01)
        cyl('fruitbowl',(0.75,0.75,0.86),.34,.10,P['teal'])
        for i,(dx,dy) in enumerate(((-0.15,0),(0.12,-0.1),(0,0.15))):
            sphere(f'bowlfr{i}',(0.75+dx,0.75+dy,0.98),(.11,.11,.11),[P['red'],P['yellow'],P['green']][i])
        box('tablecloth',(0.6,0.6,0.80),(1.02,.62,.025),P['pink'],bevel=.02)
        for i in range(5):  # rug pattern stripes
            box(f'rugstripe{i}',(-1.6+i*0.8,-1.1,0.045),(.18,1.35,.012),P['yellow'] if i%2 else P['red'],bevel=0)
def camera(name='Camera'):
    bpy.ops.object.camera_add(location=(0,-7,2.2)); c=bpy.context.object; c.name=name
    c.data.lens=46; c.data.clip_end=100  # v5 closer/cleaner framing
    bpy.context.scene.camera=c; return c
def cam_key(cam,frame,loc,look=(0,0,1.2)):
    from mathutils import Vector
    cam.location=loc
    d=Vector(look)-Vector(loc); cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    cam.keyframe_insert('location',frame=frame); cam.keyframe_insert('rotation_euler',frame=frame)
