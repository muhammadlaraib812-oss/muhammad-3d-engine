#!/usr/bin/env python3
"""Muhammad 3D Engine CLI.

  python3 cli.py render examples/test_movements.json --quality movie --out output/test.mp4
  python3 cli.py render examples/shadow_episode.json --quality balanced --lighting sunset --grade warm
  python3 cli.py qa examples/test_movements.json --fps 12     # count every movement, no render

Quality presets (render res -> samples): draft 270x480/4, balanced 360x640/8,
movie 450x800/16+GTAO+denoise, ultra 540x960/32+motion blur. Override with --width/--height.
Post chain: denoise (hqdn3d) -> motion interpolate 24fps -> lanczos upscale ->
sharpen -> color grade (movie|warm|vivid|none). Every render also writes a
movement QA report (<out>-movement-qa.md/.json) + contact sheet, counting and
verifying every single movement against Blender's actual f-curve keys.
"""
import argparse, os, subprocess, sys, glob, json
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
BLENDER = os.path.expanduser('~/workspace/tools/blender/blender-softwaregl')
RES = {'fast': (320, 568), 'draft': (270, 480), 'balanced': (360, 640), 'movie': (450, 800), 'ultra': (540, 960)}
GRADES = {'movie': 'eq=contrast=1.07:saturation=1.14:brightness=0.01',
          'warm': 'eq=contrast=1.05:saturation=1.10,colorbalance=rs=0.06:bs=-0.06',
          'vivid': 'eq=contrast=1.09:saturation=1.28',
          'none': ''}

def cmd_qa(a):
    from engine import qa as QA
    tl = json.load(open(a.timeline))
    prefix = a.out or os.path.join(ROOT, 'output', os.path.splitext(os.path.basename(a.timeline))[0] + '-movement-qa')
    blender = None
    bpath = os.path.join(ROOT, 'output', 'frames', 'movement-qa-blender.json')
    if a.with_blender and os.path.exists(bpath):
        blender = json.load(open(bpath))
    rep = QA.write_report(tl, a.fps, prefix, blender)
    sheet = QA.contact_sheet(os.path.join(ROOT, 'output', 'frames'), prefix + '-contact-sheet.jpg')
    t = rep['totals']
    print(f"QA {t['steps']} steps, {t['sampled_frames']} sampled frames, "
          f"{t['keyframe_inserts']} inserts, {t['channel_keys']} channel keys")
    for w in rep['warnings']:
        print('WARN', w)
    print('REPORT', prefix + '.md', sheet or '')
    return rep

def cmd_render(a):
    w0, h0 = RES[a.quality]
    width, height = a.width or w0, a.height or h0
    frames = os.path.join(ROOT, 'output', 'frames'); os.makedirs(frames, exist_ok=True)
    for f in glob.glob(frames + '/*.png'):
        os.remove(f)
    env = dict(os.environ, LD_LIBRARY_PATH=os.path.expanduser('~/workspace/tools/libs/usr/lib/x86_64-linux-gnu'))
    if a.quality in ('fast', 'draft'):
        env['ENGINE_FAST'] = '1'  # skip procedural noise nodes = much faster software-GL
    tl = json.load(open(a.timeline)); total = int(tl.get('duration', 6) * a.fps)
    base = ['xvfb-run', '-a', BLENDER, '-b', '--python', os.path.join(ROOT, 'engine', 'main.py'), '--',
            os.path.abspath(a.timeline), frames, str(width), str(height), str(a.fps),
            a.quality, a.lighting]
    jobs = max(1, a.jobs)
    if jobs > 1 and total >= jobs * 4:  # v4 parallel frame chunks
        bounds = [(1 + i * total // jobs, (i + 1) * total // jobs) for i in range(jobs)]
        procs = [subprocess.Popen(base + [str(s), str(e)], env=env) for s, e in bounds]
        for pr in procs:
            if pr.wait() != 0:
                raise SystemExit('render chunk failed')
    else:
        subprocess.run(base, check=True, env=env)
    out = os.path.join(ROOT, a.out) if not os.path.isabs(a.out) else a.out
    os.makedirs(os.path.dirname(out), exist_ok=True)
    w, h = a.upscale.split('x')
    vf = []
    if not a.no_denoise:
        vf.append('hqdn3d=2:1.5:4:3')
    vf.append('minterpolate=fps=24:mi_mode=mci')
    vf.append(f'scale={w}:{h}:flags=lanczos')
    if a.sharpen > 0:
        vf.append(f'unsharp=5:5:{a.sharpen}:5:5:0.0')
    if GRADES[a.grade]:
        vf.append(GRADES[a.grade])
    # v4 sound sync: synth cue WAV from timeline events and mux it in
    from engine.sound import collect_events, render_wav
    events = collect_events(tl)
    wav = os.path.join(frames, 'sound.wav')
    audio_args = []
    if events and not a.no_sound:
        render_wav(events, tl.get('duration', 6), wav)
        audio_args = ['-i', wav, '-c:a', 'aac', '-shortest']
        with open(os.path.splitext(out)[0] + '-sound-events.json', 'w') as fh:
            json.dump(events, fh, indent=1)
    subprocess.run(['ffmpeg', '-y', '-framerate', str(a.fps), '-i', os.path.join(frames, 'f_%04d.png')]
                   + audio_args + ['-vf', ','.join(vf), '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
                    '-crf', str(a.crf), '-preset', 'veryfast', out], check=True)
    # movement QA: planned counts vs Blender actual keys + contact sheet
    stem = os.path.splitext(out)[0]
    qa_args = argparse.Namespace(timeline=a.timeline, fps=a.fps, out=stem + '-movement-qa', with_blender=True)
    rep = cmd_qa(qa_args)
    from engine import qa as QA
    QA.contact_sheet(frames, stem + '-contact-sheet.jpg')
    print('DONE', out, f"{width}x{height} quality={a.quality} grade={a.grade}")
    return out

def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('render'); r.add_argument('timeline')
    r.add_argument('--out', default='output/render.mp4')
    r.add_argument('--quality', choices=list(RES), default='balanced')
    r.add_argument('--width', type=int); r.add_argument('--height', type=int)
    r.add_argument('--fps', type=int, default=12); r.add_argument('--upscale', default='1080x1920')
    r.add_argument('--lighting', default='auto',
                   choices=['auto', 'kitchen', 'street', 'sunset', 'night', 'studio'])
    r.add_argument('--grade', choices=list(GRADES), default='movie')
    r.add_argument('--sharpen', type=float, default=0.8)
    r.add_argument('--crf', type=int, default=18)
    r.add_argument('--no-denoise', action='store_true')
    r.add_argument('--jobs', type=int, default=2, help='parallel render chunks (v4)')
    r.add_argument('--no-sound', action='store_true')
    q = sub.add_parser('qa'); q.add_argument('timeline')
    q.add_argument('--fps', type=int, default=12); q.add_argument('--out')
    q.add_argument('--with-blender', action='store_true')
    a = ap.parse_args()
    cmd_render(a) if a.cmd == 'render' else cmd_qa(a)

if __name__ == '__main__':
    main()
