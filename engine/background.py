"""v7 animated background: the set lives even when characters hold a pose.

Kitchen: window clouds drift + sun pulse, pendant sway, clock hands move,
plant sway, curtain breeze, kettle steam rising, dust motes floating.
Street: sky clouds, tree sway, falling leaves, passing car.
Timeline control: {"background":{"enabled":true,"speed":1.0}} (default on).
Keys every 2 frames at native fps; Blender bezier interpolation between keys
is real rendered motion (no frame invention / no tearing)."""
import math
from .movements import key

def animate(A, duration, fps, opts=None):
    opts = opts or {}
    if not A or opts.get('enabled', True) is False:
        return 0
    speed = float(opts.get('speed', 1.0))
    f1 = max(2, int(duration * fps))
    keys = 0
    cloud_span = 1.5 if A.get('preset') == 'kitchen' else 9.0
    for f in range(1, f1 + 1, 2):
        t = (f - 1) / fps * speed
        for i, cl in enumerate(A.get('clouds', [])):  # drift + wrap inside window/sky
            x0 = cl.location.x if f == 1 else cl.get('_x0', cl.location.x)
            if f == 1:
                cl['_x0'] = x0
            span = cloud_span
            x = x0 + ((t * (0.10 + i * 0.035)) % span) - span * 0.35
            key(cl, f, loc=(x, cl.location.y, cl.location.z + 0.03 * math.sin(t * 0.7 + i)))
            keys += 1
        sun = A.get('sun')
        if sun is not None:  # gentle pulse (base scale stored first frame)
            if f == 1:
                sun['_base'] = tuple(sun.scale)
            b = sun['_base']; s = 1 + 0.07 * math.sin(t * 1.6)
            key(sun, f, scale=(b[0] * s, b[1], b[2] * s)); keys += 1
        for i, pp in enumerate(A.get('pendants', [])):  # sway, out of phase
            key(pp, f, rot=(0.045 * math.sin(t * 1.25 + i * 1.7), 0,
                            0.06 * math.sin(t * 0.95 + i * 2.3))); keys += 1
        for i, cp in enumerate(A.get('curtains', [])):  # breeze
            key(cp, f, rot=(0.05 * math.sin(t * 1.5 + i * 2.0) + 0.02 * math.sin(t * 3.7 + i),
                            0, 0.025 * math.sin(t * 1.1 + i))); keys += 1
        plant = A.get('plant')
        if plant is not None:
            key(plant, f, rot=(0.035 * math.sin(t * 1.35), 0, 0.05 * math.sin(t * 1.05 + 0.8)))
            keys += 1
        for i, tp in enumerate(A.get('trees', [])):
            key(tp, f, rot=(0.02 * math.sin(t * 1.2 + i * 1.4), 0,
                            0.035 * math.sin(t * 0.9 + i * 2.1))); keys += 1
        # clock: minute hand = 1 rev / 12s (visible), hour hand 12x slower
        if A.get('clock_minute') is not None:
            key(A['clock_minute'], f, rot=(0, -2 * math.pi * t / 12.0, 0)); keys += 1
        if A.get('clock_hour') is not None:
            key(A['clock_hour'], f, rot=(0, -2 * math.pi * t / 144.0 - 2.1, 0)); keys += 1
        for i, st in enumerate(A.get('steam', [])):  # rise, grow, loop
            u = ((t * 0.42) + i / max(1, len(A['steam']))) % 1.0
            s = 0.55 + 1.15 * u
            key(st, f, loc=(-0.45 + 0.14 * math.sin(t * 2.2 + i * 1.8) * u,
                            2.35, 1.42 + 0.85 * u),
                scale=(0.10 * s, 0.10 * s, 0.13 * s)); keys += 1
        for i, d in enumerate(A.get('dust', [])):  # float in light shaft
            if f == 1:
                d['_base'] = tuple(d.location)
            bx, by, bz = d['_base']
            key(d, f, loc=(bx + 0.16 * math.sin(t * 0.45 + i * 1.9),
                           by + 0.10 * math.cos(t * 0.35 + i),
                           bz + 0.13 * math.sin(t * 0.55 + i * 2.4))); keys += 1
        for i, lf in enumerate(A.get('falling_leaves', [])):  # flutter down, loop
            u = ((t * 0.16) + i / max(1, len(A['falling_leaves']))) % 1.0
            key(lf, f, loc=(-4 + i * 0.85 + 0.45 * math.sin(t * 1.8 + i * 2.0),
                            1.6 - 0.4 * u, 2.7 - 2.55 * u),
                rot=(t * (1.5 + i * 0.2), t * 1.1, i)); keys += 1
        for i, bd in enumerate(A.get('birds', [])):  # v9 birds fly past window, wings flap
            u = ((t * (0.14 + i * 0.03)) + i * 0.45) % 1.0
            key(bd, f, loc=(0.55 + 2.3 * u, 2.93, 3.5 - i * 0.4 + 0.16 * math.sin(t * 3.1 + i * 2)),
                rot=(0, 0, 0.22 * math.sin(t * 11 + i * 2))); keys += 1
        if A.get('clock_second') is not None:  # v9 second hand sweeps
            key(A['clock_second'], f, rot=(0, -2 * math.pi * t / 6.0, 0)); keys += 1
        if A.get('toast') is not None:  # v9 toast pops up and settles, loop
            u = (t * 0.22) % 1.0
            pop = math.sin(math.pi * min(1, u * 2.2)) if u < 0.45 else 0
            key(A['toast'], f, loc=(0.55, 2.5, 1.42 + 0.16 * pop)); keys += 1
        for i, pp in enumerate(A.get('pans', [])):  # v9 hanging pans sway
            key(pp, f, rot=(0.05 * math.sin(t * 1.6 + i * 1.3), 0, 0.07 * math.sin(t * 1.25 + i * 2.1))); keys += 1
        car = A.get('car')
        if car is not None:  # drive across road, loop with pause off-screen
            u = (t * 0.11) % 1.0
            x = -7.5 + 15.0 * u
            key(car, f, loc=(x, 0, 0.02 * abs(math.sin(t * 9)))); keys += 1
    return keys
