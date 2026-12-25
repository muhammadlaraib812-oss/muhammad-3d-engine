"""v4 sound sync hooks. Timeline steps auto-emit cues (eat->munch, drink->sip,
throw->whoosh, dance->beat, sleep->snore, surprised->pop...). cli.py renders
them to a synced WAV with pure-stdlib synth and muxes it into the MP4.
Explicit timeline cues: {"sound":[{"time":1.2,"cue":"pop"}, ...]}"""
import math, struct, wave

AUTO_CUES = {  # action -> [(offset_fraction, cue), ...]
    'eat': [(0.15,'munch'),(0.5,'munch'),(0.85,'munch')],
    'drink': [(0.25,'sip'),(0.7,'sip')],
    'pickup': [(0.75,'pop')],
    'throw': [(0.35,'whoosh'),(0.9,'thud')],
    'dance': [(0.0,'beat'),(0.25,'beat'),(0.5,'beat'),(0.75,'beat')],
    'sleep': [(0.2,'snore'),(0.65,'snore')],
    'surprised': [(0.05,'pop')],
    'jump': [(0.1,'boing'),(0.95,'thud')],
    'wave': [(0.1,'sparkle')],
    'hug': [(0.3,'sparkle')],
    'talk': [(0.1,'blip'),(0.45,'blip'),(0.8,'blip')],
    'walk': [(0.25,'step'),(0.75,'step')],
    'run': [(0.2,'step'),(0.5,'step'),(0.8,'step')],
    'sit': [(0.85,'thud')], 'stand': [(0.1,'pop')],
}

def collect_events(tl):
    events = []
    for step in tl.get('steps', []):
        for frac, cue in AUTO_CUES.get(step.get('action'), []):
            events.append(dict(time=round(step['start']+frac*step['duration'], 3),
                               cue=cue, character=step.get('character'),
                               action=step.get('action')))
    for s in tl.get('sound', []):
        events.append(dict(time=float(s['time']), cue=s['cue'],
                           character=s.get('character'), action='explicit'))
    return sorted(events, key=lambda e: e['time'])

def _tone(buf, sr, t0, dur, f0, f1, amp, kind='sine'):
    n0, n = int(t0*sr), int(dur*sr)
    for i in range(n):
        if n0+i >= len(buf): break
        u = i/max(1, n-1); f = f0+(f1-f0)*u
        ph = 2*math.pi*f*(i/sr)
        env = math.sin(math.pi*u)**1.5
        if kind == 'noise':
            v = math.sin(ph*13.7)*math.sin(ph*7.3+1.7)
        elif kind == 'square':
            v = 0.6 if math.sin(ph) > 0 else -0.6
        else:
            v = math.sin(ph)
        buf[n0+i] += amp*env*v

CUES = {  # cue -> list of (dt, dur, f0, f1, amp, kind)
    'pop': [(0,.12,500,900,.5,'sine')],
    'munch': [(0,.09,180,90,.55,'noise'),(.12,.09,160,80,.5,'noise')],
    'sip': [(0,.35,900,1400,.28,'noise')],
    'whoosh': [(0,.45,300,1200,.4,'noise')],
    'thud': [(0,.18,110,55,.7,'sine')],
    'beat': [(0,.16,150,60,.75,'sine'),(.02,.06,3000,3000,.18,'noise')],
    'snore': [(0,.5,90,60,.5,'square')],
    'boing': [(0,.35,180,520,.5,'sine')],
    'sparkle': [(0,.15,1560,1560,.3,'sine'),(.1,.15,2090,2090,.3,'sine'),(.2,.2,2630,2630,.28,'sine')],
    'blip': [(0,.1,700,950,.32,'square')],
    'step': [(0,.07,140,80,.35,'noise')],
}

CHORDS=[(261.6,329.6,392.0),(220.0,261.6,329.6),(174.6,220.0,261.6),(196.0,246.9,294.0)]  # C Am F G
def _music(buf,sr,duration):
    # v8 cheerful music bed: chord pads + bass + soft arpeggio, low under SFX
    bar=1.0
    for bi in range(int(duration/bar)+1):
        chord=CHORDS[bi%4]; t0=bi*bar
        for f in chord: _tone(buf,sr,t0,bar*0.98,f,f,0.055)
        _tone(buf,sr,t0,bar*0.9,chord[0]/2,chord[0]/2,0.10)
        for ai,f in enumerate(chord+(chord[1]*2,)):
            _tone(buf,sr,t0+ai*0.25,0.22,f*2,f*2,0.045)
def render_wav(events, duration, path, sr=22050, music=True):
    buf = [0.0]*int((duration+0.3)*sr)
    for e in events:
        for dt, dur, f0, f1, amp, kind in CUES.get(e['cue'], CUES['pop']):
            _tone(buf, sr, e['time']+dt, dur, f0, f1, amp, kind)
    if music: _music(buf,sr,duration)
    # v8 gentle echo (room feel) + soft-clip limiter
    echo=int(0.11*sr)
    for i in range(len(buf)-echo): buf[i+echo]+=buf[i]*0.16
    buf=[math.tanh(v*1.15) for v in buf]
    peak = max(1e-6, max(abs(v) for v in buf))
    gain = min(1.0, 0.89/peak)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(b''.join(struct.pack('<h', int(max(-1, min(1, v*gain))*32767))
                                for v in buf))
    return path
