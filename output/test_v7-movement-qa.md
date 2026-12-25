# Movement QA — v7 cinematic grade + anticipation/squash animation + animated background

Scene `kitchen` · 5s @ 24fps = 120 frames · characters: milo, shadow

**Every movement counted: 6 steps · 122 sampled pose frames · 3782 keyframe inserts · 11346 channel keys**

| # | character | action | start | dur | frames | sampled | inserts | channel keys |
|---|---|---|---|---|---|---|---|---|
| 0 | milo | run | 0s | 1.4s | 1-33 | 17 | 527 | 1581 |
| 1 | milo | jump | 1.4s | 1.3s | 34-64 | 16 | 496 | 1488 |
| 2 | milo | dance | 2.7s | 2.3s | 65-120 | 28 | 868 | 2604 |
| 3 | shadow | wave | 0s | 1.4s | 1-33 | 17 | 527 | 1581 |
| 4 | shadow | surprised | 1.4s | 1.3s | 34-64 | 16 | 496 | 1488 |
| 5 | shadow | dance | 2.7s | 2.3s | 65-120 | 28 | 868 | 2604 |

## Per joint (keyframe inserts)

| joint | inserts |
|---|---|
| root | 366 |
| torso | 122 |
| head | 122 |
| arm_l | 122 |
| arm_r | 122 |
| fore_l | 122 |
| fore_r | 122 |
| hand_l | 122 |
| hand_r | 122 |
| leg_l | 122 |
| leg_r | 122 |
| shin_l | 122 |
| shin_r | 122 |
| finger_l0 | 122 |
| finger_l1 | 122 |
| finger_l2 | 122 |
| finger_l3 | 122 |
| finger_r0 | 122 |
| finger_r1 | 122 |
| finger_r2 | 122 |
| finger_r3 | 122 |
| hair_0 | 122 |
| hair_1 | 122 |
| hair_2 | 122 |
| hem | 122 |
| scarf | 122 |
| brow_l | 122 |
| brow_r | 122 |
| mouth | 122 |

## Per action

| action | steps | sampled | inserts |
|---|---|---|---|
| dance | 2 | 56 | 1736 |
| jump | 1 | 16 | 496 |
| run | 1 | 17 | 527 |
| surprised | 1 | 16 | 496 |
| wave | 1 | 17 | 527 |

## Verified in Blender (actual f-curve keys)

Objects with animation: 134 · f-curves: 669 · **actual keyframe points: 17040** (planned movement channel keys: 11346, plus camera/expression/prop/particle keys; actual >= planned means every movement landed)

| object | f-curves | key points |
|---|---|---|
| Camera | 6 | 6 |
| bg_clock_hour | 3 | 180 |
| bg_clock_minute | 3 | 180 |
| bg_cloud0 | 3 | 180 |
| bg_cloud1 | 3 | 180 |
| bg_cloud2 | 3 | 180 |
| bg_curtain | 3 | 180 |
| bg_curtain.001 | 3 | 180 |
| bg_dust0 | 3 | 180 |
| bg_dust1 | 3 | 180 |
| bg_dust2 | 3 | 180 |
| bg_dust3 | 3 | 180 |
| bg_dust4 | 3 | 180 |
| bg_dust5 | 3 | 180 |
| bg_dust6 | 3 | 180 |
| bg_dust7 | 3 | 180 |
| bg_pendant0 | 3 | 180 |
| bg_pendant1 | 3 | 180 |
| bg_plant | 3 | 180 |
| bg_steam0 | 6 | 360 |
| bg_steam1 | 6 | 360 |
| bg_steam2 | 6 | 360 |
| bg_steam3 | 6 | 360 |
| fx_hearts_34_0 | 9 | 18 |
| fx_hearts_34_1 | 9 | 18 |
| fx_hearts_34_2 | 9 | 18 |
| fx_hearts_34_3 | 9 | 18 |
| fx_hearts_34_4 | 9 | 18 |
| fx_hearts_34_5 | 9 | 18 |
| fx_hearts_34_6 | 9 | 18 |
| fx_hearts_34_7 | 9 | 18 |
| fx_hearts_34_8 | 9 | 18 |
| fx_hearts_34_9 | 9 | 18 |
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
| fx_sparkles_65_0 | 9 | 18 |
| fx_sparkles_65_0.001 | 9 | 18 |
| fx_sparkles_65_1 | 9 | 18 |
| fx_sparkles_65_1.001 | 9 | 18 |
| fx_sparkles_65_2 | 9 | 18 |
| fx_sparkles_65_2.001 | 9 | 18 |
| fx_sparkles_65_3 | 9 | 18 |
| fx_sparkles_65_3.001 | 9 | 18 |
| fx_sparkles_65_4 | 9 | 18 |
| fx_sparkles_65_4.001 | 9 | 18 |
| fx_sparkles_65_5 | 9 | 18 |
| fx_sparkles_65_5.001 | 9 | 18 |
| fx_sparkles_65_6 | 9 | 18 |
| fx_sparkles_65_6.001 | 9 | 18 |
| fx_sparkles_65_7 | 9 | 18 |
| fx_sparkles_65_7.001 | 9 | 18 |
| fx_sparkles_65_8 | 9 | 18 |
| fx_sparkles_65_8.001 | 9 | 18 |
| fx_sparkles_65_9 | 9 | 18 |
| fx_sparkles_65_9.001 | 9 | 18 |
| milo_arm_l | 3 | 183 |
| milo_arm_r | 3 | 183 |
| milo_brow_l | 3 | 183 |
| milo_brow_r | 3 | 183 |
| milo_face_happy | 3 | 9 |
| milo_face_sleep | 3 | 9 |
| milo_face_smile | 3 | 9 |
| milo_face_surprise | 3 | 9 |
| milo_finger_l0 | 3 | 183 |
| milo_finger_l1 | 3 | 183 |
| milo_finger_l2 | 3 | 183 |
| milo_finger_l3 | 3 | 183 |
| milo_finger_r0 | 3 | 183 |
| milo_finger_r1 | 3 | 183 |
| milo_finger_r2 | 3 | 183 |
| milo_finger_r3 | 3 | 183 |
| milo_fore_l | 3 | 183 |
| milo_fore_r | 3 | 183 |
| milo_hair_0 | 3 | 183 |
| milo_hair_1 | 3 | 183 |
| milo_hair_2 | 3 | 183 |
| milo_hand_l | 3 | 183 |
| milo_hand_r | 3 | 183 |
| milo_head | 3 | 183 |
| milo_hem | 3 | 183 |
| milo_leg_l | 3 | 183 |
| milo_leg_r | 3 | 183 |
| milo_mouth | 3 | 183 |
| milo_prop_apple | 3 | 9 |
| milo_prop_ball | 3 | 9 |
| milo_prop_cup | 3 | 9 |
| milo_root | 9 | 549 |
| milo_scarf | 3 | 183 |
| milo_shin_l | 3 | 183 |
| milo_shin_r | 3 | 183 |
| milo_torso | 3 | 183 |
| shadow_arm_l | 3 | 183 |
| shadow_arm_r | 3 | 183 |
| shadow_brow_l | 3 | 183 |
| shadow_brow_r | 3 | 183 |
| shadow_eye | 3 | 9 |
| shadow_eye.001 | 3 | 9 |
| shadow_finger_l0 | 3 | 183 |
| shadow_finger_l1 | 3 | 183 |
| shadow_finger_l2 | 3 | 183 |
| shadow_finger_l3 | 3 | 183 |
| shadow_finger_r0 | 3 | 183 |
| shadow_finger_r1 | 3 | 183 |
| shadow_finger_r2 | 3 | 183 |
| shadow_finger_r3 | 3 | 183 |
| shadow_fore_l | 3 | 183 |
| shadow_fore_r | 3 | 183 |
| shadow_hair_0 | 3 | 183 |
| shadow_hair_1 | 3 | 183 |
| shadow_hair_2 | 3 | 183 |
| shadow_hand_l | 3 | 183 |
| shadow_hand_r | 3 | 183 |
| shadow_head | 3 | 183 |
| shadow_hem | 3 | 183 |
| shadow_leg_l | 3 | 183 |
| shadow_leg_r | 3 | 183 |
| shadow_mouth | 3 | 183 |
| shadow_prop_apple | 3 | 9 |
| shadow_prop_ball | 3 | 9 |
| shadow_prop_cup | 3 | 9 |
| shadow_root | 9 | 549 |
| shadow_scarf | 3 | 183 |
| shadow_shin_l | 3 | 183 |
| shadow_shin_r | 3 | 183 |
| shadow_torso | 3 | 183 |
| sun_disc | 3 | 180 |

No warnings: no overlaps, gaps, or unknown actions.
