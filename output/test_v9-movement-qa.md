# Movement QA — v9 face/hands/body/background pixels+animation, bright, native 24fps

Scene `kitchen` · 7s @ 24fps = 168 frames · characters: milo, shadow

**Every movement counted: 10 steps · 336 sampled pose frames · 15120 keyframe inserts · 45360 channel keys**

| # | character | action | start | dur | frames | sampled | inserts | channel keys |
|---|---|---|---|---|---|---|---|---|
| 0 | milo | run | 0s | 1.4s | 1-33 | 33 | 1485 | 4455 |
| 1 | milo | wave | 1.4s | 1.2s | 34-62 | 29 | 1305 | 3915 |
| 2 | milo | talk | 2.6s | 1.6s | 63-100 | 38 | 1710 | 5130 |
| 3 | milo | jump | 4.2s | 1.0s | 101-124 | 24 | 1080 | 3240 |
| 4 | milo | dance | 5.2s | 1.8s | 125-168 | 44 | 1980 | 5940 |
| 5 | shadow | point | 0s | 1.4s | 1-33 | 33 | 1485 | 4455 |
| 6 | shadow | surprised | 1.4s | 1.2s | 34-62 | 29 | 1305 | 3915 |
| 7 | shadow | wave | 2.6s | 1.6s | 63-100 | 38 | 1710 | 5130 |
| 8 | shadow | jump | 4.2s | 1.0s | 101-124 | 24 | 1080 | 3240 |
| 9 | shadow | dance | 5.2s | 1.8s | 125-168 | 44 | 1980 | 5940 |

## Per joint (keyframe inserts)

| joint | inserts |
|---|---|
| root | 1008 |
| torso | 336 |
| head | 336 |
| arm_l | 336 |
| arm_r | 336 |
| fore_l | 336 |
| fore_r | 336 |
| hand_l | 336 |
| hand_r | 336 |
| leg_l | 336 |
| leg_r | 336 |
| shin_l | 336 |
| shin_r | 336 |
| finger_l0 | 336 |
| finger_l1 | 336 |
| finger_l2 | 336 |
| finger_l3 | 336 |
| finger_l4 | 336 |
| finger_r0 | 336 |
| finger_r1 | 336 |
| finger_r2 | 336 |
| finger_r3 | 336 |
| finger_r4 | 336 |
| fingertip_l0 | 336 |
| fingertip_l1 | 336 |
| fingertip_l2 | 336 |
| fingertip_l3 | 336 |
| fingertip_l4 | 336 |
| fingertip_r0 | 336 |
| fingertip_r1 | 336 |
| fingertip_r2 | 336 |
| fingertip_r3 | 336 |
| fingertip_r4 | 336 |
| foot_l | 336 |
| foot_r | 336 |
| hair_0 | 336 |
| hair_1 | 336 |
| hair_2 | 336 |
| hem | 336 |
| scarf | 336 |
| brow_l | 336 |
| brow_r | 336 |
| mouth | 336 |

## Per action

| action | steps | sampled | inserts |
|---|---|---|---|
| dance | 2 | 88 | 3960 |
| jump | 2 | 48 | 2160 |
| point | 1 | 33 | 1485 |
| run | 1 | 33 | 1485 |
| surprised | 1 | 29 | 1305 |
| talk | 1 | 38 | 1710 |
| wave | 2 | 67 | 3015 |

## Verified in Blender (actual f-curve keys)

Objects with animation: 171 · f-curves: 738 · **actual keyframe points: 59769** (planned movement channel keys: 45360, plus camera/expression/prop/particle keys; actual >= planned means every movement landed)

| object | f-curves | key points |
|---|---|---|
| Camera | 6 | 36 |
| bg_bird0 | 6 | 504 |
| bg_bird1 | 6 | 504 |
| bg_clock_hour | 3 | 252 |
| bg_clock_minute | 3 | 252 |
| bg_clock_second | 3 | 252 |
| bg_cloud0 | 3 | 252 |
| bg_cloud1 | 3 | 252 |
| bg_cloud2 | 3 | 252 |
| bg_curtain | 3 | 252 |
| bg_curtain.001 | 3 | 252 |
| bg_dust0 | 3 | 252 |
| bg_dust1 | 3 | 252 |
| bg_dust10 | 3 | 252 |
| bg_dust11 | 3 | 252 |
| bg_dust12 | 3 | 252 |
| bg_dust13 | 3 | 252 |
| bg_dust2 | 3 | 252 |
| bg_dust3 | 3 | 252 |
| bg_dust4 | 3 | 252 |
| bg_dust5 | 3 | 252 |
| bg_dust6 | 3 | 252 |
| bg_dust7 | 3 | 252 |
| bg_dust8 | 3 | 252 |
| bg_dust9 | 3 | 252 |
| bg_pan0 | 3 | 252 |
| bg_pan1 | 3 | 252 |
| bg_pan2 | 3 | 252 |
| bg_pendant0 | 3 | 252 |
| bg_pendant1 | 3 | 252 |
| bg_plant | 3 | 252 |
| bg_steam0 | 6 | 504 |
| bg_steam1 | 6 | 504 |
| bg_steam2 | 6 | 504 |
| bg_steam3 | 6 | 504 |
| fx_sparkles_125_0 | 9 | 18 |
| fx_sparkles_125_0.001 | 9 | 18 |
| fx_sparkles_125_1 | 9 | 18 |
| fx_sparkles_125_1.001 | 9 | 18 |
| fx_sparkles_125_2 | 9 | 18 |
| fx_sparkles_125_2.001 | 9 | 18 |
| fx_sparkles_125_3 | 9 | 18 |
| fx_sparkles_125_3.001 | 9 | 18 |
| fx_sparkles_125_4 | 9 | 18 |
| fx_sparkles_125_4.001 | 9 | 18 |
| fx_sparkles_125_5 | 9 | 18 |
| fx_sparkles_125_5.001 | 9 | 18 |
| fx_sparkles_125_6 | 9 | 18 |
| fx_sparkles_125_6.001 | 9 | 18 |
| fx_sparkles_125_7 | 9 | 18 |
| fx_sparkles_125_7.001 | 9 | 18 |
| fx_sparkles_125_8 | 9 | 18 |
| fx_sparkles_125_8.001 | 9 | 18 |
| fx_sparkles_125_9 | 9 | 18 |
| fx_sparkles_125_9.001 | 9 | 18 |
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
| milo_arm_l | 3 | 504 |
| milo_arm_r | 3 | 504 |
| milo_blobshadow | 6 | 1008 |
| milo_brow_l | 3 | 504 |
| milo_brow_r | 3 | 504 |
| milo_eyes_happy | 6 | 588 |
| milo_eyes_sleep | 3 | 15 |
| milo_eyes_smile | 6 | 435 |
| milo_eyes_surprise | 3 | 15 |
| milo_face_happy | 3 | 15 |
| milo_face_sleep | 3 | 15 |
| milo_face_smile | 3 | 15 |
| milo_face_surprise | 3 | 15 |
| milo_finger_l0 | 3 | 504 |
| milo_finger_l1 | 3 | 504 |
| milo_finger_l2 | 3 | 504 |
| milo_finger_l3 | 3 | 504 |
| milo_finger_l4 | 3 | 504 |
| milo_finger_r0 | 3 | 504 |
| milo_finger_r1 | 3 | 504 |
| milo_finger_r2 | 3 | 504 |
| milo_finger_r3 | 3 | 504 |
| milo_finger_r4 | 3 | 504 |
| milo_fingertip_l0 | 3 | 504 |
| milo_fingertip_l1 | 3 | 504 |
| milo_fingertip_l2 | 3 | 504 |
| milo_fingertip_l3 | 3 | 504 |
| milo_fingertip_l4 | 3 | 504 |
| milo_fingertip_r0 | 3 | 504 |
| milo_fingertip_r1 | 3 | 504 |
| milo_fingertip_r2 | 3 | 504 |
| milo_fingertip_r3 | 3 | 504 |
| milo_fingertip_r4 | 3 | 504 |
| milo_foot_l | 3 | 504 |
| milo_foot_r | 3 | 504 |
| milo_fore_l | 3 | 504 |
| milo_fore_r | 3 | 504 |
| milo_hair_0 | 3 | 504 |
| milo_hair_1 | 3 | 504 |
| milo_hair_2 | 3 | 504 |
| milo_hand_l | 3 | 504 |
| milo_hand_r | 3 | 504 |
| milo_head | 3 | 504 |
| milo_hem | 3 | 504 |
| milo_leg_l | 3 | 504 |
| milo_leg_r | 3 | 504 |
| milo_mouth | 3 | 504 |
| milo_prop_apple | 3 | 15 |
| milo_prop_ball | 3 | 15 |
| milo_prop_cup | 3 | 15 |
| milo_root | 9 | 1512 |
| milo_scarf | 3 | 504 |
| milo_shin_l | 3 | 504 |
| milo_shin_r | 3 | 504 |
| milo_torso | 3 | 504 |
| shadow_arm_l | 3 | 504 |
| shadow_arm_r | 3 | 504 |
| shadow_blobshadow | 6 | 1008 |
| shadow_brow_l | 3 | 504 |
| shadow_brow_r | 3 | 504 |
| shadow_eye | 3 | 15 |
| shadow_eye.001 | 3 | 15 |
| shadow_finger_l0 | 3 | 504 |
| shadow_finger_l1 | 3 | 504 |
| shadow_finger_l2 | 3 | 504 |
| shadow_finger_l3 | 3 | 504 |
| shadow_finger_l4 | 3 | 504 |
| shadow_finger_r0 | 3 | 504 |
| shadow_finger_r1 | 3 | 504 |
| shadow_finger_r2 | 3 | 504 |
| shadow_finger_r3 | 3 | 504 |
| shadow_finger_r4 | 3 | 504 |
| shadow_fingertip_l0 | 3 | 504 |
| shadow_fingertip_l1 | 3 | 504 |
| shadow_fingertip_l2 | 3 | 504 |
| shadow_fingertip_l3 | 3 | 504 |
| shadow_fingertip_l4 | 3 | 504 |
| shadow_fingertip_r0 | 3 | 504 |
| shadow_fingertip_r1 | 3 | 504 |
| shadow_fingertip_r2 | 3 | 504 |
| shadow_fingertip_r3 | 3 | 504 |
| shadow_fingertip_r4 | 3 | 504 |
| shadow_foot_l | 3 | 504 |
| shadow_foot_r | 3 | 504 |
| shadow_fore_l | 3 | 504 |
| shadow_fore_r | 3 | 504 |
| shadow_hair_0 | 3 | 504 |
| shadow_hair_1 | 3 | 504 |
| shadow_hair_2 | 3 | 504 |
| shadow_hand_l | 3 | 504 |
| shadow_hand_r | 3 | 504 |
| shadow_head | 3 | 504 |
| shadow_hem | 3 | 504 |
| shadow_leg_l | 3 | 504 |
| shadow_leg_r | 3 | 504 |
| shadow_mouth | 3 | 504 |
| shadow_prop_apple | 3 | 15 |
| shadow_prop_ball | 3 | 15 |
| shadow_prop_cup | 3 | 15 |
| shadow_root | 9 | 1512 |
| shadow_scarf | 3 | 504 |
| shadow_shin_l | 3 | 504 |
| shadow_shin_r | 3 | 504 |
| shadow_torso | 3 | 504 |
| sun_disc | 3 | 252 |
| toast | 3 | 252 |

No warnings: no overlaps, gaps, or unknown actions.
