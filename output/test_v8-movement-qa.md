# Movement QA — v8 best in everything: face, environment, shadows, camera dolly/close-up, transitions, music

Scene `kitchen` · 6s @ 24fps = 144 frames · characters: milo, shadow

**Every movement counted: 8 steps · 146 sampled pose frames · 4526 keyframe inserts · 13578 channel keys**

| # | character | action | start | dur | frames | sampled | inserts | channel keys |
|---|---|---|---|---|---|---|---|---|
| 0 | milo | run | 0s | 1.2s | 1-28 | 14 | 434 | 1302 |
| 1 | milo | wave | 1.2s | 1.0s | 29-52 | 12 | 372 | 1116 |
| 2 | milo | talk | 2.2s | 1.6s | 53-91 | 20 | 620 | 1860 |
| 3 | milo | dance | 3.8s | 2.2s | 92-144 | 27 | 837 | 2511 |
| 4 | shadow | wave | 0s | 1.2s | 1-28 | 14 | 434 | 1302 |
| 5 | shadow | surprised | 1.2s | 1.0s | 29-52 | 12 | 372 | 1116 |
| 6 | shadow | point | 2.2s | 1.6s | 53-91 | 20 | 620 | 1860 |
| 7 | shadow | dance | 3.8s | 2.2s | 92-144 | 27 | 837 | 2511 |

## Per joint (keyframe inserts)

| joint | inserts |
|---|---|
| root | 438 |
| torso | 146 |
| head | 146 |
| arm_l | 146 |
| arm_r | 146 |
| fore_l | 146 |
| fore_r | 146 |
| hand_l | 146 |
| hand_r | 146 |
| leg_l | 146 |
| leg_r | 146 |
| shin_l | 146 |
| shin_r | 146 |
| finger_l0 | 146 |
| finger_l1 | 146 |
| finger_l2 | 146 |
| finger_l3 | 146 |
| finger_r0 | 146 |
| finger_r1 | 146 |
| finger_r2 | 146 |
| finger_r3 | 146 |
| hair_0 | 146 |
| hair_1 | 146 |
| hair_2 | 146 |
| hem | 146 |
| scarf | 146 |
| brow_l | 146 |
| brow_r | 146 |
| mouth | 146 |

## Per action

| action | steps | sampled | inserts |
|---|---|---|---|
| dance | 2 | 54 | 1674 |
| point | 1 | 20 | 620 |
| run | 1 | 14 | 434 |
| surprised | 1 | 12 | 372 |
| talk | 1 | 20 | 620 |
| wave | 2 | 26 | 806 |

## Verified in Blender (actual f-curve keys)

Objects with animation: 136 · f-curves: 681 · **actual keyframe points: 35664** (planned movement channel keys: 13578, plus camera/expression/prop/particle keys; actual >= planned means every movement landed)

| object | f-curves | key points |
|---|---|---|
| Camera | 6 | 36 |
| bg_clock_hour | 3 | 216 |
| bg_clock_minute | 3 | 216 |
| bg_cloud0 | 3 | 216 |
| bg_cloud1 | 3 | 216 |
| bg_cloud2 | 3 | 216 |
| bg_curtain | 3 | 216 |
| bg_curtain.001 | 3 | 216 |
| bg_dust0 | 3 | 216 |
| bg_dust1 | 3 | 216 |
| bg_dust2 | 3 | 216 |
| bg_dust3 | 3 | 216 |
| bg_dust4 | 3 | 216 |
| bg_dust5 | 3 | 216 |
| bg_dust6 | 3 | 216 |
| bg_dust7 | 3 | 216 |
| bg_pendant0 | 3 | 216 |
| bg_pendant1 | 3 | 216 |
| bg_plant | 3 | 216 |
| bg_steam0 | 6 | 432 |
| bg_steam1 | 6 | 432 |
| bg_steam2 | 6 | 432 |
| bg_steam3 | 6 | 432 |
| fx_hearts_53_0 | 9 | 18 |
| fx_hearts_53_1 | 9 | 18 |
| fx_hearts_53_2 | 9 | 18 |
| fx_hearts_53_3 | 9 | 18 |
| fx_hearts_53_4 | 9 | 18 |
| fx_hearts_53_5 | 9 | 18 |
| fx_hearts_53_6 | 9 | 18 |
| fx_hearts_53_7 | 9 | 18 |
| fx_hearts_53_8 | 9 | 18 |
| fx_hearts_53_9 | 9 | 18 |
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
| fx_sparkles_92_0 | 9 | 18 |
| fx_sparkles_92_0.001 | 9 | 18 |
| fx_sparkles_92_1 | 9 | 18 |
| fx_sparkles_92_1.001 | 9 | 18 |
| fx_sparkles_92_2 | 9 | 18 |
| fx_sparkles_92_2.001 | 9 | 18 |
| fx_sparkles_92_3 | 9 | 18 |
| fx_sparkles_92_3.001 | 9 | 18 |
| fx_sparkles_92_4 | 9 | 18 |
| fx_sparkles_92_4.001 | 9 | 18 |
| fx_sparkles_92_5 | 9 | 18 |
| fx_sparkles_92_5.001 | 9 | 18 |
| fx_sparkles_92_6 | 9 | 18 |
| fx_sparkles_92_6.001 | 9 | 18 |
| fx_sparkles_92_7 | 9 | 18 |
| fx_sparkles_92_7.001 | 9 | 18 |
| fx_sparkles_92_8 | 9 | 18 |
| fx_sparkles_92_8.001 | 9 | 18 |
| fx_sparkles_92_9 | 9 | 18 |
| fx_sparkles_92_9.001 | 9 | 18 |
| milo_arm_l | 3 | 432 |
| milo_arm_r | 3 | 432 |
| milo_blobshadow | 6 | 864 |
| milo_brow_l | 3 | 432 |
| milo_brow_r | 3 | 432 |
| milo_face_happy | 3 | 237 |
| milo_face_sleep | 3 | 12 |
| milo_face_smile | 3 | 207 |
| milo_face_surprise | 3 | 12 |
| milo_finger_l0 | 3 | 432 |
| milo_finger_l1 | 3 | 432 |
| milo_finger_l2 | 3 | 432 |
| milo_finger_l3 | 3 | 432 |
| milo_finger_r0 | 3 | 432 |
| milo_finger_r1 | 3 | 432 |
| milo_finger_r2 | 3 | 432 |
| milo_finger_r3 | 3 | 432 |
| milo_fore_l | 3 | 432 |
| milo_fore_r | 3 | 432 |
| milo_hair_0 | 3 | 432 |
| milo_hair_1 | 3 | 432 |
| milo_hair_2 | 3 | 432 |
| milo_hand_l | 3 | 432 |
| milo_hand_r | 3 | 432 |
| milo_head | 3 | 432 |
| milo_hem | 3 | 432 |
| milo_leg_l | 3 | 432 |
| milo_leg_r | 3 | 432 |
| milo_mouth | 3 | 432 |
| milo_prop_apple | 3 | 12 |
| milo_prop_ball | 3 | 12 |
| milo_prop_cup | 3 | 12 |
| milo_root | 9 | 1296 |
| milo_scarf | 3 | 432 |
| milo_shin_l | 3 | 432 |
| milo_shin_r | 3 | 432 |
| milo_torso | 3 | 432 |
| shadow_arm_l | 3 | 432 |
| shadow_arm_r | 3 | 432 |
| shadow_blobshadow | 6 | 864 |
| shadow_brow_l | 3 | 432 |
| shadow_brow_r | 3 | 432 |
| shadow_eye | 3 | 12 |
| shadow_eye.001 | 3 | 12 |
| shadow_finger_l0 | 3 | 432 |
| shadow_finger_l1 | 3 | 432 |
| shadow_finger_l2 | 3 | 432 |
| shadow_finger_l3 | 3 | 432 |
| shadow_finger_r0 | 3 | 432 |
| shadow_finger_r1 | 3 | 432 |
| shadow_finger_r2 | 3 | 432 |
| shadow_finger_r3 | 3 | 432 |
| shadow_fore_l | 3 | 432 |
| shadow_fore_r | 3 | 432 |
| shadow_hair_0 | 3 | 432 |
| shadow_hair_1 | 3 | 432 |
| shadow_hair_2 | 3 | 432 |
| shadow_hand_l | 3 | 432 |
| shadow_hand_r | 3 | 432 |
| shadow_head | 3 | 432 |
| shadow_hem | 3 | 432 |
| shadow_leg_l | 3 | 432 |
| shadow_leg_r | 3 | 432 |
| shadow_mouth | 3 | 432 |
| shadow_prop_apple | 3 | 12 |
| shadow_prop_ball | 3 | 12 |
| shadow_prop_cup | 3 | 12 |
| shadow_root | 9 | 1296 |
| shadow_scarf | 3 | 432 |
| shadow_shin_l | 3 | 432 |
| shadow_shin_r | 3 | 432 |
| shadow_torso | 3 | 432 |
| sun_disc | 3 | 216 |

No warnings: no overlaps, gaps, or unknown actions.
