"""Materials & movie lighting presets matching approved style images 1 (kitchen) & 3 (street).

v2 shaders: procedural micro-detail (noise bump + roughness variation on every
material), subsurface skin, sheen cloth/hair, clearcoat painted/glossy surfaces.
Lighting: 3-point movie rigs (soft key sun + area fill + rim) per preset.
"""
import bpy, os
ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
def srgb(c): return tuple(v**2.2 for v in c)

def _set(bsdf, name, value):
    if name in bsdf.inputs:
        bsdf.inputs[name].default_value = value

def mat(name, rgb, rough=.6, alpha=1.0, emit=0.0, tex=None,
        subsurface=0.0, coat=0.0, sheen=0.0, bump=0.15, detail_scale=6.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*srgb(rgb), 1)
    b.inputs['Roughness'].default_value = rough
    if os.environ.get('ENGINE_FAST'): subsurface=coat=sheen=0  # v6 software-GL speed
    _set(b, 'Subsurface Weight', subsurface)
    if subsurface:
        _set(b, 'Subsurface Radius', (1.0, 0.45, 0.3))
        _set(b, 'Subsurface Scale', 0.04)
    _set(b, 'Coat Weight', coat); _set(b, 'Coat Roughness', 0.25)
    _set(b, 'Sheen Weight', sheen); _set(b, 'Sheen Roughness', 0.5)
    _set(b, 'Specular IOR Level', 0.55)
    if alpha < 1:
        b.inputs['Alpha'].default_value = alpha; m.surface_render_method = 'DITHERED'
    if emit:
        b.inputs['Emission Color'].default_value = (*srgb(rgb), 1)
        b.inputs['Emission Strength'].default_value = emit
    if bump > 0 and not os.environ.get('ENGINE_FAST'):  # v4 fast: skip noise nodes: noise -> bump + roughness variation
        tc = nt.nodes.new('ShaderNodeTexCoord')
        noise = nt.nodes.new('ShaderNodeTexNoise')
        noise.inputs['Scale'].default_value = detail_scale
        noise.inputs['Detail'].default_value = 4.5  # v5 texture detail without speckle grain
        noise.inputs['Roughness'].default_value = 0.7
        bumpn = nt.nodes.new('ShaderNodeBump')
        bumpn.inputs['Strength'].default_value = bump * 0.35  # v5 subtle bump = clean clear surfaces
        bumpn.inputs['Distance'].default_value = 0.012
        nt.links.new(tc.outputs['Object'], noise.inputs['Vector'])
        nt.links.new(noise.outputs['Fac'], bumpn.inputs['Height'])
        nt.links.new(bumpn.outputs['Normal'], b.inputs['Normal'])
        ramp = nt.nodes.new('ShaderNodeMapRange')
        ramp.inputs['From Min'].default_value = 0.0; ramp.inputs['From Max'].default_value = 1.0
        ramp.inputs['To Min'].default_value = max(0.05, rough - 0.12)
        ramp.inputs['To Max'].default_value = min(1.0, rough + 0.12)
        nt.links.new(noise.outputs['Fac'], ramp.inputs['Value'])
        nt.links.new(ramp.outputs['Result'], b.inputs['Roughness'])
    if tex and os.path.exists(os.path.join(ASSETS, tex)):
        t = nt.nodes.new('ShaderNodeTexImage')
        t.image = bpy.data.images.load(os.path.join(ASSETS, tex))
        t.interpolation = 'Smart'  # v5 crisper face/shirt textures
        if tex.startswith(('face_','eyes_')):  # v9 eye layer alpha
            m.surface_render_method = 'DITHERED'
            nt.links.new(t.outputs['Alpha'], b.inputs['Alpha'])
        nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    return m

def palette():
    return dict(
      skin=mat('skin', (1, .85, .68), .5, subsurface=.35, bump=.05, detail_scale=10),
      hair=mat('hair', (0.32, 0.18, 0.08), .55, sheen=.6, bump=.25, detail_scale=14),
      shirt=mat('shirt', (1, 1, 1), .65, tex='shirt.png', sheen=.5, bump=.12, detail_scale=18),
      pants=mat('pants', (0.16, 0.25, 0.55), .65, sheen=.35, bump=.15, detail_scale=16),
      shoe=mat('shoe', (0.9, 0.25, 0.2), .35, coat=.6, bump=.08),
      shadow=mat('shadow', (0.17, 0.19, 0.32), .85, alpha=.94, sheen=.4, bump=.06),
      wood=mat('wood', (0.62, 0.42, 0.24), .7, bump=.4, detail_scale=3),
      cream=mat('cream', (1, .93, .8), .75, bump=.1, detail_scale=8),
      teal=mat('teal', (.1, .62, .6), .45, coat=.35, bump=.1),
      yellow=mat('yellow', (1, .78, .2), .45, emit=.3, coat=.3, bump=.06),
      white=mat('white', (.98, .98, .96), .55, bump=.08),
      road=mat('road', (.45, .47, .55), .9, bump=.5, detail_scale=9),
      grass=mat('grass', (.45, .78, .4), .9, bump=.55, detail_scale=12),
      green=mat('green', (.25, .68, .3), .75, bump=.45, detail_scale=7),
      roof=mat('roof', (.75, .3, .25), .7, bump=.35, detail_scale=5),
      house=mat('house', (1, .85, .65), .8, bump=.15, detail_scale=6),
      red=mat('red', (.88, .22, .18), .4, coat=.5, bump=.07),
      sky=mat('sky', (.55, .82, 1), .3, emit=.55, bump=.02),
      pink=mat('pink', (1, .65, .75), .5, subsurface=.2, bump=.08),
      steam=mat('steam', (1, 1, 1), .9, alpha=.32, emit=.25, bump=0))  # v7 kettle steam

# world(color,strength), key sun(energy,rot,angle,color), area fill(energy,loc,size,color), rim(energy,loc,color)
PRESETS = {
 'kitchen': dict(world=((1.0, .92, .8), .5), sun=(3.8, (0.7, 0.3, 0.9), .25, (1, .93, .82)),
                 fill=(300, (-3, -4, 4), 3.5, (1, .92, .84)), rim=(220, (3.5, 3, 4.5), (1, .82, .58))),  # v5 polished
 'street': dict(world=((0.45, 0.72, 1.0), .65), sun=(4.8, (0.9, 0.5, 0.6), .3, (1, .96, .88)),
                fill=(300, (-4, -4, 5), 4.0, (.8, .9, 1)), rim=(200, (4, 4, 5), (1, .9, .7))),
 'sunset': dict(world=((1.0, .62, .42), .5), sun=(4.2, (1.25, 0.2, 0.7), .45, (1, .72, .45)),
                fill=(140, (-4, -4, 3), 4.0, (.75, .8, 1)), rim=(320, (3, 4, 3.5), (1, .6, .35))),
 'night': dict(world=((0.1, 0.16, 0.35), .35), sun=(1.1, (0.8, 0.4, 0.5), .4, (.65, .78, 1)),
               fill=(90, (-3, -4, 4), 3.0, (.7, .8, 1)), rim=(260, (3.5, 3, 4.5), (1, .75, .45))),
 'studio': dict(world=((0.9, 0.92, 0.95), .5), sun=(3.0, (0.9, 0.3, 0.6), .5, (1, 1, 1)),
                fill=(350, (-4, -4, 4), 5.0, (1, 1, 1)), rim=(300, (4, 3.5, 5), (1, 1, 1))),
}
ALIASES = {'kitchen_movie': 'kitchen', 'street_movie': 'street'}

def lighting(preset='kitchen'):
    """Movie 3-point rig, soft shadows. Presets: kitchen street sunset night studio."""
    preset = ALIASES.get(preset, preset)
    if preset not in PRESETS:
        preset = 'kitchen'
    cfg = PRESETS[preset]
    w = bpy.data.worlds.new('W'); bpy.context.scene.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']
    bg.inputs[0].default_value = (*cfg['world'][0], 1); bg.inputs[1].default_value = cfg['world'][1]
    energy, rot, angle, color = cfg['sun']
    bpy.ops.object.light_add(type='SUN', location=(5, -3, 8)); s = bpy.context.object
    s.name = 'KeySun'; s.data.energy = energy; s.rotation_euler = rot
    s.data.angle = angle  # larger angle = softer shadow edge
    s.data.color = color; s.data.use_shadow = True
    if hasattr(s.data, 'use_shadow_jitter'): s.data.use_shadow_jitter = True
    if hasattr(s.data, 'shadow_soft_size'): s.data.shadow_soft_size = 1.5
    energy, loc, size, color = cfg['fill']
    bpy.ops.object.light_add(type='AREA', location=loc); f = bpy.context.object
    f.name = 'FillArea'; f.data.energy = energy; f.data.size = size; f.data.color = color
    f.rotation_euler = (0.9, 0, -0.6); f.data.use_shadow=False  # v8 only sun casts (speed)
    energy, loc, color = cfg['rim']
    bpy.ops.object.light_add(type='POINT', location=loc); r = bpy.context.object
    r.name = 'RimPoint'; r.data.energy = energy; r.data.color = color; r.data.use_shadow=False
    if hasattr(r.data, 'shadow_soft_size'): r.data.shadow_soft_size = 0.8
    if preset=='kitchen':  # v8 practicals: window glow + pendant warmth
        bpy.ops.object.light_add(type='AREA', location=(1.7,2.6,2.75)); wl=bpy.context.object
        wl.name='WindowGlow'; wl.data.energy=260; wl.data.size=2.2; wl.data.color=(1,.9,.75)
        wl.rotation_euler=(1.35,0,0); wl.data.use_shadow=False
        for i,px in enumerate((-1.4,0.6)):
            bpy.ops.object.light_add(type='POINT', location=(px,0.4,3.65)); pl=bpy.context.object
            pl.name=f'PendantLight{i}'; pl.data.energy=55; pl.data.color=(1,.8,.55); pl.data.use_shadow=False
            if hasattr(pl.data,'shadow_soft_size'): pl.data.shadow_soft_size=0.6
    return preset
