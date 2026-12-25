# Movement QA — v6 no-tearing native 24fps + detailed character/environment

Scene `kitchen` · 4s @ 24fps = 96 frames · characters: milo, shadow

**Every movement counted: 6 steps · 98 sampled pose frames · 2940 keyframe inserts · 8820 channel keys**

| # | character | action | start | dur | frames | sampled | inserts | channel keys |
|---|---|---|---|---|---|---|---|---|
| 0 | milo | run | 0s | 1.2s | 1-28 | 14 | 420 | 1260 |
| 1 | milo | dance | 1.2s | 1.6s | 29-67 | 20 | 600 | 1800 |
| 2 | milo | jump | 2.8s | 1.2s | 68-96 | 15 | 450 | 1350 |
| 3 | shadow | dance | 0s | 1.8s | 1-43 | 22 | 660 | 1980 |
| 4 | shadow | jump | 1.8s | 1.0s | 44-67 | 12 | 360 | 1080 |
| 5 | shadow | wave | 2.8s | 1.2s | 68-96 | 15 | 450 | 1350 |

## Per joint (keyframe inserts)

| joint | inserts |
|---|---|
| root | 196 |
| torso | 98 |
| head | 98 |
| arm_l | 98 |
| arm_r | 98 |
| fore_l | 98 |
| fore_r | 98 |
| hand_l | 98 |
| hand_r | 98 |
| leg_l | 98 |
| leg_r | 98 |
| shin_l | 98 |
| shin_r | 98 |
| finger_l0 | 98 |
| finger_l1 | 98 |
| finger_l2 | 98 |
| finger_l3 | 98 |
| finger_r0 | 98 |
| finger_r1 | 98 |
| finger_r2 | 98 |
| finger_r3 | 98 |
| hair_0 | 98 |
| hair_1 | 98 |
| hair_2 | 98 |
| hem | 98 |
| scarf | 98 |
| brow_l | 98 |
| brow_r | 98 |
| mouth | 98 |

## Per action

| action | steps | sampled | inserts |
|---|---|---|---|
| dance | 2 | 42 | 1260 |
| jump | 2 | 27 | 810 |
| run | 1 | 14 | 420 |
| wave | 1 | 15 | 450 |

## Verified in Blender (actual f-curve keys)

Objects with animation: 101 · f-curves: 492 · **actual keyframe points: 9474** (planned movement channel keys: 8820, plus camera/expression/prop/particle keys; actual >= planned means every movement landed)

| object | f-curves | key points |
|---|---|---|
| Camera | 6 | 6 |
| fx_hearts_68_0 | 9 | 18 |
| fx_hearts_68_1 | 9 | 18 |
| fx_hearts_68_2 | 9 | 18 |
| fx_hearts_68_3 | 9 | 18 |
| fx_hearts_68_4 | 9 | 18 |
| fx_hearts_68_5 | 9 | 18 |
| fx_hearts_68_6 | 9 | 18 |
| fx_hearts_68_7 | 9 | 18 |
| fx_hearts_68_8 | 9 | 18 |
| fx_hearts_68_9 | 9 | 18 |
| fx_sparkles_1_0 | 9 | 18 |
| fx_sparkles_1_1 | 9 | 18 |
| fx_sparkles_1_2 | 9 | 18 |
| fx_sparkles_1_3 | 9 | 18 |
| fx_sparkles_1_4 | 9 | 18 |
| fx_sparkles_1_5 | 9 | 18 |
| fx_sparkles_1_6 | 9 | 18 |
| fx_sparkles_1_7 | 9 | 18 |
| fx_sparkles_1_8 | 9 | 18 |
| fx_sparkles_1_9 | 9 | 18 |
| fx_sparkles_29_0 | 9 | 18 |
| fx_sparkles_29_1 | 9 | 18 |
| fx_sparkles_29_2 | 9 | 18 |
| fx_sparkles_29_3 | 9 | 18 |
| fx_sparkles_29_4 | 9 | 18 |
| fx_sparkles_29_5 | 9 | 18 |
| fx_sparkles_29_6 | 9 | 18 |
| fx_sparkles_29_7 | 9 | 18 |
| fx_sparkles_29_8 | 9 | 18 |
| fx_sparkles_29_9 | 9 | 18 |
| milo_arm_l | 3 | 147 |
| milo_arm_r | 3 | 147 |
| milo_brow_l | 3 | 147 |
| milo_brow_r | 3 | 147 |
| milo_face_happy | 3 | 9 |
| milo_face_sleep | 3 | 9 |
| milo_face_smile | 3 | 9 |
| milo_face_surprise | 3 | 9 |
| milo_finger_l0 | 3 | 147 |
| milo_finger_l1 | 3 | 147 |
| milo_finger_l2 | 3 | 147 |
| milo_finger_l3 | 3 | 147 |
| milo_finger_r0 | 3 | 147 |
| milo_finger_r1 | 3 | 147 |
| milo_finger_r2 | 3 | 147 |
| milo_finger_r3 | 3 | 147 |
| milo_fore_l | 3 | 147 |
| milo_fore_r | 3 | 147 |
| milo_hair_0 | 3 | 147 |
| milo_hair_1 | 3 | 147 |
| milo_hair_2 | 3 | 147 |
| milo_hand_l | 3 | 147 |
| milo_hand_r | 3 | 147 |
| milo_head | 3 | 147 |
| milo_hem | 3 | 147 |
| milo_leg_l | 3 | 147 |
| milo_leg_r | 3 | 147 |
| milo_mouth | 3 | 147 |
| milo_prop_apple | 3 | 9 |
| milo_prop_ball | 3 | 9 |
| milo_prop_cup | 3 | 9 |
| milo_root | 6 | 294 |
| milo_scarf | 3 | 147 |
| milo_shin_l | 3 | 147 |
| milo_shin_r | 3 | 147 |
| milo_torso | 3 | 147 |
| shadow_arm_l | 3 | 147 |
| shadow_arm_r | 3 | 147 |
| shadow_brow_l | 3 | 147 |
| shadow_brow_r | 3 | 147 |
| shadow_eye | 3 | 9 |
| shadow_eye.001 | 3 | 9 |
| shadow_finger_l0 | 3 | 147 |
| shadow_finger_l1 | 3 | 147 |
| shadow_finger_l2 | 3 | 147 |
| shadow_finger_l3 | 3 | 147 |
| shadow_finger_r0 | 3 | 147 |
| shadow_finger_r1 | 3 | 147 |
| shadow_finger_r2 | 3 | 147 |
| shadow_finger_r3 | 3 | 147 |
| shadow_fore_l | 3 | 147 |
| shadow_fore_r | 3 | 147 |
| shadow_hair_0 | 3 | 147 |
| shadow_hair_1 | 3 | 147 |
| shadow_hair_2 | 3 | 147 |
| shadow_hand_l | 3 | 147 |
| shadow_hand_r | 3 | 147 |
| shadow_head | 3 | 147 |
| shadow_hem | 3 | 147 |
| shadow_leg_l | 3 | 147 |
| shadow_leg_r | 3 | 147 |
| shadow_mouth | 3 | 147 |
| shadow_prop_apple | 3 | 9 |
| shadow_prop_ball | 3 | 9 |
| shadow_prop_cup | 3 | 9 |
| shadow_root | 6 | 294 |
| shadow_scarf | 3 | 147 |
| shadow_shin_l | 3 | 147 |
| shadow_shin_r | 3 | 147 |
| shadow_torso | 3 | 147 |

No warnings: no overlaps, gaps, or unknown actions.
