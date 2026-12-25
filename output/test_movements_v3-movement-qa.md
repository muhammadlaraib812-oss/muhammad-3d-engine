# Movement QA — Walk fix + collision + sit/stand

Scene `kitchen` · 9s @ 6fps = 54 frames · characters: milo, shadow

**Every movement counted: 10 steps · 56 sampled pose frames · 672 keyframe inserts · 2016 channel keys**

| # | character | action | start | dur | frames | sampled | inserts | channel keys |
|---|---|---|---|---|---|---|---|---|
| 0 | milo | walk | 0s | 2s | 1-12 | 6 | 72 | 216 |
| 1 | milo | sit | 2s | 1.6s | 13-21 | 5 | 60 | 180 |
| 2 | milo | stand | 3.6s | 1.6s | 22-31 | 5 | 60 | 180 |
| 3 | milo | walk | 5.2s | 2.3s | 32-45 | 7 | 84 | 252 |
| 4 | milo | wave | 7.5s | 1.5s | 46-54 | 5 | 60 | 180 |
| 5 | shadow | wave | 0s | 2s | 1-12 | 6 | 72 | 216 |
| 6 | shadow | point | 2s | 1.6s | 13-21 | 5 | 60 | 180 |
| 7 | shadow | idle | 3.6s | 1.6s | 22-31 | 5 | 60 | 180 |
| 8 | shadow | hug | 5.2s | 2.3s | 32-45 | 7 | 84 | 252 |
| 9 | shadow | wave | 7.5s | 1.5s | 46-54 | 5 | 60 | 180 |

## Per joint (keyframe inserts)

| joint | inserts |
|---|---|
| root | 112 |
| torso | 56 |
| head | 56 |
| arm_l | 56 |
| arm_r | 56 |
| fore_l | 56 |
| fore_r | 56 |
| leg_l | 56 |
| leg_r | 56 |
| shin_l | 56 |
| shin_r | 56 |

## Per action

| action | steps | sampled | inserts |
|---|---|---|---|
| hug | 1 | 7 | 84 |
| idle | 1 | 5 | 60 |
| point | 1 | 5 | 60 |
| sit | 1 | 5 | 60 |
| stand | 1 | 5 | 60 |
| walk | 2 | 13 | 156 |
| wave | 3 | 16 | 192 |

## Verified in Blender (actual f-curve keys)

Objects with animation: 23 · f-curves: 78 · **actual keyframe points: 2022** (planned movement channel keys: 2016, plus camera keys; actual minus camera = planned means every movement landed)

| object | f-curves | key points |
|---|---|---|
| Camera | 6 | 6 |
| milo_arm_l | 3 | 84 |
| milo_arm_r | 3 | 84 |
| milo_fore_l | 3 | 84 |
| milo_fore_r | 3 | 84 |
| milo_head | 3 | 84 |
| milo_leg_l | 3 | 84 |
| milo_leg_r | 3 | 84 |
| milo_root | 6 | 168 |
| milo_shin_l | 3 | 84 |
| milo_shin_r | 3 | 84 |
| milo_torso | 3 | 84 |
| shadow_arm_l | 3 | 84 |
| shadow_arm_r | 3 | 84 |
| shadow_fore_l | 3 | 84 |
| shadow_fore_r | 3 | 84 |
| shadow_head | 3 | 84 |
| shadow_leg_l | 3 | 84 |
| shadow_leg_r | 3 | 84 |
| shadow_root | 6 | 168 |
| shadow_shin_l | 3 | 84 |
| shadow_shin_r | 3 | 84 |
| shadow_torso | 3 | 84 |

No warnings: no overlaps, gaps, or unknown actions.
