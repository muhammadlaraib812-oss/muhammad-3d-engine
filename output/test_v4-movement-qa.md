# Movement QA — v4 expressions lip-sync fingers particles dance sleep

Scene `kitchen` · 10s @ 6fps = 60 frames · characters: milo, shadow

**Every movement counted: 13 steps · 65 sampled pose frames · 1950 keyframe inserts · 5850 channel keys**

| # | character | action | start | dur | frames | sampled | inserts | channel keys |
|---|---|---|---|---|---|---|---|---|
| 0 | milo | eat | 0s | 1.6s | 1-9 | 5 | 150 | 450 |
| 1 | milo | drink | 1.6s | 1.4s | 10-18 | 5 | 150 | 450 |
| 2 | milo | pickup | 3.0s | 1.2s | 19-25 | 4 | 120 | 360 |
| 3 | milo | throw | 4.2s | 1.3s | 26-33 | 4 | 120 | 360 |
| 4 | milo | dance | 5.5s | 2.0s | 34-45 | 6 | 180 | 540 |
| 5 | milo | surprised | 7.5s | 1.0s | 46-51 | 3 | 90 | 270 |
| 6 | milo | talk | 8.5s | 1.5s | 52-60 | 5 | 150 | 450 |
| 7 | shadow | wave | 0s | 1.6s | 1-9 | 5 | 150 | 450 |
| 8 | shadow | dance | 1.6s | 2.2s | 10-22 | 7 | 210 | 630 |
| 9 | shadow | hug | 3.8s | 1.7s | 23-33 | 6 | 180 | 540 |
| 10 | shadow | point | 5.5s | 1.2s | 34-40 | 4 | 120 | 360 |
| 11 | shadow | idle | 6.7s | 0.8s | 41-45 | 3 | 90 | 270 |
| 12 | shadow | sleep | 7.5s | 2.5s | 46-60 | 8 | 240 | 720 |

## Per joint (keyframe inserts)

| joint | inserts |
|---|---|
| root | 130 |
| torso | 65 |
| head | 65 |
| arm_l | 65 |
| arm_r | 65 |
| fore_l | 65 |
| fore_r | 65 |
| hand_l | 65 |
| hand_r | 65 |
| leg_l | 65 |
| leg_r | 65 |
| shin_l | 65 |
| shin_r | 65 |
| finger_l0 | 65 |
| finger_l1 | 65 |
| finger_l2 | 65 |
| finger_l3 | 65 |
| finger_r0 | 65 |
| finger_r1 | 65 |
| finger_r2 | 65 |
| finger_r3 | 65 |
| hair_0 | 65 |
| hair_1 | 65 |
| hair_2 | 65 |
| hem | 65 |
| scarf | 65 |
| brow_l | 65 |
| brow_r | 65 |
| mouth | 65 |

## Per action

| action | steps | sampled | inserts |
|---|---|---|---|
| dance | 2 | 13 | 390 |
| drink | 1 | 5 | 150 |
| eat | 1 | 5 | 150 |
| hug | 1 | 6 | 180 |
| idle | 1 | 3 | 90 |
| pickup | 1 | 4 | 120 |
| point | 1 | 4 | 120 |
| sleep | 1 | 8 | 240 |
| surprised | 1 | 3 | 90 |
| talk | 1 | 5 | 150 |
| throw | 1 | 4 | 120 |
| wave | 1 | 5 | 150 |

## Verified in Blender (actual f-curve keys)

Objects with animation: 142 · f-curves: 858 · **actual keyframe points: 7377** (planned movement channel keys: 5850, plus camera/expression/prop/particle keys; actual >= planned means every movement landed)

| object | f-curves | key points |
|---|---|---|
| Camera | 6 | 6 |
| fx_dust_41_0 | 9 | 18 |
| fx_dust_41_1 | 9 | 18 |
| fx_dust_41_2 | 9 | 18 |
| fx_dust_41_3 | 9 | 18 |
| fx_dust_41_4 | 9 | 18 |
| fx_dust_41_5 | 9 | 18 |
| fx_dust_41_6 | 9 | 18 |
| fx_dust_41_7 | 9 | 18 |
| fx_dust_41_8 | 9 | 18 |
| fx_dust_41_9 | 9 | 18 |
| fx_hearts_23_0 | 9 | 18 |
| fx_hearts_23_1 | 9 | 18 |
| fx_hearts_23_2 | 9 | 18 |
| fx_hearts_23_3 | 9 | 18 |
| fx_hearts_23_4 | 9 | 18 |
| fx_hearts_23_5 | 9 | 18 |
| fx_hearts_23_6 | 9 | 18 |
| fx_hearts_23_7 | 9 | 18 |
| fx_hearts_23_8 | 9 | 18 |
| fx_hearts_23_9 | 9 | 18 |
| fx_hearts_52_0 | 9 | 18 |
| fx_hearts_52_1 | 9 | 18 |
| fx_hearts_52_2 | 9 | 18 |
| fx_hearts_52_3 | 9 | 18 |
| fx_hearts_52_4 | 9 | 18 |
| fx_hearts_52_5 | 9 | 18 |
| fx_hearts_52_6 | 9 | 18 |
| fx_hearts_52_7 | 9 | 18 |
| fx_hearts_52_8 | 9 | 18 |
| fx_hearts_52_9 | 9 | 18 |
| fx_sparkles_10_0 | 9 | 18 |
| fx_sparkles_10_1 | 9 | 18 |
| fx_sparkles_10_2 | 9 | 18 |
| fx_sparkles_10_3 | 9 | 18 |
| fx_sparkles_10_4 | 9 | 18 |
| fx_sparkles_10_5 | 9 | 18 |
| fx_sparkles_10_6 | 9 | 18 |
| fx_sparkles_10_7 | 9 | 18 |
| fx_sparkles_10_8 | 9 | 18 |
| fx_sparkles_10_9 | 9 | 18 |
| fx_sparkles_34_0 | 9 | 18 |
| fx_sparkles_34_1 | 9 | 18 |
| fx_sparkles_34_2 | 9 | 18 |
| fx_sparkles_34_3 | 9 | 18 |
| fx_sparkles_34_4 | 9 | 18 |
| fx_sparkles_34_5 | 9 | 18 |
| fx_sparkles_34_6 | 9 | 18 |
| fx_sparkles_34_7 | 9 | 18 |
| fx_sparkles_34_8 | 9 | 18 |
| fx_sparkles_34_9 | 9 | 18 |
| fx_sparkles_46_0 | 9 | 18 |
| fx_sparkles_46_1 | 9 | 18 |
| fx_sparkles_46_2 | 9 | 18 |
| fx_sparkles_46_3 | 9 | 18 |
| fx_sparkles_46_4 | 9 | 18 |
| fx_sparkles_46_5 | 9 | 18 |
| fx_sparkles_46_6 | 9 | 18 |
| fx_sparkles_46_7 | 9 | 18 |
| fx_sparkles_46_8 | 9 | 18 |
| fx_sparkles_46_9 | 9 | 18 |
| fx_zzz_46_0 | 9 | 18 |
| fx_zzz_46_1 | 9 | 18 |
| fx_zzz_46_2 | 9 | 18 |
| fx_zzz_46_3 | 9 | 18 |
| fx_zzz_46_4 | 9 | 18 |
| fx_zzz_46_5 | 9 | 18 |
| fx_zzz_46_6 | 9 | 18 |
| fx_zzz_46_7 | 9 | 18 |
| fx_zzz_46_8 | 9 | 18 |
| fx_zzz_46_9 | 9 | 18 |
| milo_arm_l | 3 | 96 |
| milo_arm_r | 3 | 96 |
| milo_brow_l | 3 | 96 |
| milo_brow_r | 3 | 96 |
| milo_face_happy | 3 | 21 |
| milo_face_sleep | 3 | 21 |
| milo_face_smile | 3 | 21 |
| milo_face_surprise | 3 | 21 |
| milo_finger_l0 | 3 | 96 |
| milo_finger_l1 | 3 | 96 |
| milo_finger_l2 | 3 | 96 |
| milo_finger_l3 | 3 | 96 |
| milo_finger_r0 | 3 | 96 |
| milo_finger_r1 | 3 | 96 |
| milo_finger_r2 | 3 | 96 |
| milo_finger_r3 | 3 | 96 |
| milo_fore_l | 3 | 96 |
| milo_fore_r | 3 | 96 |
| milo_hair_0 | 3 | 96 |
| milo_hair_1 | 3 | 96 |
| milo_hair_2 | 3 | 96 |
| milo_hand_l | 3 | 96 |
| milo_hand_r | 3 | 96 |
| milo_head | 3 | 96 |
| milo_hem | 3 | 96 |
| milo_leg_l | 3 | 96 |
| milo_leg_r | 3 | 96 |
| milo_mouth | 3 | 96 |
| milo_prop_apple | 3 | 21 |
| milo_prop_ball | 3 | 21 |
| milo_prop_cup | 3 | 21 |
| milo_root | 6 | 192 |
| milo_scarf | 3 | 96 |
| milo_shin_l | 3 | 96 |
| milo_shin_r | 3 | 96 |
| milo_throw_ball | 6 | 24 |
| milo_torso | 3 | 96 |
| shadow_arm_l | 3 | 99 |
| shadow_arm_r | 3 | 99 |
| shadow_brow_l | 3 | 99 |
| shadow_brow_r | 3 | 99 |
| shadow_eye | 3 | 18 |
| shadow_eye.001 | 3 | 18 |
| shadow_finger_l0 | 3 | 99 |
| shadow_finger_l1 | 3 | 99 |
| shadow_finger_l2 | 3 | 99 |
| shadow_finger_l3 | 3 | 99 |
| shadow_finger_r0 | 3 | 99 |
| shadow_finger_r1 | 3 | 99 |
| shadow_finger_r2 | 3 | 99 |
| shadow_finger_r3 | 3 | 99 |
| shadow_fore_l | 3 | 99 |
| shadow_fore_r | 3 | 99 |
| shadow_hair_0 | 3 | 99 |
| shadow_hair_1 | 3 | 99 |
| shadow_hair_2 | 3 | 99 |
| shadow_hand_l | 3 | 99 |
| shadow_hand_r | 3 | 99 |
| shadow_head | 3 | 99 |
| shadow_hem | 3 | 99 |
| shadow_leg_l | 3 | 99 |
| shadow_leg_r | 3 | 99 |
| shadow_mouth | 3 | 99 |
| shadow_prop_apple | 3 | 18 |
| shadow_prop_ball | 3 | 18 |
| shadow_prop_cup | 3 | 18 |
| shadow_root | 6 | 198 |
| shadow_scarf | 3 | 99 |
| shadow_shin_l | 3 | 99 |
| shadow_shin_r | 3 | 99 |
| shadow_torso | 3 | 99 |

No warnings: no overlaps, gaps, or unknown actions.
