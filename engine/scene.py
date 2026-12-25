"""Scene builder presets: kitchen (image 1) and street (image 3). Edit freely - plain boxes."""
import bpy, math
from .character import box, sphere, empty
def cyl(name,loc,r,depth,material,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=r,depth=depth,location=loc,rotation=rot)
    o=bpy.context.object; o.name=name; bpy.ops.object.shade_smooth(); o.data.materials.append(material); return o
def build_scene(preset,P):
    if preset=='street':
        box('ground',(0,2,-0.05),(8,8,.05),P['grass'],bevel=0)
        box('road',(0,0,0.01),(8,1.6,.03),P['road'],bevel=0)
        for i,x in enumerate((-4.5,-1.5,2,5)):
            box(f'house{i}',(x,4.5,1.4),(1.3,1,1.4),P['house'],bevel=.05)
            bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=1.9,radius2=0,depth=1.1,location=(x,4.5,3.3),rotation=(0,0,math.radians(45)))
            r=bpy.context.object; r.data.materials.append(P['roof'])
            box(f'window{i}',(x-0.5,3.45,1.6),(.3,.05,.4),P['yellow'],bevel=.02)
        for x in (-3,0.5,3.5):
            cyl('trunk',(x,2.6,0.7),.12,1.4,P['wood']); sphere('tree',(x,2.6,1.9),(.7,.7,.8),P['green'])
    else: # kitchen
        box('floor',(0,1,-0.05),(7,7,.05),P['wood'],bevel=0)
        box('backwall',(0,3,3.0),(7,.1,3.2),P['cream'],bevel=0)
        box('sidewall',(-3.4,1,3.0),(.1,4,3.2),P['teal'],bevel=0)
        box('window',(1.6,2.88,2.6),(1.1,.06,1.0),P['yellow'],bevel=.03)
        box('counter',(-1.8,2.4,0.55),(1.6,.6,.55),P['teal'],bevel=.04)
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
def camera(name='Camera'):
    bpy.ops.object.camera_add(location=(0,-7,2.2)); c=bpy.context.object; c.name=name
    c.data.lens=42; bpy.context.scene.camera=c; return c
def cam_key(cam,frame,loc,look=(0,0,1.2)):
    from mathutils import Vector
    cam.location=loc
    d=Vector(look)-Vector(loc); cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    cam.keyframe_insert('location',frame=frame); cam.keyframe_insert('rotation_euler',frame=frame)
