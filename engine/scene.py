"""Scene builder presets: kitchen (image 1) and street (image 3). Edit freely - plain boxes.
v7: returns animated-background refs (clouds, pendants, clock hands, plant,
curtains, steam, dust / street trees, leaves, car) for engine/background.py."""
import bpy, math
from .character import box, sphere, empty
def cyl(name,loc,r,depth,material,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=r,depth=depth,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; bpy.ops.object.shade_smooth(); o.data.materials.append(material); return o
def build_scene(preset,P):
    A={'preset':preset,'clouds':[],'pendants':[],'curtains':[],'leaves':[],
       'trees':[],'steam':[],'dust':[],'falling_leaves':[],'birds':[],'pans':[]}  # v9
    if preset=='street':
        box('ground',(0,2,-0.05),(14,12,.05),P['grass'],bevel=0)  # v5 wide: no edge/grey band
        box('skyback',(0,9,5),(16,.1,6),P['house'],bevel=0)
        box('road',(0,0,0.01),(8,1.6,.03),P['road'],bevel=0)
        for i,x in enumerate((-4.5,-1.5,2,5)):
            box(f'house{i}',(x,4.5,1.4),(1.3,1,1.4),P['house'],bevel=.05)
            bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=1.9,radius2=0,depth=1.1,location=(x,4.5,3.3),rotation=(0,0,math.radians(45)))
            r=bpy.context.object; r.data.materials.append(P['roof'])
            box(f'window{i}',(x-0.5,3.45,1.6),(.3,.05,.4),P['yellow'],bevel=.02)
        for x in (-3,0.5,3.5):  # v7 tree pivot = sway in wind
            tp=empty('bg_tree',(x,2.6,0))
            cyl('trunk',(0,0,0.7),.12,1.4,P['wood']).parent=tp
            sphere('tree',(0,0,1.9),(.7,.7,.8),P['green']).parent=tp
            sphere('tree2',(0.35,0,1.55),(.45,.45,.5),P['green']).parent=tp
            A['trees'].append(tp)
        for i,(cx,cz) in enumerate(((-4,5.6),(-0.5,6.2),(3.2,5.8))):  # v7 sky clouds
            cl=empty(f'bg_cloud{i}',(cx,8.6,cz))
            for dx,s in ((-0.7,.55),(0,.8),(0.75,.6)):
                sphere(f'cloudpuff{i}',(dx,0,0),(s,.18,s*.45),P['white']).parent=cl
            A['clouds'].append(cl)
        sphere('bg_sun',(-4.6,8.6,6.8),(.55,.15,.55),P['yellow'])
        A['sun']=bpy.context.object
        for i in range(10):  # v7 falling leaves
            lf=box(f'bg_leaf{i}',(-4+i*0.85,1.6,2.6),(.09,.02,.13),
                   P['yellow'] if i%2 else P['green'],bevel=.01)
            A['falling_leaves'].append(lf)
        for i,x in enumerate((-3.6,0.2,3.8)):  # v8 street lamps + fence + flowers
            cyl(f'lamp{i}',(x,1.9,1.1),.06,2.2,P['road']); sphere(f'lampbulb{i}',(x,1.9,2.3),(.16,.16,.16),P['yellow'])
        for i in range(12): box(f'fence{i}',(-5.5+i*1.0,3.1,0.45),(.09,.05,.45),P['white'],bevel=.02)
        box('fencerail',(0,3.1,0.62),(6,.05,.06),P['white'],bevel=0)
        for i in range(10): sphere(f'flower{i}',(-4.5+i*1.0,1.15,0.16),(.11,.11,.11),[P['red'],P['yellow'],P['pink']][i%3])
        car=empty('bg_car',(-7,0,0))  # v7 passing car
        box('carbody',(0,0,0.42),(1.05,.5,.32),P['red'],car,.09)
        box('carcab',(-0.05,0,0.82),(.55,.44,.28),P['sky'],car,.07)
        for dx,dy in ((-0.7,-0.48),(0.7,-0.48),(-0.7,0.48),(0.7,0.48)):
            w=cyl('carwheel',(dx,dy,0.22),.22,.12,P['road'],rot=(1.5708,0,0)); w.parent=car
        A['car']=car
        return A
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
        A['sun']=bpy.context.object
        for i,(cx,cz) in enumerate(((1.05,3.35),(1.85,2.35),(2.45,3.05))):  # v7 window clouds drift
            cl=empty(f'bg_cloud{i}',(cx,2.94,cz))
            for dx,s in ((-0.20,.17),(0,.24),(0.21,.18)):
                sphere(f'cloudpuff{i}',(dx,0,0),(s,.035,s*.5),P['white']).parent=cl
            A['clouds'].append(cl)
        # wall art + clock for background interest
        box('artframe',(-1.9,3.05,3.1),(.75,.05,.95),P['wood'],bevel=.02)
        box('art',(-1.9,3.0,3.1),(.62,.04,.82),P['pink'],bevel=.01)
        sphere('art_sun',(-1.9,2.96,3.35),(.2,.04,.2),P['yellow'])
        cyl('clock',(0.1,3.05,3.9),.34,.06,P['white'],rot=(1.5708,0,0))
        for nm,ln,mt in (('hour',.16,P['road']),('minute',.24,P['red'])):  # v7 moving hands
            hp=empty(f'bg_clock_{nm}',(0.1,2.99,3.9))
            box(f'clockhand_{nm}',(0,0,ln/2),(.028,.02,ln/2),mt,hp,bevel=0)
            A[f'clock_{nm}']=hp
        sphere('clockpin',(0.1,2.97,3.9),(.045,.03,.045),P['yellow'])
        # cabinets + counter detail
        box('counter',(-1.8,2.4,0.55),(1.6,.6,.55),P['teal'],bevel=.04)
        box('countertop',(-1.8,2.35,1.13),(1.7,.68,.05),P['white'],bevel=.02)
        for i,dx in enumerate((-1.05,0,1.05)):
            box(f'cabdoor{i}',(-1.8+dx,1.78,.55),(.45,.03,.42),P['cream'],bevel=.02)
            sphere(f'knob{i}',(-1.8+dx,1.73,.55),(.045,.045,.045),P['yellow'])
        box('uppercab',(-2.6,2.85,3.6),(.9,.35,.8),P['teal'],bevel=.03)
        # pendant lights (v7 ceiling pivot = gentle sway)
        for i,px in enumerate((-1.4,0.6)):
            pp=empty(f'bg_pendant{i}',(px,0.4,5.2))
            cyl(f'cord{i}',(0,0,-0.6),.02,1.2,P['road']).parent=pp
            bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=.34,radius2=.1,depth=.4,location=(0,0,-1.3))
            sh=bpy.context.object; sh.name=f'pendant{i}'; sh.data.materials.append(P['red']); sh.parent=pp
            sphere(f'bulb{i}',(0,0,-1.52),(.09,.09,.09),P['yellow']).parent=pp
            A['pendants'].append(pp)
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
        for sx in (-1,1):  # curtains (v7 top pivot = breeze sway)
            cp=empty('bg_curtain',(1.7+sx*1.35,2.9,3.95))
            box('curtain',(0,0,-1.2),(.22,.06,1.2),P['red'],cp,bevel=.05)
            A['curtains'].append(cp)
        cyl('plantpot',(2.9,0.2,0.25),.28,.5,P['red'])
        plant=empty('bg_plant',(2.9,0.2,0.5))  # v7 plant sway pivot
        for i,(dx,dz) in enumerate(((-0.25,0.35),(0,0.6),(0.25,0.4),(-0.12,0.75),(0.15,0.8))):
            sphere(f'leaf{i}',(dx,0,dz),(.22,.22,.30),P['green']).parent=plant
        A['plant']=plant
        for i in range(4):  # books on shelf
            box(f'book{i}',(-1.55+i*0.22,2.82,2.68),(.09,.14,.24),[P['red'],P['yellow'],P['teal'],P['pink']][i],bevel=.01)
        cyl('fruitbowl',(0.75,0.75,0.86),.34,.10,P['teal'])
        for i,(dx,dy) in enumerate(((-0.15,0),(0.12,-0.1),(0,0.15))):
            sphere(f'bowlfr{i}',(0.75+dx,0.75+dy,0.98),(.11,.11,.11),[P['red'],P['yellow'],P['green']][i])
        box('tablecloth',(0.6,0.6,0.80),(1.02,.62,.025),P['pink'],bevel=.02)
        for i in range(5):  # rug pattern stripes
            box(f'rugstripe{i}',(-1.6+i*0.8,-1.1,0.045),(.18,1.35,.012),P['yellow'] if i%2 else P['red'],bevel=0)
        for i in range(4):  # v7 kettle steam puffs (rise+grow loop)
            A['steam'].append(sphere(f'bg_steam{i}',(-0.45,2.35,1.45),(.10,.10,.13),P['steam']))
        # v8 rich environment: window light patch, wall panels, pans, plates, toaster, beam, 2nd chair
        for i in range(4): box(f'wallpanel{i}',(-3.3+i*2.2,3.08,2.0),(.95,.04,1.55),P['cream'],bevel=.02)
        box('beam',(0,1.2,5.05),(4.4,.18,.16),P['wood'],bevel=.03)
        for i,px in enumerate((-3.2,-2.75,-2.3)):
            cyl(f'pan{i}',(px,3.0,2.15),.20,.05,P['road'],rot=(1.5708,0,0))
            box(f'panhandle{i}',(px,3.0,2.48),(.035,.04,.18),P['road'],bevel=.01)
        for i in range(3): cyl(f'plate{i}',(-2.9+i*0.55,2.95,3.15),.19,.04,[P['red'],P['yellow'],P['teal']][i],rot=(1.5708,0,0))
        box('toaster',(0.55,2.5,1.22),(.34,.26,.22),P['red'],bevel=.05)
        box('toast',(0.55,2.5,1.42),(.24,.05,.16),P['yellow'],bevel=.04)
        box('chair2seat',(1.95,-0.85,0.48),(.34,.34,.05),P['teal'],bevel=.03)
        box('chair2back',(1.95,-0.52,0.85),(.34,.05,.42),P['teal'],bevel=.03)
        for dx,dy in ((-0.28,-0.28),(0.28,-0.28),(-0.28,0.28),(0.28,0.28)):
            cyl('chair2leg',(1.95+dx,-0.85+dy,0.24),.04,.48,P['wood'])
        box('art2frame',(3.35,3.05,3.2),(.55,.05,.7),P['wood'],bevel=.02)
        box('art2',(3.35,3.0,3.2),(.44,.04,.58),P['sky'],bevel=.01)
        sphere('art2hill',(3.35,2.96,3.05),(.30,.04,.22),P['green'])
        for i in range(14):  # v9 more dust motes in window light
            A['dust'].append(sphere(f'bg_dust{i}',(0.2+i*0.20,1.4-(i%3)*0.5,1.8+(i%5)*0.35),
                                    (.020,.020,.020),P['yellow']))
        # v9 background pixels + life: birds outside window, second hand,
        # toast pop, swaying pans, fridge magnets, extra window muntins
        for i in range(2):
            bd=empty(f'bg_bird{i}',(0.9+i*0.8,2.93,3.45-i*0.35))
            sphere(f'birdbody{i}',(0,0,0),(.11,.03,.07),P['road'],bd)
            sphere(f'birdhead{i}',(0.11,0,0.05),(.055,.03,.055),P['road'],bd)
            for sx in (-1,1):
                w=box(f'birdwing{i}{sx}',(sx*0.16,0,0.03),(.15,.02,.05),P['road'],bd,bevel=.01)
                w.rotation_euler=(0,0,sx*0.5)
            A['birds'].append(bd)
        shp=empty('bg_clock_second',(0.1,2.97,3.9))
        box('clockhand_second',(0,0,0.13),(.014,.015,.13),P['teal'],shp,bevel=0)
        A['clock_second']=shp
        A['toast']=bpy.data.objects.get('toast')
        for i,px in enumerate((-3.2,-2.75,-2.3)):  # pan pivots for sway
            pp=empty(f'bg_pan{i}',(px,3.0,2.62))
            for nm in (f'pan{i}',f'panhandle{i}'):
                o=bpy.data.objects.get(nm)
                if o: o.parent=pp; o.location=(0,0,-0.47 if nm.startswith('pan') and 'handle' not in nm else -0.14)
            A['pans'].append(pp)
        for i,(mx,mz,mc) in enumerate(((2.85,1.85,'red'),(3.05,1.70,'yellow'),(3.30,1.88,'teal'),(3.15,1.45,'pink'))):
            sphere(f'magnet{i}',(mx,1.95,mz),(.05,.02,.05),P[mc])
        for dx in (-0.55,0.55): box('muntin_v',(1.7+dx,2.92,2.75),(.03,.05,1.0),P['white'],bevel=0)
        for dz in (-0.5,0.5): box('muntin_h',(1.7,2.92,2.75+dz),(1.1,.05,.03),P['white'],bevel=0)
        for i in range(7): box(f'tilegrount{i}',(-3.5+i*1.05,3.07,1.45),(.025,.045,.32),P['white'],bevel=0)
        return A
def camera(name='Camera'):
    bpy.ops.object.camera_add(location=(0,-7,2.2)); c=bpy.context.object; c.name=name
    c.data.lens=46; c.data.clip_end=100  # v5 closer/cleaner framing
    bpy.context.scene.camera=c; return c
def cam_key(cam,frame,loc,look=(0,0,1.2)):
    from mathutils import Vector
    cam.location=loc
    d=Vector(look)-Vector(loc); cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    cam.keyframe_insert('location',frame=frame); cam.keyframe_insert('rotation_euler',frame=frame)
