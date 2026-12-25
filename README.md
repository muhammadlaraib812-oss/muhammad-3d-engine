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
