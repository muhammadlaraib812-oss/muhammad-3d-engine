# Muhammad 3D Animation Engine (Blender Pipeline)

Full-control, step-by-step editable 3D animation engine built on Blender 4.5.3 (CPU-adapted, no GPU needed).
Every movement is parametric and editable in a timeline JSON — edit one number, re-render, that exact movement changes.

## Quick start
```sh
python3 cli.py render examples/test_movements.json --quality balanced --out output/test.mp4
python3 cli.py render examples/shadow_episode.json --quality movie --lighting sunset --grade warm
python3 cli.py qa examples/test_movements.json --fps 12   # count every movement, no render
```

## Quality presets (clearer image, movie look)
| preset | render res | samples | extras |
|---|---|---|---|
| `draft` | 270x480 | 4 | fastest preview |
| `balanced` | 360x640 | 8 | soft shadows, default |
| `movie` | 450x800 | 16 | GTAO ambient occlusion + compositor denoise |
| `ultra` | 540x960 | 32 | GTAO + denoise + motion blur |

Override any time: `--width 720 --height 1280`. Output is always denoised
(ffmpeg hqdn3d), motion-interpolated to 24fps, lanczos-upscaled to 1080x1920,
sharpened (`--sharpen 0.8`) and color graded (`--grade movie|warm|vivid|none`).
Measured on this CPU VM: ~20s/frame balanced, ~1min/frame at 360x640/16,
~3min/frame at 540x960/32 — use `--fps 6` or `8` for long clips, interpolation
restores smooth 24fps.

## Shaders & lighting (v2)
- Procedural micro-detail on every material: noise bump + roughness variation
  (wood grain feel, road/grass texture, cloth weave scale per material)
- Subsurface scattering skin, sheen cloth/hair, clearcoat shoes/painted props
- Movie 3-point lighting rigs with soft shadows (large sun angle + shadow
  jitter + area fill + rim light): `--lighting kitchen|street|sunset|night|studio`
  (default: from timeline `lighting`/`scene`). AgX filmic color.
- Timeline can also set `"lighting":"sunset"` per episode.

## Movement QA — count every single movement
Every render writes `<out>-movement-qa.md` + `.json` and `<out>-contact-sheet.jpg`:
per step/character/action/joint keyframe counts, planned vs Blender's actual
f-curve key points (must match, +camera keys), overlap/gap/unknown warnings.
`python3 cli.py qa <timeline>` runs the count alone in <1s.

## Edit a video step by step (timeline JSON)
Each step = one movement for one character:
```json
{"character":"milo","start":3,"duration":4,"action":"walk",
 "params":{"amplitude":1.0,"speed":1.0,"move_to":[-0.6,0,0],"facing_deg":0,"keyframe_step":3}}
```
Actions: `idle walk run wave point dodge hug jump`
Params: `amplitude` (how big), `speed`, `move_to` [x,y,z], `facing_deg`, `distance` (dodge), `height` (jump), `keyframe_step` (keyframe density).
Camera: list of `{time, loc, look}` keyframes. Scene: `kitchen` (approved image 1) or `street` (approved image 3).

## Modules
- `engine/character.py` — rig: root/torso/head, shoulder+elbow arms, hip+knee legs (real limb pivots)
- `engine/movements.py` — pose math per action; edit here for new movements
- `engine/scene.py` — kitchen/street set builder + camera controls
- `engine/materials.py` — v2 shaders + 5 movie lighting presets
- `engine/qa.py` — movement counting/verification + contact sheets
- `engine/main.py` — Blender entry: timeline → keyframes → PNG sequence + actual key dump
- `cli.py` — render/qa commands + denoise/interpolate/upscale/sharpen/grade
- `examples/` — shadow episode + movement test timelines

## GitHub
Local git repo, ready to push. Create empty repo `muhammad-3d-engine` on
github.com, then:
```sh
git remote add origin https://github.com/muhammadlaraib812-oss/muhammad-3d-engine.git
git push -u origin master
```

## Honest limits
- CPU only (no GPU): render low-res + interpolate + upscale; clearer than v1,
  still soft vs native 1080p. Ultra/movie presets are minutes per frame.
- Blocky stylized characters (WeirdVale look), not photoreal humans. True photoreal needs GPU/AI video.
- Procedural sets; add props in `scene.py` as plain boxes/cylinders/spheres.

## v4 — stronger / powerful / excellent
- **Facial expressions**: smile/happy/surprise/sleep face planes auto-switch per
  action, or `"expression":"happy"` in step params. Shadow eyes scale instead.
- **Lip sync basics**: `"talk":"hello bro"` (or action `talk`) drives mouth
  openness from vowels + brow raises; eat/drink/surprised animate mouth too.
- **Hand/finger poses**: 3 fingers + thumb per hand, poses
  `open|fist|point|grip|spread` via `"hand_pose"` (auto per action), spread wiggle.
- **Secondary motion**: hair tufts, shirt hem, scarf tail lag behind body
  (energy scales with dance/run/jump vs sleep).
- **Particles**: hearts/sparkles/dust/zzz, auto for dance/hug/surprised/sleep
  or `"particles":"hearts","particle_count":14`. Deterministic keyframed meshes.
- **Depth of field**: timeline `"dof":{"focus":"milo","fstop":2.4}`.
- **Better proportions/detail**: tapered torso, hips/belt, neck, shoulders,
  elbows/knees, ears, nose, cheeks, jaw, fringe, shoe soles, red scarf.
- **New movements**: `eat drink pickup throw dance sleep surprised talk`
  (held apple/cup/ball props, throw ball arc to `"throw_to":[x,y,z]`,
  dance spin `"spin_deg"`, sleep lies back with Zzz).
- **Sound sync hooks**: steps auto-emit cues (munch/sip/whoosh/beat/snore/pop/
  sparkle/blip/step...), explicit `"sound":[{"time":1.2,"cue":"pop"}]`;
  CLI synths a WAV and muxes AAC into the MP4 + writes `<out>-sound-events.json`.
  `--no-sound` to skip.
- **Faster render**: `--quality fast` (320x568/2 samples, noise shaders off,
  512 shadow maps), persistent data, parallel frame chunks `--jobs 2`,
  ffmpeg veryfast. QA now counts 29 joints = 30 inserts/90 channel keys
  per sampled frame.
- Sample: `examples/test_v4.json` (eat→drink→pickup→throw→dance→surprised→talk,
  shadow wave→dance→hug→point→sleep, DOF + particles + sound).

## v5 — polish: clear picture view
- **Higher render resolution defaults**: draft 360x640/8, **balanced 450x800/8 (default)**,
  movie 540x960/32+GTAO+compositor denoise+sharpen, ultra 720x1280/48+motion blur.
  TAA samples = anti-aliasing (crisp edges, no jaggies).
- **Post chain polished**: light hqdn3d denoise (keeps detail) -> 24fps interpolation ->
  lanczos+accurate_rnd upscale 1080x1920 -> **CAS contrast-adaptive sharpen** ->
  unsharp 1.0 -> `polished` grade (contrast/saturation/curve) -> x264 `tune=animation`, crf 16.
- **Scene polish**: kitchen walls/floor extended (no grey bands), real window
  (frame + sky pane + cross bars + sun), cabinets/knobs, wall art, clock, pendant
  lights, rug, floor plank seams; street ground/sky backdrop widened.
- **Cleaner surfaces**: bump strength scaled down (no speckle grain), finer noise
  detail, Smart texture interpolation for face/shirt, polished kitchen lighting
  (stronger fill/rim, tighter sun angle = crisper shadows).
- **Camera**: 46mm lens, closer/cleaner framing in `examples/test_v5.json`
  (less empty floor), gentler DOF f/4.5 so background stays clear.
- **Sharpness measure**: `python3 cli.py sharpness output/test_v4.mp4 output/test_v5.mp4`
  (Laplacian variance + Tenengrad on sampled frames, same 1080x1920 output).
- Sample: `examples/test_v5.json` = same movements as v4, polished picture;
  render: `python3 cli.py render examples/test_v5.json --quality balanced --fps 6 --jobs 4 --out output/test_v5.mp4`

## v6 — no pixel tearing during movement
- **Root cause fixed**: v5 sample rendered 50 frames at 5fps, then ffmpeg
  `minterpolate=mci` invented 181 frames — invented pixels tore/broke around
  moving characters. v6 default is **native 24fps render, `--interp none`**:
  every output frame is a real Blender frame, nothing invented.
- `--interp blend|mci` still available for low-fps previews (mci now uses
  aobmc/bidir/vsbmc), but never default. Low-fps renders duplicate frames
  (`fps=24`) instead of inventing pixels.
- **Motion blur ON** for draft/balanced/movie/ultra (shutter 0.35, CENTER):
  natural blur hides strobing. TAA samples raised (balanced 16) = temporal AA.
- Temporal denoise removed (spatial-only hqdn3d) — it smeared moving pixels.
  Gentler CAS 0.35 + unsharp 0.6 (heavy sharpen halos looked like tearing).
  x264 crf14, preset slow, aq-mode=3, deblock -1.
- **Character detail**: collar, buttons, pocket, stripe, hair side panels,
  shoe toes, pant cuffs, smoother spheres.
- **Environment detail**: fridge, stove+kettle, backsplash tiles, curtains,
  plant, books, fruit bowl, tablecloth, rug pattern stripes.
- Sample `examples/test_v6.json`: run→360° dance→jump (fast movement proof).
  Rendered native 24fps preview preset (96 real frames = 96 output frames,
  zero invented). Preview = 1 TAA sample, no shadows, fast materials; balanced/movie add motion blur + shadows.

## v7 — cinematic grade + better animation + living background
- **Color grading**: `--grade cinematic` (new default, teal shadows / orange
  highlights + S-curve + vignette), `teal_orange` (stronger blockbuster),
  `golden` (warm golden-hour), `warm` improved; polished/movie/vivid kept.
- **Animation quality**: smootherstep (quintic) travel easing, ease-out-back
  overshoot, anticipation crouch before jump / freeze before surprised,
  landing squash, squash & stretch on root (volume-preserving, feet planted,
  per-step `"squash":0..1.5` param), forearm/head follow-through lag,
  wave arm raise overshoot, pickup effort + lift overshoot. QA now counts
  root scale: 31 inserts / 93 channel keys per sampled frame.
- **Animated background** (`engine/background.py`, on by default,
  timeline `"background":{"enabled":true,"speed":1.0}`): kitchen window
  clouds drift + sun pulse, pendant sway, clock hour/minute hands move,
  plant sway, curtain breeze, kettle steam rising, dust motes; street sky
  clouds, tree sway, falling leaves, passing car.
- Native 24fps, no interpolation tearing (v6 rule kept).
- Sample `examples/test_v7.json`: run→jump (anticipation/squash)→dance,
  shadow wave→surprised→dance, animated kitchen, cinematic grade.

## v8 — best in everything
- **Face/character**: new 1024px transparent expression textures (detailed iris +
  highlights, teeth/tongue happy, wide surprise, sleep), chibi bigger head,
  hair shine, sleeve cuffs, shoe laces, **blinking** every ~3.2s.
- **Environment**: window light patch, wall panels, hanging pans, plates,
  toaster+toast, ceiling beam, second chair, extra art; street lamps, fence,
  flowers. Kitchen practical lights: window glow + pendant point lights.
- **Shadows**: fake grounded contact-shadow blob per character (shrinks when
  airborne) for preview speed; real ray shadows in fast/draft+ with only
  characters casting + only sun casting (software-GL speed fix).
- **Camera moves**: timeline camera keys now support `"lens"` (dolly-in,
  pan, close-up, pull-back) with smooth bezier auto-clamped easing.
- **Transitions**: `"transition":"fade"` (default) fade in/out in post.
- **Sound**: cheerful C-Am-F-G music bed (pads+bass+arpeggio) under SFX,
  room echo, soft-clip limiter. `"music":false` to disable.
- **Grade**: new default `--grade best` (cinematic teal-orange + vibrance).
- **Fluidity**: keyframes every frame by default (keyframe_step 1), native
  24fps, zero interpolation tearing.
- Sample: `examples/test_v8.json` -> `output/test_v8.mp4` (run, wave, talk
  close-up with hearts, dance; camera dolly/pan/close-up/pull-back).

## v8.1 bright fix
- No fade-from-black by default (first frame/thumbnail was black on phone); opt in `"transition":"fade"`.
- `best` grade brightened: lifted shadows, no vignette. Explicit BT.709 limited-range color tags + faststart for phone players. CLI prints BRIGHTNESS YAVG guard for first/mid frame.

## v9 — face / hands / full body / background: pixels + animation greatly improved
- **Face pixels**: 2048px expression textures drawn at 4096 and downscaled
  (`tools/make_face_textures.py`, rerun to regenerate `assets/face_*.png` +
  `assets/eyes_*.png`): iris radial gradient, sclera, lashes, teeth/tongue,
  soft blush, freckles. **Separate eyes layer** — smooth blink + eye-look
  animate only the eyes, the whole face never squashes. Viseme lip-sync:
  mouth width/height per sound (a/o/e/i/u/m/b/p), brow follow.
- **Hand pixels/animation**: real hand = 4 fingers + thumb, **2 segments each**
  with knuckle spheres and nails, wrist joint. Distal segment lags proximal,
  fingers spread/wiggle in wave/spread, live micro-motion always.
- **Full body**: ankle + foot joints with heel-toe roll in walk/run, pointed
  toes in jump, toe taps in dance; pelvis/shoulder counter-rotation, head
  stabilisation, wrist lag; idle breathing/weight-shift. Smoother geometry:
  32x22 spheres, 3-segment bevels.
- **Background pixels/animation**: birds fly past the window (wing flap),
  clock second hand, toast pops, hanging pans sway, 14 dust motes, fridge
  magnets, extra window muntins, tile grout lines (plus v7 clouds/pendants/
  curtains/plant/steam/clock hands).
- **Sharper render**: new `--quality sharp` = 450x800 native + 2x TAA +
  contact shadows (540x960/4-sample/blur measured too slow on this CPU), fast materials (CPU-feasible), upscale
  1080x1920, CAS 0.45. Native 24fps, no interpolation tearing, bright
  `best` grade, no fade-from-black (v8.1 rules kept).
- QA counts v9 joints: 45 inserts / 135 channel keys per sampled frame
  (incl. 10 fingertip segments + 2 feet).
- Sample: `examples/test_v9.json` -> `output/test_v9.mp4`
  (run -> wave close-up -> talk -> jump -> dance).
