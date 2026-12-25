"""Blender entry: blender -b --python engine/main.py -- timeline.json outdir W H FPS [quality] [lighting]
Quality presets: draft(4 samples) balanced(16) movie(32+GTAO+soft shadows) ultra(64+motion blur).
Dumps actual f-curve key counts to outdir/movement-qa-blender.json for movement QA verification."""
import bpy, sys, os, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine.materials import palette, lighting
from engine.character import build_character
from engine.scene import build_scene, camera, cam_key
from engine import movements
from engine.sound import collect_events
argv = sys.argv[sys.argv.index('--') + 1:]
tl = json.load(open(argv[0])); outdir = argv[1]; W, H, FPS = int(argv[2]), int(argv[3]), int(argv[4])
QUALITY = argv[5] if len(argv) > 5 else 'balanced'
LIGHT = argv[6] if len(argv) > 6 and argv[6] != 'auto' else tl.get('lighting', tl.get('scene', 'kitchen'))
# CPU software-GL reality: measured ~3min/frame at 540x960/32 samples, ~1min at
# 360x640/16. Presets tuned so a 6s clip renders in minutes, not hours.
Q = {'preview': dict(samples=1, gtao=False, shadow_rays=1, shadow_steps=2, blur=False, denoise=False),  # v6 CPU preview
     'fast':     dict(samples=4,  gtao=False, shadow_rays=1, shadow_steps=4, blur=True, denoise=False),  # v6 fast=no blur for speed, draft+ blur on
     'draft':    dict(samples=8, gtao=False, shadow_rays=2, shadow_steps=6, blur=True, denoise=False),  # v6
     'balanced': dict(samples=16, gtao=False, shadow_rays=2, shadow_steps=6, blur=True, denoise=False),  # v6 motion blur+AA, no tearing
     'movie':    dict(samples=32, gtao=True,  shadow_rays=3, shadow_steps=10, blur=True, denoise=True),  # v6 blur on
     'ultra':    dict(samples=48, gtao=True,  shadow_rays=4, shadow_steps=12, blur=True,  denoise=True),
     'sharp':    dict(samples=2,  gtao=False, shadow_rays=1, shadow_steps=2, blur=False, denoise=False)}  # v9 450x800 + 2xTAA, contact shadows (blur/samples measured too slow)
q = Q.get(QUALITY, Q['balanced'])
os.makedirs(outdir, exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()
sc = bpy.context.scene; sc.render.fps = FPS
dur = tl.get('duration', 6); sc.frame_start = 1; sc.frame_end = int(dur * FPS)
CHUNK = (int(argv[7]), int(argv[8])) if len(argv) > 8 else None
sc.render.engine = 'BLENDER_EEVEE_NEXT'
sc.eevee.taa_render_samples = q['samples']
sc.eevee.use_shadows = QUALITY not in ('preview','sharp')  # v9 sharp: contact blob shadows, ray shadows too slow
for prop, val in (('use_gtao', q['gtao']), ('gtao_quality', 0.75), ('gtao_distance', 0.5),
                  ('shadow_ray_count', q['shadow_rays']), ('shadow_step_count', q['shadow_steps']),
                  ('shadow_resolution_scale', 1.0)):
    if hasattr(sc.eevee, prop):
        try: setattr(sc.eevee, prop, val)
        except Exception: pass
sc.render.use_motion_blur = q['blur']
try: sc.render.motion_blur_position='CENTER'
except Exception: pass
if q['blur']:
    sc.render.motion_blur_shutter = 0.35  # v6 natural blur, hides strobing without smearing
sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.resolution_percentage = 100
# v4 faster render: persistent data, simplify, smaller shadow maps on fast/draft
sc.render.use_persistent_data = False  # v9 persistent data ballooned RAM (2.2GB) and stalled frames
try:
    sc.render.simplify_subdivision = 0
    shsz = '512' if QUALITY in ('fast','draft') else '2048' if QUALITY in ('movie','ultra') else '1024'
    sc.eevee.shadow_cube_size = shsz; sc.eevee.shadow_cascade_size = shsz
    sc.eevee.use_taa_reprojection = False  # v9 reprojection hung software-GL on fast run frames
except Exception:
    pass
sc.render.film_transparent = False
# movie color: AgX filmic roll-off, saturated look; fall back to Standard
try:
    sc.view_settings.view_transform = 'AgX'
    sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception:
    try:
        sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium Contrast'
    except Exception:
        pass
sc.view_settings.exposure = 0.18; sc.view_settings.gamma = 1.0
sc.render.image_settings.file_format = 'PNG'
sc.render.image_settings.compression = 15
sc.render.filepath = os.path.join(outdir, 'f_')
# compositor denoise (best effort; ffmpeg hqdn3d also runs in cli.py)
try:
    assert q['denoise']
    sc.use_nodes = True
    nt = sc.node_tree; nt.nodes.clear()
    rl = nt.nodes.new('CompositorNodeRLayers')
    dn = nt.nodes.new('CompositorNodeDenoise')
    comp = nt.nodes.new('CompositorNodeComposite')
    nt.links.new(rl.outputs['Image'], dn.inputs['Image'])
    try:  # v5 compositor sharpen after denoise
        sh = nt.nodes.new('CompositorNodeFilter'); sh.filter_type = 'SHARPEN'
        nt.links.new(dn.outputs['Image'], sh.inputs['Image'])
        nt.links.new(sh.outputs['Image'], comp.inputs['Image'])
    except Exception:
        nt.links.new(dn.outputs['Image'], comp.inputs['Image'])
    print('ENGINE_DENOISE_ON')
except Exception as e:
    print('ENGINE_DENOISE_OFF', e)
print('ENGINE_STAGE palette', flush=True)
P = palette(); used_light = lighting(LIGHT); print('ENGINE_STAGE lighting', flush=True)
bg_refs = build_scene(tl.get('scene', 'kitchen'), P); print('ENGINE_STAGE scene', flush=True)
from engine.background import animate as animate_background
bg_keys = animate_background(bg_refs, dur, FPS, tl.get('background'))
print('ENGINE_BG_KEYS', bg_keys, flush=True)
chars = {}
for c in tl['characters']:
    chars[c['name']] = build_character(c['name'], P, shadow=c.get('shadow', False),
                                       loc=tuple(c.get('start', [0, 0, 0])))
print('ENGINE_STAGE chars', flush=True)
for step in tl['steps']:
    J = chars[step['character']]
    f0 = int(step['start'] * FPS) + 1; f1 = int((step['start'] + step['duration']) * FPS)
    movements.apply(J, step['action'], f0, f1, step.get('params', {}), FPS, P=P)
# v8 shadow speed: only characters cast shadows (software-GL ray shadows are
# the bottleneck); set/props receive only. Grounding shadows stay, render flies.
_char_prefixes=tuple(c['name']+'_' for c in tl['characters'])
for _ob in bpy.data.objects:
    if _ob.type=='MESH' and not _ob.name.startswith(_char_prefixes):
        try: _ob.visible_shadow=False
        except Exception: pass
cam = camera()
for ck in tl.get('camera', [{'time': 0, 'loc': [0, -7, 2.2], 'look': [0, 0, 1.2]}]):
    fr=int(ck['time'] * FPS) + 1
    cam_key(cam, fr, tuple(ck['loc']), tuple(ck.get('look', [0, 0, 1.2])))
    if ck.get('lens'):  # v8 dolly/close-up lens moves
        cam.data.lens=float(ck['lens']); cam.data.keyframe_insert('lens', frame=fr)
# v8 smooth camera: bezier auto-clamped handles on camera fcurves
try:
    for ob in (cam, cam.data):
        ad=getattr(ob,'animation_data',None)
        if ad and ad.action:
            for fc in fcurves_of(ad.action) if False else []: pass
except Exception: pass

# v4 depth of field: timeline {"dof":{"focus":"milo","fstop":2.8}} or {"focus_distance":6.5}
dof = tl.get('dof', {})
if dof:
    cam.data.dof.use_dof = True
    cam.data.dof.aperture_fstop = float(dof.get('fstop', 2.8))
    if dof.get('focus') in chars:
        cam.data.dof.focus_object = chars[dof['focus']]['torso']
    elif dof.get('focus_distance'):
        cam.data.dof.focus_distance = float(dof['focus_distance'])
    print('ENGINE_DOF_ON', cam.data.dof.aperture_fstop)
with open(os.path.join(outdir, 'sound-events.json'), 'w') as f:
    json.dump(collect_events(tl), f, indent=1)

def fcurves_of(action):
    if hasattr(action, 'fcurves') and len(action.fcurves):
        return list(action.fcurves)
    out = []  # Blender 4.4+ layered actions
    for layer in getattr(action, 'layers', []):
        for strip in layer.strips:
            bag = getattr(strip, 'channelbag', None)
            if bag is not None:
                out += list(bag.fcurves)
    return out

for ob in (cam, cam.data):  # v8 smooth dolly/pan easing
    ad=getattr(ob,'animation_data',None)
    if ad and ad.action:
        for fc in fcurves_of(ad.action):
            for kp in fc.keyframe_points:
                kp.interpolation='BEZIER'; kp.handle_left_type='AUTO_CLAMPED'; kp.handle_right_type='AUTO_CLAMPED'
per_object, tot_curves, tot_keys = {}, 0, 0
for ob in bpy.data.objects:
    ad = ob.animation_data
    if not ad or not ad.action:
        continue
    curves = fcurves_of(ad.action)
    keys = sum(len(c.keyframe_points) for c in curves)
    if curves:
        per_object[ob.name] = dict(fcurves=len(curves), keyframe_points=keys)
        tot_curves += len(curves); tot_keys += keys
qa = dict(quality=QUALITY, lighting=used_light, background_keys=bg_keys, resolution=[W, H], fps=FPS,
          frames=sc.frame_end, objects=len(per_object), fcurves=tot_curves,
          keyframe_points=tot_keys, per_object=per_object)
with open(os.path.join(outdir, 'movement-qa-blender.json'), 'w') as f:
    json.dump(qa, f, indent=1)
print('ENGINE_QA_KEYS', tot_keys, 'curves', tot_curves, 'objects', len(per_object), flush=True)
if CHUNK:
    sc.frame_start, sc.frame_end = CHUNK
bpy.ops.render.render(animation=True)
print('ENGINE_RENDER_DONE', sc.frame_end)
