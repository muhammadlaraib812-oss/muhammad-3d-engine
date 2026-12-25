# Movement QA — Movement test: walk, wave, run, dodge, hug

Scene `kitchen` · 6s @ 6fps = 36 frames · characters: milo, shadow

**Every movement counted: 6 steps · 24 sampled pose frames · 288 keyframe inserts · 864 channel keys**

| # | character | action | start | dur | frames | sampled | inserts | channel keys |
|---|---|---|---|---|---|---|---|---|
| 0 | milo | walk | 0s | 2.5s | 1-15 | 5 | 60 | 180 |
| 1 | shadow | wave | 0s | 2.5s | 1-15 | 5 | 60 | 180 |
| 2 | milo | wave | 2.5s | 1.5s | 16-24 | 3 | 36 | 108 |
| 3 | shadow | point | 2.5s | 1.5s | 16-24 | 3 | 36 | 108 |
| 4 | milo | run | 4s | 2s | 25-36 | 4 | 48 | 144 |
| 5 | shadow | hug | 4s | 2s | 25-36 | 4 | 48 | 144 |

## Per joint (keyframe inserts)

| joint | inserts |
|---|---|
| root | 48 |
| torso | 24 |
| head | 24 |
| arm_l | 24 |
| arm_r | 24 |
| fore_l | 24 |
| fore_r | 24 |
| leg_l | 24 |
| leg_r | 24 |
| shin_l | 24 |
| shin_r | 24 |

## Per action

| action | steps | sampled | inserts |
|---|---|---|---|
| hug | 1 | 4 | 48 |
| point | 1 | 3 | 36 |
| run | 1 | 4 | 48 |
| walk | 1 | 5 | 60 |
| wave | 2 | 8 | 96 |

## Verified in Blender (actual f-curve keys)

Objects with animation: 23 · f-curves: 78 · **actual keyframe points: 870** (planned movement channel keys: 864, plus camera keys; actual minus camera = planned means every movement landed)

| object | f-curves | key points |
|---|---|---|
| Camera | 6 | 6 |
| milo_arm_l | 3 | 36 |
| milo_arm_r | 3 | 36 |
| milo_fore_l | 3 | 36 |
| milo_fore_r | 3 | 36 |
| milo_head | 3 | 36 |
| milo_leg_l | 3 | 36 |
| milo_leg_r | 3 | 36 |
| milo_root | 6 | 72 |
| milo_shin_l | 3 | 36 |
| milo_shin_r | 3 | 36 |
| milo_torso | 3 | 36 |
| shadow_arm_l | 3 | 36 |
| shadow_arm_r | 3 | 36 |
| shadow_fore_l | 3 | 36 |
| shadow_fore_r | 3 | 36 |
| shadow_head | 3 | 36 |
| shadow_leg_l | 3 | 36 |
| shadow_leg_r | 3 | 36 |
| shadow_root | 6 | 72 |
| shadow_shin_l | 3 | 36 |
| shadow_shin_r | 3 | 36 |
| shadow_torso | 3 | 36 |

No warnings: no overlaps, gaps, or unknown actions.
