"""Editable movements. Each action is parametric: change amplitude/speed/height in timeline JSON,
or edit the pose math here. Keyframes inserted every `step` frames; Blender interpolates between."""
import math
from .collision import route,path_length,point_at
def key(obj,frame,rot=None,loc=None):
    if rot is not None: obj.rotation_euler=rot; obj.keyframe_insert('rotation_euler',frame=frame)
    if loc is not None: obj.location=loc; obj.keyframe_insert('location',frame=frame)
def _reset(J,f):
    for n in ('arm_l','arm_r','fore_l','fore_r','leg_l','leg_r','shin_l','shin_r','head','torso'):
        key(J[n],f,rot=(0,0,0))
def apply(J,action,f0,f1,p,fps):
    """p=params dict from timeline. Supported: idle walk run wave point dodge hug jump."""
    amp=p.get('amplitude',1.0); speed=p.get('speed',1.0); step=max(1,int(p.get('keyframe_step',2)))
    start=J['root'].location.copy()
    move=p.get('move_to'); facing=p.get('facing_deg')
    dist=0.0; cycles=0.0; path=None
    if move:
        dx,dy=move[0]-start.x,move[1]-start.y
        path=route((start.x,start.y),move,p.get('scene','kitchen'),tuple(p.get('ignore_colliders',())))
        dist=path_length(path)
        if facing is None and dist>0.01:
            # character faces -Y at 0deg; rotate so face/toes point along travel
            facing=math.degrees(math.atan2(dx,-dy))
        stride=p.get('stride_length',0.85 if action=='walk' else 1.5)
        cycles=max(0.5,round(dist/stride*2)/2) if dist>0.01 else 0
    if facing is None: facing=0
    for f in range(f0,f1+1,step):
        t=(f-f0)/fps; u=(f-f0)/max(1,(f1-f0))  # seconds, 0..1 progress
        ph=2*math.pi*speed*t
        loc=list(start)
        ease=u*u*(3-2*u)  # smoothstep: gentle start/stop, no teleport/slide burst
        prog=ease if action in ('walk','run') else u
        if move and path:
            (px,py),pf=point_at(path,prog); loc=[px,py,start.z]
            if p.get('facing_deg') is None and action in ('walk','run'): facing=pf
        elif move: loc=[start[i]+(move[i]-start[i])*prog for i in range(3)]
        bob=0; lean=0
        arm_l=arm_r=fore_l=fore_r=leg_l=leg_r=shin_l=shin_r=head=0.0
        arm_lz=arm_rz=0.12; torso_z=0
        if action in ('walk','run'):
            # phase locked to eased distance: feet plant, no ice-skating.
            # integer/half cycles => both feet together, neutral at start AND end.
            ph=2*math.pi*(cycles if cycles else (1.6 if action=='walk' else 2.6)*speed*t/(max(1,(f1-f0))/fps))*prog if cycles else 2*math.pi*(1.6 if action=='walk' else 2.6)*speed*t
            env=min(1.0,min(u,1-u)*6+0.15)  # blend in/out amplitude
            stride_len=(dist/cycles) if cycles else (0.85 if action=='walk' else 1.5)
            a=min(0.95,math.asin(min(0.92,(stride_len/2)/1.0)))*amp*env
            leg_l=a*math.sin(ph); leg_r=a*math.sin(ph+math.pi)
            shin_l=-max(0,0.85*amp*env*math.sin(ph-0.9)); shin_r=-max(0,0.85*amp*env*math.sin(ph+math.pi-0.9))
            arm_l=-a*0.8*math.sin(ph); arm_r=-a*0.8*math.sin(ph+math.pi)
            fore_l=fore_r=-0.35*amp; bob=abs(math.sin(ph))*(0.035 if action=='walk' else 0.08)*amp*env
            lean=0.08 if action=='walk' else 0.22; torso_z=0.06*math.sin(ph)*amp
        elif action=='wave':
            arm_r=-2.7; arm_rz=0.3; fore_r=-0.4+0.55*amp*math.sin(ph*2.2); head=0.12*math.sin(ph*2.2)
            bob=0.02*abs(math.sin(ph*2.2))
        elif action=='point':
            arm_r=-1.5*amp; fore_r=0; head=-0.15; lean=0.12
        elif action=='dodge':
            s=math.sin(math.pi*u); loc[0]+=p.get('distance',1.2)*s; bob=-0.25*s*amp; lean=0.5*s
            arm_l=arm_r=-1.2*s; leg_l=0.6*s; leg_r=-0.4*s; torso_z=0.4*s
        elif action=='hug':
            s=math.sin(math.pi*min(1,u*1.4)); arm_l=arm_r=-1.15*s*amp; arm_lz=0.7*s; arm_rz=-0.7*s
            fore_l=fore_r=-0.5*s; lean=0.18*s; head=0.1*s; bob=0.03*s
        elif action=='jump':
            s=math.sin(math.pi*u); bob=p.get('height',0.7)*s; arm_l=arm_r=-2.6*s; leg_l=0.5*s; leg_r=-0.3*s
            shin_l=shin_r=-0.6*s
        elif action in ('sit','stand'):
            # clear sit down / stand up: anticipation lean, hips lower to seat, thighs
            # forward horizontal, shins vertical, arms press seat, then settle / rise
            e=u*u*(3-2*u); s_amt=e if action=='sit' else 1-e
            antic=math.sin(math.pi*min(1,u*2))*0.18*(1-s_amt if action=='sit' else s_amt)
            bob=-0.48*s_amt; lean=0.32*s_amt+antic
            leg_l=leg_r=-1.45*s_amt; shin_l=shin_r=1.45*s_amt
            arm_l=arm_r=0.55*s_amt-antic; fore_l=fore_r=-0.25*s_amt
            head=-0.12*s_amt
            # hips back onto seat; stand starts from seated root, return to standing spot
            loc[1]=start.y+(0.28*s_amt if action=='sit' else -0.28+0.28*s_amt)
            loc[2]=start.z if action=='sit' else start.z+0.48
        else: # idle breathing
            bob=0.015*math.sin(ph); arm_l=arm_r=0.05*math.sin(ph); head=0.05*math.sin(ph*0.7)
        loc[2]+=bob
        key(J['root'],f,rot=(0,0,math.radians(facing)),loc=tuple(loc))
        key(J['torso'],f,rot=(lean,0,torso_z)); key(J['head'],f,rot=(0,0,head))
        key(J['arm_l'],f,rot=(arm_l,0,arm_lz)); key(J['arm_r'],f,rot=(arm_r,0,-arm_rz))
        key(J['fore_l'],f,rot=(fore_l,0,0)); key(J['fore_r'],f,rot=(fore_r,0,0))
        key(J['leg_l'],f,rot=(leg_l,0,0)); key(J['leg_r'],f,rot=(leg_r,0,0))
        key(J['shin_l'],f,rot=(shin_l,0,0)); key(J['shin_r'],f,rot=(shin_r,0,0))
    if move: J['root'].location=tuple(move)
