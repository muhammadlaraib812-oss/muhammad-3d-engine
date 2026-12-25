"""Editable movements v4. Parametric actions; keyframes every `step` frames.
Actions: idle walk run wave point dodge hug jump sit stand (v1-v3) +
eat drink pickup throw dance sleep surprised talk (v4).
v4 extras per step params: expression (smile|happy|surprise|sleep),
talk/dialogue text (lip-sync mouth + brows), hand_pose (open|fist|point|grip|spread),
particles (hearts|sparkles|dust|zzz|none; auto for dance/hug/surprised/sleep),
prop (apple|cup|ball). Secondary motion: hair tufts, shirt hem, scarf lag."""
import math
from .collision import route,path_length,point_at
# v7 animation quality: smoother easing + anticipation + squash & stretch +
# follow-through overshoot (Disney principles, parametric).
def clamp01(x): return max(0.0,min(1.0,x))
def smoothstep(x):
    x=clamp01(x); return x*x*(3-2*x)
def smootherstep(x):  # quintic: zero velocity AND acceleration at both ends
    x=clamp01(x); return x*x*x*(x*(x*6-15)+10)
def ease_out_back(x,s=1.70158):  # overshoot then settle (follow-through)
    x=clamp01(x); return 1+(s+1)*(x-1)**3+s*(x-1)**2
def ease_in_out_cubic(x):
    x=clamp01(x); return 4*x**3 if x<0.5 else 1-((-2*x+2)**3)/2
def anticipation(u,frac=0.18):  # wind-up dip before main action, 0..1..0
    return math.sin(math.pi*clamp01(u/frac)) if u<frac else 0.0
def settle(u,frac=0.82):  # landing/settle squash pulse at the end
    return math.sin(math.pi*clamp01((u-frac)/(1-frac))) if u>frac else 0.0
def key(obj,frame,rot=None,loc=None,scale=None):
    if rot is not None: obj.rotation_euler=rot; obj.keyframe_insert('rotation_euler',frame=frame)
    if loc is not None: obj.location=loc; obj.keyframe_insert('location',frame=frame)
    if scale is not None: obj.scale=scale; obj.keyframe_insert('scale',frame=frame)
ACTION_EXPR={'dance':'happy','hug':'happy','surprised':'surprise','sleep':'sleep',
             'eat':'happy','wave':'happy','jump':'happy'}
ACTION_HAND={'eat':'grip','drink':'grip','pickup':'grip','throw':'grip','point':'point',
             'wave':'wave','dance':'spread','surprised':'spread','sleep':'open','hug':'open'}
ACTION_PARTICLES={'dance':'sparkles','hug':'hearts','surprised':'sparkles','sleep':'zzz'}
ACTION_PROP={'eat':'apple','drink':'cup','pickup':'ball','throw':'ball'}
HAND_POSES={  # v9 curl per finger (index,middle,ring,pinky,thumb)
 'open':(0.12,0.10,0.12,0.16,0.25),'fist':(1.85,1.95,2.0,2.05,1.25),
 'point':(0.0,1.9,2.0,2.05,1.45),'grip':(1.4,1.5,1.58,1.65,0.95),
 'spread':(-0.28,-0.32,-0.28,-0.22,0.0),'wave':(-0.15,-0.2,-0.15,-0.1,0.1)}
def _set_expression(J,expr,frame):
    faces=J.get('_faces',{})
    if J.get('_shadow'):
        s={'sleep':(.05,.02,.03),'surprise':(.085,.04,.13)}.get(expr,(.055,.03,.085))
        for e in faces.get('eyes',[]): key(e,frame,scale=s)
        return
    for store in (faces,J.get('_eyes',{})):  # v9 base + eyes layers
        for name,plane in store.items():
            s=0.34 if name==expr else 0.001
            key(plane,frame,scale=(s,s,1))
def _set_props(J,show,frame):
    for k,o in J.get('_props',{}).items():
        if k=='throw_ball': continue
        s=1.0 if k==show else 0.001
        # apple/ball were built at unit scale via sphere scale; restore via stored base
        base={'apple':(.11,.11,.11),'ball':(.14,.14,.14),'cup':(1,1,1)}[k]
        key(o,frame,scale=tuple(b*s/ (1 if k=='cup' else 1) if s==1 else 0.001 for b in base) if s==1 else (0.001,0.001,0.001))
VISEMES={'a':(0.85,1.0),'o':(0.45,0.9),'e':(1.15,0.45),'i':(1.25,0.3),
         'u':(0.4,0.65),'m':(0.9,0.05),'b':(0.9,0.05),'p':(0.9,0.05)}
def _mouth_open(text,u,t):
    return _viseme(text,u,t)[1]
def _viseme(text,u,t):  # v9 (width,height) per sound, smoothed by caller phase
    if text:
        i=min(len(text)-1,int(u*len(text))); ch=text[i].lower()
        return VISEMES.get(ch,(0.95,0.18 if ch.isalpha() else 0.03))
    return (0.95,0.55+0.45*math.sin(t*14))
def apply(J,action,f0,f1,p,fps,P=None):
    amp=p.get('amplitude',1.0); speed=p.get('speed',1.0); step=max(1,int(p.get('keyframe_step',1)))  # v8 fluid every frame
    start=J['root'].location.copy()
    move=p.get('move_to'); facing=p.get('facing_deg')
    dist=0.0; cycles=0.0; path=None
    if move:
        dx,dy=move[0]-start.x,move[1]-start.y
        path=route((start.x,start.y),move,p.get('scene','kitchen'),tuple(p.get('ignore_colliders',())))
        dist=path_length(path)
        if facing is None and dist>0.01:
            facing=math.degrees(math.atan2(dx,-dy))
        stride=p.get('stride_length',0.85 if action=='walk' else 1.5)
        cycles=max(0.5,round(dist/stride*2)/2) if dist>0.01 else 0
    if facing is None: facing=0
    expr=p.get('expression',ACTION_EXPR.get(action,'smile'))
    _set_expression(J,expr,f0)
    _set_props(J,p.get('prop',ACTION_PROP.get(action)),f0)
    talk=p.get('talk') or p.get('dialogue') or ('hello hello' if action=='talk' else None)
    hand_pose=p.get('hand_pose',ACTION_HAND.get(action,'open'))
    curls=HAND_POSES.get(hand_pose,HAND_POSES['open'])
    # particles (once per step, deterministic)
    pkind=p.get('particles',ACTION_PARTICLES.get(action))
    if pkind and pkind!='none' and P is not None:
        from .particles import spawn
        center=(start.x,start.y-0.3,start.z+1.9)
        spawn(pkind,center,f0,f1,P,count=int(p.get('particle_count',10)),
              seed=hash((J.get('_name'),action))%997)
    # throw ball arc keyframes
    if action=='throw':
        tb=J['_props']['throw_ball']; tgt=p.get('throw_to',[start.x+1.6,start.y-0.6,0.15])
        for f in range(f0,f1+1,step):
            u=(f-f0)/max(1,(f1-f0))
            if u<0.35:
                key(tb,f,loc=(start.x+0.45,start.y-0.35,start.z+1.55),scale=(0.001,0.001,0.001))
            else:
                v=(u-0.35)/0.65
                x=start.x+0.45+(tgt[0]-start.x-0.45)*v
                y=start.y-0.35+(tgt[1]-start.y+0.35)*v
                z=start.z+1.55+(tgt[2]-start.z-1.55)*v+1.15*4*v*(1-v)
                key(tb,f,loc=(x,y,z),scale=(.14,.14,.14))
    for f in range(f0,f1+1,step):
        t=(f-f0)/fps; u=(f-f0)/max(1,(f1-f0))
        ph=2*math.pi*speed*t
        loc=list(start)
        ease=smootherstep(u)  # v7 smoother than smoothstep
        prog=ease if action in ('walk','run') else u
        squash=0.0  # v7 squash & stretch amount (+stretch, -squash)
        if move and path:
            (px,py),pf=point_at(path,prog); loc=[px,py,start.z]
            if p.get('facing_deg') is None and action in ('walk','run'): facing=pf
        elif move: loc=[start[i]+(move[i]-start[i])*prog for i in range(3)]
        bob=0; lean=0; root_rx=0; spin=0
        arm_l=arm_r=fore_l=fore_r=leg_l=leg_r=shin_l=shin_r=head=0.0
        arm_lz=arm_rz=0.12; torso_z=0; torso_y=0; head_x=0
        hand_lx=hand_rx=0.0; foot_l=foot_r=0.0; hand_lz=hand_rz=0.0
        if action in ('walk','run'):
            ph=2*math.pi*cycles*prog if cycles else 2*math.pi*(1.6 if action=='walk' else 2.6)*speed*t
            env=min(1.0,min(u,1-u)*6+0.15)
            stride_len=(dist/cycles) if cycles else (0.85 if action=='walk' else 1.5)
            a=min(0.95,math.asin(min(0.92,(stride_len/2)/1.0)))*amp*env
            leg_l=a*math.sin(ph); leg_r=a*math.sin(ph+math.pi)
            shin_l=-max(0,0.85*amp*env*math.sin(ph-0.9)); shin_r=-max(0,0.85*amp*env*math.sin(ph+math.pi-0.9))
            arm_l=-a*0.8*math.sin(ph); arm_r=-a*0.8*math.sin(ph+math.pi)
            fore_l=-0.35*amp-0.18*math.sin(ph-0.7)*amp*env  # v7 forearm follow-through
            fore_r=-0.35*amp-0.18*math.sin(ph+math.pi-0.7)*amp*env
            bob=abs(math.sin(ph))*(0.035 if action=='walk' else 0.08)*amp*env
            squash=(0.05 if action=='walk' else 0.10)*math.sin(ph*2)*amp*env
            lean=0.08 if action=='walk' else 0.22
            torso_z=0.07*math.sin(ph)*amp; torso_y=-0.16*math.sin(ph)*amp  # v9 pelvis/shoulder counter-rotation
            head=0.10*math.sin(ph)*amp  # head stabilises against torso twist
            foot_l=0.55*math.sin(ph-1.15)*amp*env; foot_r=0.55*math.sin(ph+math.pi-1.15)*amp*env  # heel-toe roll
            hand_lx=0.35*math.sin(ph-1.0)*amp*env; hand_rx=0.35*math.sin(ph+math.pi-1.0)*amp*env  # wrist lag
        elif action=='wave':  # v7 arm raises with overshoot, settles into wave
            raise_e=ease_out_back(clamp01(u/0.28))
            arm_r=-2.7*raise_e; arm_rz=0.3*raise_e
            fore_r=(-0.4+0.55*amp*math.sin(ph*2.2))*raise_e; head=0.12*math.sin(ph*2.2)*raise_e
            hand_rx=0.45*math.sin(ph*2.2+0.6)*raise_e; hand_rz=0.55*math.sin(ph*2.2)*raise_e; bob=0.02*abs(math.sin(ph*2.2))
            squash=0.05*math.sin(ph*2.2)
        elif action=='point':
            arm_r=-1.5*amp; fore_r=0; head=-0.15; lean=0.12
        elif action=='dodge':
            s=math.sin(math.pi*u); loc[0]+=p.get('distance',1.2)*s; bob=-0.25*s*amp; lean=0.5*s
            arm_l=arm_r=-1.2*s; leg_l=0.6*s; leg_r=-0.4*s; torso_z=0.4*s
        elif action=='hug':
            s=math.sin(math.pi*min(1,u*1.4)); arm_l=arm_r=-1.15*s*amp; arm_lz=0.7*s; arm_rz=-0.7*s
            fore_l=fore_r=-0.5*s; lean=0.18*s; head=0.1*s; bob=0.03*s
        elif action=='jump':  # v7 anticipation crouch -> stretch airborne -> landing squash
            antic=anticipation(u,0.20); land=settle(u,0.80)
            air=math.sin(math.pi*clamp01((u-0.16)/0.68)) if 0.16<u<0.84 else 0.0
            bob=p.get('height',0.7)*air-0.20*antic-0.13*land
            squash=0.22*air-0.30*antic-0.34*land
            arm_l=arm_r=0.75*antic-2.6*air-0.5*land
            leg_l=-0.65*antic+0.5*air-0.55*land; leg_r=-0.65*antic-0.3*air-0.55*land
            shin_l=shin_r=0.85*antic-0.6*air+0.9*land; lean=0.30*antic-0.08*air+0.22*land
            foot_l=foot_r=-0.35*antic+0.85*air-0.45*land  # v9 pointed toes airborne
        elif action in ('sit','stand'):
            e=u*u*(3-2*u); s_amt=e if action=='sit' else 1-e
            antic=math.sin(math.pi*min(1,u*2))*0.18*(1-s_amt if action=='sit' else s_amt)
            bob=-0.48*s_amt; lean=0.32*s_amt+antic
            leg_l=leg_r=-1.45*s_amt; shin_l=shin_r=1.45*s_amt
            arm_l=arm_r=0.55*s_amt-antic; fore_l=fore_r=-0.25*s_amt
            head=-0.12*s_amt
            loc[1]=start.y+(0.28*s_amt if action=='sit' else -0.28+0.28*s_amt)
            loc[2]=start.z if action=='sit' else start.z+0.48
        elif action=='eat':  # apple to mouth, chew, happy nod
            bite=0.5+0.5*math.sin(ph*1.6)
            arm_r=-1.15-0.75*bite; fore_r=-0.5-1.15*bite; hand_rx=-0.4*bite
            head_x=0.16*bite; lean=0.10+0.06*bite; bob=0.015*math.sin(ph*3.2)
            arm_l=0.15*math.sin(ph*1.6)
        elif action=='drink':  # cup up, head back, sip tilt
            s=math.sin(math.pi*min(1,u*1.15))
            arm_r=-1.5*s; fore_r=-1.5*s; hand_rx=-0.9*s
            head_x=-0.34*s; lean=-0.08*s; bob=0.02*s
        elif action=='pickup':  # v7 anticipation, effort squash, overshoot lift
            e=math.sin(math.pi*smootherstep(u))
            over=ease_out_back(clamp01((u-0.55)/0.45))-clamp01((u-0.55)/0.45)
            lean=0.95*e-0.18*over; bob=-0.38*e+0.05*over; leg_l=leg_r=-0.55*e; shin_l=shin_r=0.75*e
            arm_r=-0.4-0.9*e; fore_r=-0.15-0.5*over; arm_l=0.5*e; head_x=0.35*e
            squash=-0.16*e+0.10*over
        elif action=='throw':  # wind-up, release, follow-through
            if u<0.35:
                w=u/0.35; arm_r=1.5*w; fore_r=-1.9*w; lean=-0.22*w; torso_y=-0.5*w; bob=-0.08*w
            else:
                v=(u-0.35)/0.65; s=math.sin(math.pi*min(1,v*1.3))
                arm_r=1.5-3.6*min(1,v*2.2); fore_r=-1.9+1.7*min(1,v*2.2)
                lean=0.34*s; torso_y=0.55*s; bob=0.10*s; leg_l=0.45*s; leg_r=-0.3*s
        elif action=='dance':  # bounce, alternate arms, twist, spin (v7 squash on beat)
            beat=ph*2.0
            bob=0.11*abs(math.sin(beat))*amp
            squash=(0.14*abs(math.sin(beat))-0.16*(1-abs(math.sin(beat))))*amp
            arm_l=-2.4*(0.5+0.5*math.sin(beat)); arm_r=-2.4*(0.5+0.5*math.sin(beat+math.pi))
            fore_l=-0.6+0.5*math.sin(beat*2); fore_r=-0.6+0.5*math.sin(beat*2+math.pi)
            leg_l=0.5*math.sin(beat); leg_r=0.5*math.sin(beat+math.pi)
            shin_l=shin_r=-0.35*abs(math.sin(beat))
            torso_z=0.22*math.sin(beat); torso_y=0.4*math.sin(beat*0.5)
            head=0.18*math.sin(beat-0.45)  # v7 head follow-through lag
            spin=p.get('spin_deg',180)*ease_in_out_cubic(u)
            hand_lx=0.6*math.sin(beat*2); hand_rx=0.6*math.sin(beat*2+0.7)
            hand_lz=0.4*math.sin(beat*2+0.4); hand_rz=0.4*math.sin(beat*2+1.1)
            foot_l=0.45*max(0,math.sin(beat)); foot_r=0.45*max(0,math.sin(beat+math.pi))  # toe taps
        elif action=='sleep':  # lie back, breathe slow, arms rest
            e=ease
            root_rx=-1.42*e; loc[2]=start.z-0.18*e; loc[1]=start.y+0.30*e
            bob=0.02*math.sin(ph*0.45)*e; lean=0.05*math.sin(ph*0.45)*e
            arm_l=arm_r=-0.25*e; fore_l=fore_r=-0.35*e; head=0.14*e
            leg_l=leg_r=0.06*e
        elif action=='surprised':  # v7 freeze anticipation, overshoot gasp, settle
            antic=anticipation(u,0.14)
            s=ease_out_back(clamp01((u-0.10)/0.55))*math.sin(math.pi*min(1,0.15+u*0.95))
            bob=0.34*s-0.10*antic; squash=0.24*s-0.18*antic
            arm_l=arm_r=-2.85*s; arm_lz=arm_rz=0.55*s
            fore_l=fore_r=-0.25*s; head_x=-0.30*s; lean=-0.16*s
            leg_l=0.4*s; leg_r=-0.35*s; shin_l=shin_r=-0.5*s
        elif action=='talk':  # gestures while lip-syncing
            arm_r=-0.85+0.4*math.sin(ph*1.8); fore_r=-0.85+0.35*math.sin(ph*2.6)
            arm_l=-0.5+0.3*math.sin(ph*1.8+math.pi); fore_l=-0.7
            head=0.09*math.sin(ph*1.8); head_x=0.07*math.sin(ph*2.6); bob=0.02*abs(math.sin(ph*1.8))
            lean=0.08
        else: # idle: breathing, weight shift, micro head/hand life (v9)
            bob=0.018*math.sin(ph); arm_l=0.06*math.sin(ph); arm_r=0.06*math.sin(ph+0.4)
            fore_l=fore_r=-0.12+0.04*math.sin(ph); head=0.06*math.sin(ph*0.7)
            torso_z=0.035*math.sin(ph*0.5); hand_lx=hand_rx=0.08*math.sin(ph-0.8)
        loc[2]+=bob
        # secondary motion: lagged sine (hair/hem/scarf follow body with delay)
        energy={'dance':1.0,'run':0.9,'jump':0.9,'surprised':0.9,'walk':0.55,
                'throw':0.8,'sleep':0.08}.get(action,0.3)*amp
        lag=ph*1.35-1.1
        # v7 squash & stretch on root (volume-preserving-ish, feet stay planted)
        amt=float(p.get('squash',1.0)); sq=max(-0.4,min(0.35,squash*amt))
        key(J['root'],f,rot=(root_rx,0,math.radians(facing+spin)),loc=tuple(loc),
            scale=(1-0.55*sq,1-0.55*sq,1+sq))
        key(J['torso'],f,rot=(lean,torso_y,torso_z)); key(J['head'],f,rot=(head_x,0,head))
        key(J['arm_l'],f,rot=(arm_l,0,arm_lz)); key(J['arm_r'],f,rot=(arm_r,0,-arm_rz))
        key(J['fore_l'],f,rot=(fore_l,0,0)); key(J['fore_r'],f,rot=(fore_r,0,0))
        key(J['hand_l'],f,rot=(hand_lx,0,hand_lz)); key(J['hand_r'],f,rot=(hand_rx,0,hand_rz))
        key(J['foot_l'],f,rot=(foot_l,0,0)); key(J['foot_r'],f,rot=(foot_r,0,0))
        for side in ('l','r'):  # v9 two-segment fingers, distal lags proximal
            for fi in range(5):
                live=0.10*math.sin(ph*2.2+fi*0.9) if hand_pose in ('spread','wave') else 0.035*math.sin(ph*1.4+fi)
                spread_z=(fi-1.5)*0.16 if hand_pose in ('spread','wave') and fi<4 else 0
                key(J[f'finger_{side}{fi}'],f,rot=(curls[fi]+live,0,spread_z))
                key(J[f'fingertip_{side}{fi}'],f,rot=(curls[fi]*0.78+0.08*math.sin(ph*2.2+fi*0.9-0.7),0,0))
        key(J['leg_l'],f,rot=(leg_l,0,0)); key(J['leg_r'],f,rot=(leg_r,0,0))
        key(J['shin_l'],f,rot=(shin_l,0,0)); key(J['shin_r'],f,rot=(shin_r,0,0))
        for i in range(3):
            key(J[f'hair_{i}'],f,rot=(0.28*energy*math.sin(lag+i*0.7),0,0.16*energy*math.sin(lag*0.8+i)))
        key(J['hem'],f,rot=(0.34*energy*math.sin(lag-0.5),0,0.10*energy*math.sin(lag)))
        key(J['scarf'],f,rot=(0.45*energy*math.sin(lag-0.9),0,0.22*energy*math.sin(lag*0.7)))
        # brows follow expression; mouth lip-sync / chew
        brow_raise={'surprise':-0.5,'happy':-0.25,'sleep':0.3}.get(expr,0.0)
        key(J['brow_l'],f,rot=(brow_raise,0,-brow_raise*0.4))
        key(J['brow_r'],f,rot=(brow_raise,0,brow_raise*0.4))
        if talk or action in ('eat','drink','surprised'):
            vw,vh=_viseme(talk,u,t) if talk else (0.6,0.8) if action=='surprised' else _viseme(None,u,t)
            key(J['mouth'],f,scale=(max(0.2,vw),1,max(0.05,vh*0.9)))  # v9 viseme shape
        else:
            key(J['mouth'],f,scale=(0.001,0.001,0.001))
        if J.get('_blob') is not None:  # v8 grounded contact shadow
            air=max(0.0,bob); bs=max(0.45,1.0-air*0.9)
            key(J['_blob'],f,loc=(0,0,0.02-bob),scale=(.52*bs,.40*bs,.02))
        if not J.get('_shadow'):  # v9 smooth blink + eye-look, EYES layer only
            bt=((f/fps)+ (0.7 if J.get('_name')=='shadow' else 0))%3.4
            blink=1.0-0.92*math.sin(math.pi*bt/0.22) if bt<0.22 and expr in ('smile','surprise') else 1.0
            look_x=0.018*math.sin(t*0.9)+ (0.03 if action=='point' else 0)
            look_z=0.012*math.sin(t*1.3+1.0)+ (0.02 if action=='surprised' else 0)
            for nm,pl in J.get('_eyes',{}).items():
                if nm==expr: key(pl,f,loc=(look_x,-0.376,0.32+look_z),scale=(0.34,0.34*max(0.08,blink),1))
    if move: J['root'].location=tuple(move)
