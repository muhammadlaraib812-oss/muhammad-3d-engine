# Movement QA — v5 polished clear picture (same movements as v4)

Scene `kitchen` · 10s @ 5fps = 50 frames · characters: milo, shadow

**Every movement counted: 13 steps · 52 sampled pose frames · 1560 keyframe inserts · 4680 channel keys**

| # | character | action | start | dur | frames | sampled | inserts | channel keys |
|---|---|---|---|---|---|---|---|---|
| 0 | milo | eat | 0s | 1.6s | 1-8 | 4 | 120 | 360 |
| 1 | milo | drink | 1.6s | 1.4s | 9-15 | 4 | 120 | 360 |
| 2 | milo | pickup | 3.0s | 1.2s | 16-21 | 3 | 90 | 270 |
| 3 | milo | throw | 4.2s | 1.3s | 22-27 | 3 | 90 | 270 |
| 4 | milo | dance | 5.5s | 2.0s | 28-37 | 5 | 150 | 450 |
| 5 | milo | surprised | 7.5s | 1.0s | 38-42 | 3 | 90 | 270 |
| 6 | milo | talk | 8.5s | 1.5s | 43-50 | 4 | 120 | 360 |
| 7 | shadow | wave | 0s | 1.6s | 1-8 | 4 | 120 | 360 |
| 8 | shadow | dance | 1.6s | 2.2s | 9-19 | 6 | 180 | 540 |
| 9 | shadow | hug | 3.8s | 1.7s | 20-27 | 4 | 120 | 360 |
| 10 | shadow | point | 5.5s | 1.2s | 28-33 | 3 | 90 | 270 |
| 11 | shadow | idle | 6.7s | 0.8s | 34-37 | 2 | 60 | 180 |
| 12 | shadow | sleep | 7.5s | 2.5s | 38-50 | 7 | 210 | 630 |

## Per joint (keyframe inserts)

| joint | inserts |
|---|---|
| root | 104 |
| torso | 52 |
| head | 52 |
| arm_l | 52 |
| arm_r | 52 |
| fore_l | 52 |
| fore_r | 52 |
| hand_l | 52 |
| hand_r | 52 |
| leg_l | 52 |
| leg_r | 52 |
| shin_l | 52 |
| shin_r | 52 |
| finger_l0 | 52 |
| finger_l1 | 52 |
| finger_l2 | 52 |
| finger_l3 | 52 |
| finger_r0 | 52 |
| finger_r1 | 52 |
| finger_r2 | 52 |
| finger_r3 | 52 |
| hair_0 | 52 |
| hair_1 | 52 |
| hair_2 | 52 |
| hem | 52 |
| scarf | 52 |
| brow_l | 52 |
| brow_r | 52 |
| mouth | 52 |

## Per action

| action | steps | sampled | inserts |
|---|---|---|---|
| dance | 2 | 11 | 330 |
| drink | 1 | 4 | 120 |
| eat | 1 | 4 | 120 |
| hug | 1 | 4 | 120 |
| idle | 1 | 2 | 60 |
| pickup | 1 | 3 | 90 |
| point | 1 | 3 | 90 |
| sleep | 1 | 7 | 210 |
| surprised | 1 | 3 | 90 |
| talk | 1 | 4 | 120 |
| throw | 1 | 3 | 90 |
| wave | 1 | 4 | 120 |

## Verified in Blender (actual f-curve keys)

Objects with animation: 142 · f-curves: 858 · **actual keyframe points: 6201** (planned movement channel keys: 4680, plus camera/expression/prop/particle keys; actual >= planned means every movement landed)

| object | f-curves | key points |
|---|---|---|
| Camera | 6 | 6 |
| fx_dust_34_0 | 9 | 18 |
| fx_dust_34_1 | 9 | 18 |
| fx_dust_34_2 | 9 | 18 |
| fx_dust_34_3 | 9 | 18 |
| fx_dust_34_4 | 9 | 18 |
| fx_dust_34_5 | 9 | 18 |
| fx_dust_34_6 | 9 | 18 |
| fx_dust_34_7 | 9 | 18 |
| fx_dust_34_8 | 9 | 18 |
| fx_dust_34_9 | 9 | 18 |
| fx_hearts_20_0 | 9 | 18 |
| fx_hearts_20_1 | 9 | 18 |
| fx_hearts_20_2 | 9 | 18 |
| fx_hearts_20_3 | 9 | 18 |
| fx_hearts_20_4 | 9 | 18 |
| fx_hearts_20_5 | 9 | 18 |
| fx_hearts_20_6 | 9 | 18 |
| fx_hearts_20_7 | 9 | 18 |
| fx_hearts_20_8 | 9 | 18 |
| fx_hearts_20_9 | 9 | 18 |
| fx_hearts_43_0 | 9 | 18 |
| fx_hearts_43_1 | 9 | 18 |
| fx_hearts_43_2 | 9 | 18 |
| fx_hearts_43_3 | 9 | 18 |
| fx_hearts_43_4 | 9 | 18 |
| fx_hearts_43_5 | 9 | 18 |
| fx_hearts_43_6 | 9 | 18 |
| fx_hearts_43_7 | 9 | 18 |
| fx_hearts_43_8 | 9 | 18 |
| fx_hearts_43_9 | 9 | 18 |
| fx_sparkles_28_0 | 9 | 18 |
| fx_sparkles_28_1 | 9 | 18 |
| fx_sparkles_28_2 | 9 | 18 |
| fx_sparkles_28_3 | 9 | 18 |
| fx_sparkles_28_4 | 9 | 18 |
| fx_sparkles_28_5 | 9 | 18 |
| fx_sparkles_28_6 | 9 | 18 |
| fx_sparkles_28_7 | 9 | 18 |
| fx_sparkles_28_8 | 9 | 18 |
| fx_sparkles_28_9 | 9 | 18 |
| fx_sparkles_38_0 | 9 | 18 |
| fx_sparkles_38_1 | 9 | 18 |
| fx_sparkles_38_2 | 9 | 18 |
| fx_sparkles_38_3 | 9 | 18 |
| fx_sparkles_38_4 | 9 | 18 |
| fx_sparkles_38_5 | 9 | 18 |
| fx_sparkles_38_6 | 9 | 18 |
| fx_sparkles_38_7 | 9 | 18 |
| fx_sparkles_38_8 | 9 | 18 |
| fx_sparkles_38_9 | 9 | 18 |
| fx_sparkles_9_0 | 9 | 18 |
| fx_sparkles_9_1 | 9 | 18 |
| fx_sparkles_9_2 | 9 | 18 |
| fx_sparkles_9_3 | 9 | 18 |
| fx_sparkles_9_4 | 9 | 18 |
| fx_sparkles_9_5 | 9 | 18 |
| fx_sparkles_9_6 | 9 | 18 |
| fx_sparkles_9_7 | 9 | 18 |
| fx_sparkles_9_8 | 9 | 18 |
| fx_sparkles_9_9 | 9 | 18 |
| fx_zzz_38_0 | 9 | 18 |
| fx_zzz_38_1 | 9 | 18 |
| fx_zzz_38_2 | 9 | 18 |
| fx_zzz_38_3 | 9 | 18 |
| fx_zzz_38_4 | 9 | 18 |
| fx_zzz_38_5 | 9 | 18 |
| fx_zzz_38_6 | 9 | 18 |
| fx_zzz_38_7 | 9 | 18 |
| fx_zzz_38_8 | 9 | 18 |
| fx_zzz_38_9 | 9 | 18 |
| milo_arm_l | 3 | 78 |
| milo_arm_r | 3 | 78 |
| milo_brow_l | 3 | 78 |
| milo_brow_r | 3 | 78 |
| milo_face_happy | 3 | 21 |
| milo_face_sleep | 3 | 21 |
| milo_face_smile | 3 | 21 |
| milo_face_surprise | 3 | 21 |
| milo_finger_l0 | 3 | 78 |
| milo_finger_l1 | 3 | 78 |
| milo_finger_l2 | 3 | 78 |
| milo_finger_l3 | 3 | 78 |
| milo_finger_r0 | 3 | 78 |
| milo_finger_r1 | 3 | 78 |
| milo_finger_r2 | 3 | 78 |
| milo_finger_r3 | 3 | 78 |
| milo_fore_l | 3 | 78 |
| milo_fore_r | 3 | 78 |
| milo_hair_0 | 3 | 78 |
| milo_hair_1 | 3 | 78 |
| milo_hair_2 | 3 | 78 |
| milo_hand_l | 3 | 78 |
| milo_hand_r | 3 | 78 |
| milo_head | 3 | 78 |
| milo_hem | 3 | 78 |
| milo_leg_l | 3 | 78 |
| milo_leg_r | 3 | 78 |
| milo_mouth | 3 | 78 |
| milo_prop_apple | 3 | 21 |
| milo_prop_ball | 3 | 21 |
| milo_prop_cup | 3 | 21 |
| milo_root | 6 | 156 |
| milo_scarf | 3 | 78 |
| milo_shin_l | 3 | 78 |
| milo_shin_r | 3 | 78 |
| milo_throw_ball | 6 | 18 |
| milo_torso | 3 | 78 |
| shadow_arm_l | 3 | 78 |
| shadow_arm_r | 3 | 78 |
| shadow_brow_l | 3 | 78 |
| shadow_brow_r | 3 | 78 |
| shadow_eye | 3 | 18 |
| shadow_eye.001 | 3 | 18 |
| shadow_finger_l0 | 3 | 78 |
| shadow_finger_l1 | 3 | 78 |
| shadow_finger_l2 | 3 | 78 |
| shadow_finger_l3 | 3 | 78 |
| shadow_finger_r0 | 3 | 78 |
| shadow_finger_r1 | 3 | 78 |
| shadow_finger_r2 | 3 | 78 |
| shadow_finger_r3 | 3 | 78 |
| shadow_fore_l | 3 | 78 |
| shadow_fore_r | 3 | 78 |
| shadow_hair_0 | 3 | 78 |
| shadow_hair_1 | 3 | 78 |
| shadow_hair_2 | 3 | 78 |
| shadow_hand_l | 3 | 78 |
| shadow_hand_r | 3 | 78 |
| shadow_head | 3 | 78 |
| shadow_hem | 3 | 78 |
| shadow_leg_l | 3 | 78 |
| shadow_leg_r | 3 | 78 |
| shadow_mouth | 3 | 78 |
| shadow_prop_apple | 3 | 18 |
| shadow_prop_ball | 3 | 18 |
| shadow_prop_cup | 3 | 18 |
| shadow_root | 6 | 156 |
| shadow_scarf | 3 | 78 |
| shadow_shin_l | 3 | 78 |
| shadow_shin_r | 3 | 78 |
| shadow_torso | 3 | 78 |

No warnings: no overlaps, gaps, or unknown actions.
