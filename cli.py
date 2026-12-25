#!/usr/bin/env python3
"""Muhammad 3D Engine CLI.

  python3 cli.py render examples/test_movements.json --quality movie --out output/test.mp4
  python3 cli.py render examples/shadow_episode.json --quality balanced --lighting sunset --grade warm
  python3 cli.py qa examples/test_movements.json --fps 12     # count every movement, no render

Quality presets v5 (render res -> TAA samples): draft 360x640/8, balanced 450x800/8 (default, clear+CPU-usable),
movie 540x960/32+GTAO+denoise, ultra 720x1280/48+motion blur. Override with --width/--height.
v6 NO-TEARING: native 24fps render by default, NO minterpolate (invented frames tore pixels in v5).
Post chain: spatial-only denoise -> lanczos upscale -> gentle CAS sharpen ->
unsharp -> polished color grade (polished|movie|warm|vivid|none), x264 tune=animation crf16. Every render also writes a
movement QA report (<out>-movement-qa.md/.json) + contact sheet, counting and
verifying every single movement against Blender's actual f-curve keys.
"""
import argparse, os, subprocess, sys, glob, json
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
BLENDER = os.path.expanduser('~/workspace/tools/blender/blender-softwaregl')
RES = {'preview': (360, 640), 'fast': (320, 568), 'draft': (360, 640), 'balanced': (450, 800), 'movie': (540, 960), 'ultra': (720, 1280), 'sharp': (450, 800)}  # v9 sharp: 450x800 native pixels (540 measured too slow CPU), CPU-feasible
# v7 cinematic color grading: teal shadows / orange highlights (blockbuster
# teal-orange), warm golden-hour, plus the v5/v6 polished/movie/vivid looks.
GRADES = {
 'cinematic': ("curves=all='0/0.015 0.25/0.21 0.5/0.5 0.75/0.81 1/0.99',"
               "colorbalance=rs=-0.14:gs=0.05:bs=0.16:rm=0.03:gm=0.0:bm=-0.03:rh=0.16:gh=0.04:bh=-0.16,"
               "eq=contrast=1.10:saturation=1.18:brightness=0.005,vignette=PI/5"),
 'teal_orange': ("curves=all='0/0.02 0.3/0.26 0.7/0.76 1/1',"
                 "colorbalance=rs=-0.20:gs=0.07:bs=0.22:rm=-0.02:gm=0.02:bm=0.02:rh=0.22:gh=0.05:bh=-0.22,"
                 "eq=contrast=1.13:saturation=1.24,vignette=PI/4.5"),
 'golden': ("curves=all='0/0.02 0.25/0.24 0.75/0.80 1/1',"
            "colorbalance=rs=0.10:gs=0.02:bs=-0.10:rm=0.08:gm=0.01:bm=-0.06:rh=0.14:gh=0.05:bh=-0.14,"
            "eq=contrast=1.06:saturation=1.20:brightness=0.015,vignette=PI/5.5"),
 'polished': 'eq=contrast=1.08:saturation=1.16:brightness=0.012,curves=all=0/0 0.25/0.23 0.75/0.78 1/1',
 'movie': 'eq=contrast=1.07:saturation=1.14:brightness=0.01',
 'warm': ("eq=contrast=1.05:saturation=1.14,"
          "colorbalance=rs=0.08:gs=0.01:bs=-0.08:rm=0.05:bm=-0.04:rh=0.10:gh=0.03:bh=-0.10"),
 'vivid': 'eq=contrast=1.09:saturation=1.28',
 # v8.1 bright fix: lifted shadows, no vignette (dark corners read as 'black' on phone)
 'best': ("curves=all='0/0.02 0.22/0.21 0.5/0.52 0.78/0.83 1/1',"
          "colorbalance=rs=-0.08:gs=0.04:bs=0.11:rm=0.04:gm=0.01:bm=-0.02:rh=0.16:gh=0.05:bh=-0.13,"
          "eq=contrast=1.10:saturation=1.24:brightness=0.01,vibrance=intensity=0.15"),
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
    if a.quality in ('preview', 'fast', 'draft', 'sharp'):  # v9 sharp keeps fast materials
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
        vf.append('hqdn3d=1.0:0.7:0:0')  # v6 spatial-only: temporal denoise smeared moving pixels
    # v6 tearing fix: native fps frames only. minterpolate mci invented frames and
    # tore character edges during fast movement (v5: 50 real -> 231 frames).
    if a.interp == 'mci' and a.fps < 24:
        vf.append('minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1')
    elif a.interp == 'blend' and a.fps < 24:
        vf.append('minterpolate=fps=24:mi_mode=blend')
    elif a.fps != 24:
        vf.append('fps=24')  # duplicate/drop only, never invent pixels
    vf.append(f'scale={w}:{h}:flags=lanczos+accurate_rnd+full_chroma_inp')
    # NOTE: no setparams range tag here - tagging full-range PNG frames as limited washed colors yellow; encoder bt709/tv tags below do proper conversion
    vf.append('cas=0.45')  # v9 a touch more detail, still halo-safe
    if a.sharpen > 0:
        vf.append(f'unsharp=5:5:{a.sharpen}:5:5:0.0')
    if GRADES[a.grade]:
        vf.append(GRADES[a.grade])
    tr=tl.get('transition','none')  # v8.1: NO fade by default - fade-from-black made first frame/thumbnail black on phone; opt in with "transition":"fade"
    if tr=='fade':
        d=float(tl.get('duration',6)); vf.append(f'fade=t=in:st=0:d=0.35,fade=t=out:st={max(0,d-0.45):.2f}:d=0.45')
    # v4 sound sync: synth cue WAV from timeline events and mux it in
    from engine.sound import collect_events, render_wav
    events = collect_events(tl)
    wav = os.path.join(frames, 'sound.wav')
    audio_args = []
    if (events or tl.get('music', True)) and not a.no_sound:
        render_wav(events, tl.get('duration', 6), wav, music=tl.get('music', True))  # v8 music bed
        audio_args = ['-i', wav, '-c:a', 'aac', '-shortest']
        with open(os.path.splitext(out)[0] + '-sound-events.json', 'w') as fh:
            json.dump(events, fh, indent=1)
    subprocess.run(['ffmpeg', '-y', '-framerate', str(a.fps), '-i', os.path.join(frames, 'f_%04d.png')]
                   + audio_args + ['-vf', ','.join(vf), '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
                    '-crf', str(a.crf), '-preset', 'slow', '-tune', 'animation', '-g', '48', '-x264-params', 'aq-mode=3:deblock=-1,-1:psy-rd=1.0', '-profile:v', 'high',
                    '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv',
                    '-movflags', '+faststart', out], check=True)
    # v8.1 brightness guard: first/mid frame must not be black (fade bug)
    for t in (0, float(tl.get('duration',6))/2):
        r=subprocess.run(['ffmpeg','-v','info','-ss',str(t),'-i',out,'-frames:v','1','-vf','signalstats,metadata=print:key=lavfi.signalstats.YAVG','-f','null','-'],capture_output=True,text=True)
        y=[l.split('=')[-1] for l in r.stderr.splitlines() if 'YAVG' in l]
        print(f'BRIGHTNESS t={t}s YAVG={y[-1] if y else "?"}')
        if y and float(y[-1])<60: print('WARN dark frame - check fade/grade/lighting')
    # movement QA: planned counts vs Blender actual keys + contact sheet
    stem = os.path.splitext(out)[0]
    qa_args = argparse.Namespace(timeline=a.timeline, fps=a.fps, out=stem + '-movement-qa', with_blender=True)
    rep = cmd_qa(qa_args)
    from engine import qa as QA
    QA.contact_sheet(frames, stem + '-contact-sheet.jpg')
    print('DONE', out, f"{width}x{height} quality={a.quality} grade={a.grade}")
    return out

def cmd_sharpness(a):
    from engine.sharpness import measure
    for path in a.videos:
        r = measure(path)
        print(f"SHARPNESS {path} laplacian_var={r['laplacian_var']:.1f} tenengrad={r['tenengrad']:.1f} frames={r['frames']} {r['width']}x{r['height']}")

def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('render'); r.add_argument('timeline')
    r.add_argument('--out', default='output/render.mp4')
    r.add_argument('--quality', choices=list(RES), default='balanced')
    r.add_argument('--width', type=int); r.add_argument('--height', type=int)
    r.add_argument('--fps', type=int, default=24, help='native render fps (v6 default 24 = no tearing)');
    r.add_argument('--interp', choices=['none','blend','mci'], default='none', help='frame interpolation; none=native frames only (recommended)'); r.add_argument('--upscale', default='1080x1920')
    r.add_argument('--lighting', default='auto',
                   choices=['auto', 'kitchen', 'street', 'sunset', 'night', 'studio'])
    r.add_argument('--grade', choices=list(GRADES), default='best',
                   help='v8 color grade (default best cinematic)')
    r.add_argument('--sharpen', type=float, default=0.6)
    r.add_argument('--crf', type=int, default=14)
    r.add_argument('--no-denoise', action='store_true')
    r.add_argument('--jobs', type=int, default=2, help='parallel render chunks (v4)')
    r.add_argument('--no-sound', action='store_true')
    q = sub.add_parser('qa'); q.add_argument('timeline')
    q.add_argument('--fps', type=int, default=12); q.add_argument('--out')
    q.add_argument('--with-blender', action='store_true')
    sh = sub.add_parser('sharpness'); sh.add_argument('videos', nargs='+')
    a = ap.parse_args()
    cmd_render(a) if a.cmd == 'render' else cmd_qa(a) if a.cmd == 'qa' else cmd_sharpness(a)

if __name__ == '__main__':
    main()
