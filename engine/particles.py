"""v4 particles: dust, hearts, sparkles, sleep Zzz. Pure keyframed meshes
(no physics sim = deterministic, CPU-cheap, every particle countable)."""
import bpy, math, random
from .character import box, sphere, empty

def _heart(name, loc, mat, s):
    root = empty(name, loc)
    sphere(name+'_l', (-.09,0,.06), (.11,.06,.11), mat, root)
    sphere(name+'_r', (.09,0,.06), (.11,.06,.11), mat, root)
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=.17, radius2=0, depth=.3,
                                    location=(0,0,-.12), rotation=(math.pi,0,0))
    c = bpy.context.object; c.name = name+'_tip'; c.scale = (1,.45,1)
    c.data.materials.append(mat); c.parent = root
    root.scale = (s,s,s)
    return root

def _sparkle(name, loc, mat, s):
    root = empty(name, loc)
    box(name+'_v', (0,0,0), (.035,.035,.22), mat, root, bevel=0)
    box(name+'_h', (0,0,0), (.22,.035,.035), mat, root, bevel=0)
    root.scale = (s,s,s)
    return root

def _zzz(name, loc, mat, s):
    root = empty(name, loc)
    box(name+'_t', (0,0,.12), (.14,.03,.035), mat, root, bevel=0)
    d = box(name+'_d', (0,0,0), (.035,.03,.16), mat, root, bevel=0)
    d.rotation_euler = (0, math.radians(50), 0)
    box(name+'_b', (0,0,-.12), (.14,.03,.035), mat, root, bevel=0)
    root.scale = (s,s,s)
    return root

BUILDERS = {'hearts': _heart, 'sparkles': _sparkle, 'zzz': _zzz}

def spawn(kind, center, f0, f1, P, count=10, seed=7, spread=.55, rise=.9):
    """Burst of `count` particles rising/fading (scale) between frames f0..f1."""
    rng = random.Random(seed + f0)
    mat = {'hearts': P['pink'], 'sparkles': P['yellow'],
           'dust': P['cream'], 'zzz': P['teal']}.get(kind, P['yellow'])
    made = []
    for i in range(count):
        ang = rng.uniform(0, 2*math.pi); r = rng.uniform(.1, spread)
        x, y = center[0]+r*math.cos(ang), center[1]+r*math.sin(ang)*.5
        z = center[2] + rng.uniform(-.2, .35)
        s = rng.uniform(.9, 1.7)
        if kind == 'dust':
            o = sphere(f'fx_dust_{f0}_{i}', (x,y,z), (.07,.07,.07), mat)
            base = (1,1,1)
        else:
            o = BUILDERS[kind](f'fx_{kind}_{f0}_{i}', (x,y,z), mat, s)
            base = (s,s,s)
        delay = rng.uniform(0, .35)
        for f, u in ((f0, 0.0), (f1, 1.0)):
            uu = max(0.0, min(1.0, (u-delay)/max(.01, 1-delay)))
            o.location = (x + .18*math.sin(uu*5+i), y, z + rise*uu)
            grow = math.sin(math.pi*min(1, uu*1.15)) if uu > 0 else 0.0
            o.scale = tuple(max(.001, b*grow) for b in base)
            o.rotation_euler = (0, 0, uu*rng.uniform(-1.2, 1.2))
            o.keyframe_insert('location', frame=f)
            o.keyframe_insert('scale', frame=f)
            o.keyframe_insert('rotation_euler', frame=f)
        made.append(o.name)
    return made
