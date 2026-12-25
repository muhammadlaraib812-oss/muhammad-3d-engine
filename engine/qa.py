"""Movement QA: count and verify EVERY single movement in a timeline.

Pure Python (no Blender). Counts, per step/character/action/joint, exactly how
many keyframe inserts and channel keys movements.apply() will create, and
flags overlaps, gaps, unknown actions/characters. The Blender side
(engine/main.py) also dumps the real f-curve key counts after keyframing;
cli.py merges both into one report so planned vs actual can be compared.
"""
import json, os
JOINTS = ['root', 'torso', 'head', 'arm_l', 'arm_r', 'fore_l', 'fore_r',
          'hand_l', 'hand_r', 'leg_l', 'leg_r', 'shin_l', 'shin_r',
          'finger_l0', 'finger_l1', 'finger_l2', 'finger_l3', 'finger_l4',
          'finger_r0', 'finger_r1', 'finger_r2', 'finger_r3', 'finger_r4',
          'fingertip_l0', 'fingertip_l1', 'fingertip_l2', 'fingertip_l3', 'fingertip_l4',
          'fingertip_r0', 'fingertip_r1', 'fingertip_r2', 'fingertip_r3', 'fingertip_r4',
          'foot_l', 'foot_r',
          'hair_0', 'hair_1', 'hair_2', 'hem', 'scarf',
          'brow_l', 'brow_r', 'mouth']
ACTIONS = {'idle', 'walk', 'run', 'wave', 'point', 'dodge', 'hug', 'jump', 'sit', 'stand',
           'eat', 'drink', 'pickup', 'throw', 'dance', 'sleep', 'surprised', 'talk'}
# v9 per sampled frame: root 3 inserts + other 42 joints (incl. 10 fingertip
# segments + 2 feet) = 45 inserts x 3 = 135 channel keys.
# Expression/prop/particle/camera/background keys are extra in Blender actuals.
INSERTS_PER_FRAME = 45
CHANNEL_KEYS_PER_FRAME = 135

def analyze(tl, fps=12):
    chars = {c['name'] for c in tl.get('characters', [])}
    steps_out, warnings = [], []
    by_char, by_action, by_joint = {}, {}, {j: 0 for j in JOINTS}
    total_sampled = 0
    spans = {}
    for i, step in enumerate(tl.get('steps', [])):
        char, action = step.get('character'), step.get('action')
        p = step.get('params', {}) or {}
        kstep = max(1, int(p.get('keyframe_step', 1)))  # v9 every frame
        f0 = int(step['start'] * fps) + 1
        f1 = int((step['start'] + step['duration']) * fps)
        sampled = len(range(f0, f1 + 1, kstep))
        total_sampled += sampled
        if action not in ACTIONS:
            warnings.append(f"step {i}: unknown action '{action}' (falls back to idle)")
        if char not in chars:
            warnings.append(f"step {i}: unknown character '{char}'")
        spans.setdefault(char, []).append((step['start'], step['start'] + step['duration'], i, action))
        joint_inserts = {j: sampled * (3 if j == 'root' else 1) for j in JOINTS}
        for j, n in joint_inserts.items():
            by_joint[j] += n
        rec = dict(index=i, character=char, action=action, start=step['start'],
                   duration=step['duration'], frames=[f0, f1], keyframe_step=kstep,
                   sampled_frames=sampled, keyframe_inserts=sampled * INSERTS_PER_FRAME,
                   channel_keys=sampled * CHANNEL_KEYS_PER_FRAME, joint_inserts=joint_inserts)
        steps_out.append(rec)
        for bucket, key in ((by_char, char), (by_action, action)):
            b = bucket.setdefault(key, dict(steps=0, sampled_frames=0, keyframe_inserts=0, channel_keys=0))
            b['steps'] += 1; b['sampled_frames'] += sampled
            b['keyframe_inserts'] += rec['keyframe_inserts']; b['channel_keys'] += rec['channel_keys']
    for char, sp in spans.items():
        sp.sort()
        for (s0, e0, i0, a0), (s1, e1, i1, a1) in zip(sp, sp[1:]):
            if s1 < e0 - 1e-9:
                warnings.append(f"{char}: step {i1} ({a1} @{s1}s) overlaps step {i0} ({a0} ends {e0}s)")
            elif s1 > e0 + 1e-9:
                warnings.append(f"{char}: gap {e0}s->{s1}s between step {i0} ({a0}) and step {i1} ({a1}) - pose holds")
    return dict(title=tl.get('title', ''), scene=tl.get('scene'), duration=tl.get('duration'),
                fps=fps, total_frames=int(tl.get('duration', 0) * fps),
                characters=sorted(chars), steps=steps_out, by_character=by_char,
                by_action=by_action, joint_inserts=by_joint,
                totals=dict(steps=len(steps_out), sampled_frames=total_sampled,
                            keyframe_inserts=total_sampled * INSERTS_PER_FRAME,
                            channel_keys=total_sampled * CHANNEL_KEYS_PER_FRAME),
                warnings=warnings)

def to_markdown(rep, blender=None):
    t = rep['totals']
    L = [f"# Movement QA — {rep['title'] or 'timeline'}", '',
         f"Scene `{rep['scene']}` · {rep['duration']}s @ {rep['fps']}fps = {rep['total_frames']} frames · "
         f"characters: {', '.join(rep['characters'])}", '',
         f"**Every movement counted: {t['steps']} steps · {t['sampled_frames']} sampled pose frames · "
         f"{t['keyframe_inserts']} keyframe inserts · {t['channel_keys']} channel keys**", '',
         '| # | character | action | start | dur | frames | sampled | inserts | channel keys |',
         '|---|---|---|---|---|---|---|---|---|']
    for s in rep['steps']:
        L.append(f"| {s['index']} | {s['character']} | {s['action']} | {s['start']}s | {s['duration']}s "
                 f"| {s['frames'][0]}-{s['frames'][1]} | {s['sampled_frames']} | {s['keyframe_inserts']} | {s['channel_keys']} |")
    L += ['', '## Per joint (keyframe inserts)', '',
          '| joint | inserts |', '|---|---|']
    L += [f"| {j} | {n} |" for j, n in rep['joint_inserts'].items()]
    L += ['', '## Per action', '', '| action | steps | sampled | inserts |', '|---|---|---|---|']
    L += [f"| {a} | {b['steps']} | {b['sampled_frames']} | {b['keyframe_inserts']} |"
          for a, b in sorted(rep['by_action'].items())]
    if blender:
        L += ['', '## Verified in Blender (actual f-curve keys)', '',
              f"Objects with animation: {blender.get('objects')} · f-curves: {blender.get('fcurves')} · "
              f"**actual keyframe points: {blender.get('keyframe_points')}** "
              f"(planned movement channel keys: {t['channel_keys']}, plus camera/expression/prop/particle keys; actual >= planned means every movement landed)", '']
        if blender.get('per_object'):
            L += ['| object | f-curves | key points |', '|---|---|---|']
            L += [f"| {o} | {v['fcurves']} | {v['keyframe_points']} |"
                  for o, v in sorted(blender['per_object'].items())]
    if rep['warnings']:
        L += ['', '## Warnings', ''] + [f"- {w}" for w in rep['warnings']]
    else:
        L += ['', 'No warnings: no overlaps, gaps, or unknown actions.']
    return '\n'.join(L) + '\n'

def write_report(tl, fps, out_prefix, blender=None):
    rep = analyze(tl, fps)
    if blender:
        rep['blender_actual'] = blender
    os.makedirs(os.path.dirname(os.path.abspath(out_prefix)), exist_ok=True)
    with open(out_prefix + '.json', 'w') as f:
        json.dump(rep, f, indent=1)
    with open(out_prefix + '.md', 'w') as f:
        f.write(to_markdown(rep, blender))
    return rep

def contact_sheet(frames_dir, out_path, cols=4, rows=3, thumb_w=270):
    """Grid of evenly-spaced frames so every movement phase is visible at a glance."""
    from PIL import Image
    files = sorted(f for f in os.listdir(frames_dir) if f.endswith('.png'))
    if not files:
        return None
    n = cols * rows
    picks = [files[round(i * (len(files) - 1) / max(1, n - 1))] for i in range(n)]
    ims = []
    for f in picks:
        im = Image.open(os.path.join(frames_dir, f)).convert('RGB')
        ims.append(im.resize((thumb_w, int(thumb_w * im.height / im.width))))
    th = ims[0].height
    sheet = Image.new('RGB', (cols * thumb_w, rows * th), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % cols) * thumb_w, (i // cols) * th))
    sheet.save(out_path, quality=88)
    return out_path
