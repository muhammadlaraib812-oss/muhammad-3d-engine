"""Collision avoidance: AABB colliders (walls/desk/table/counter), character radius,
automatic waypoint routing around objects - character never passes through."""
import math
COLLIDERS={
 'kitchen':[ # name, cx, cy, half_x, half_y
  ('table/desk',0.6,0.6,1.1,0.7),('counter',-1.8,2.4,1.6,0.6),
  ('backwall',0,3.0,5,0.1),('sidewall',-3.4,1.0,0.1,3.0),('chair',-0.85,-0.85,0.34,0.34)],
 'street':[('house',-1.5,4.5,1.3,1.0),('house2',2,4.5,1.3,1.0),('tree',0.5,2.6,0.25,0.25)]}
RADIUS=0.40
def _hit(p,q,c,r=RADIUS):
    # segment vs expanded AABB (slab test)
    lo=(c[1]-c[3]-r+0.02,c[2]-c[4]-r+0.02); hi=(c[1]+c[3]+r-0.02,c[2]+c[4]+r-0.02)
    t0,t1=0.0,1.0
    for i in (0,1):
        d=q[i]-p[i]
        if abs(d)<1e-9:
            if p[i]<lo[i] or p[i]>hi[i]: return False
        else:
            a,b=(lo[i]-p[i])/d,(hi[i]-p[i])/d
            if a>b:a,b=b,a
            t0,t1=max(t0,a),min(t1,b)
            if t0>t1:return False
    return True
def route(start,goal,scene='kitchen',ignore=()):
    """A* grid pathfinding around expanded colliders; returns smoothed waypoints."""
    import heapq
    cols=[c for c in COLLIDERS.get(scene,[]) if c[0] not in ignore]
    step=0.1; xs=[-3+step*i for i in range(61)]; ys=[-1.8+step*i for i in range(45)]
    def blocked(x,y):
        return any(abs(x-c[1])<c[3]+RADIUS and abs(y-c[2])<c[4]+RADIUS for c in cols)
    def nearest(pt):
        best=None
        for x in xs:
            for y in ys:
                if not blocked(x,y):
                    d=(x-pt[0])**2+(y-pt[1])**2
                    if best is None or d<best[0]:best=(d,(round(x,2),round(y,2)))
        return best[1]
    S,G=nearest(start),nearest(goal)
    openq=[(0,S)]; came={S:None}; cost={S:0}
    while openq:
        _,cur=heapq.heappop(openq)
        if cur==G:break
        for dx,dy in ((step,0),(-step,0),(0,step),(0,-step),(step,step),(step,-step),(-step,step),(-step,-step)):
            nb=(round(cur[0]+dx,2),round(cur[1]+dy,2))
            if nb[0]<-3 or nb[0]>3 or nb[1]<-1.8 or nb[1]>2.6 or blocked(*nb):continue
            nc=cost[cur]+math.hypot(dx,dy)
            if nb not in cost or nc<cost[nb]:
                cost[nb]=nc;came[nb]=cur
                heapq.heappush(openq,(nc+math.hypot(G[0]-nb[0],G[1]-nb[1]),nb))
    if G not in came:return [tuple(start[:2]),tuple(goal[:2])]
    pts=[];cur=G
    while cur:pts.append(cur);cur=came[cur]
    pts.reverse();pts=[tuple(start[:2])]+pts+[tuple(goal[:2])]
    # smooth: skip points with clear line of sight
    out=[pts[0]];i=0
    while i<len(pts)-1:
        j=len(pts)-1
        while j>i+1 and any(_hit(pts[i],pts[j],c) for c in cols):j-=1
        out.append(pts[j]);i=j
    return out
def path_length(pts): return sum(math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(pts,pts[1:]))
def point_at(pts,u):
    """Position + facing_deg at eased progress u along polyline."""
    total=path_length(pts)
    if total<1e-6:return pts[0],0.0
    d=u*total
    for a,b in zip(pts,pts[1:]):
        seg=math.hypot(b[0]-a[0],b[1]-a[1])
        if d<=seg or b is pts[-1]:
            t=0 if seg<1e-6 else min(1,d/seg)
            pos=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
            facing=math.degrees(math.atan2(b[0]-a[0],-(b[1]-a[1])))
            return pos,facing
        d-=seg
    return pts[-1],0.0
def check_path(pts,scene='kitchen',ignore=()):
    bad=[]
    for a,b in zip(pts,pts[1:]):
        for c in COLLIDERS.get(scene,[]):
            if c[0] not in ignore and _hit(a,b,c):bad.append(c[0])
    return bad
