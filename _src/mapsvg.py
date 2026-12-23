"""Draws the soi from the OpenStreetMap geometry in geo.py. Two views: 'walk' (lane points up) and 'north' (north up)."""
from html import escape as E
import geo
from geo import rot, along, door
def d(pts): return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
def plate(x, y, no, s=1, href=None, cls=''):
    w = 9*s + 5*s*len(no)
    g = f'<g class="mp {cls}" transform="translate({x:.1f} {y:.1f})"><rect x="{-w/2:.1f}" y="{-7*s:.1f}" width="{w:.1f}" height="{14*s:.1f}" rx="{1.6*s}"/><text y="{4.2*s:.1f}" font-size="{12*s}">{E(no)}</text></g>'
    return f'<a href="{href}" aria-label="{NAMES.get(no, "")}, No. {no}">{g}</a>' if href else g
NAMES = {'2357': 'Rosdee Restaurant', '50': 'Hostel 24 Backpackers', '55': 'Matcha by Asa Matcha', '72': '72 House & Cafe'.replace('&', 'and'), '73': 'Thaithong 73', '84': 'AJAR Hostel', '120': 'Phudit'}
DOORS = [('50','hostel-24','l'),('55','asa-matcha','r'),('72','72-house','l'),('73','thaithong-73','r'),('84','ajar-hostel','l'),('120','phudit','l')]
def world(T, k, base, north=False):
    """T maps metres to metres; k scales type."""
    L = lambda p: d([T(q) for q in p])
    o = []
    for p in geo.SUK: o.append(f'<path class="m-road" stroke-width="13" d="{L(p)}"/>')
    for n, p in geo.LANES.items():
        if n != 'Soi 95/1': o.append(f'<path class="m-lane" stroke-width="5" d="{L(p)}"/>')
    o.append(f'<path class="m-soi" stroke-width="9" d="{L(geo.S951)}"/>')
    # viaduct and station run between the carriageways
    mid = [((a[0]+b[0])/2, (a[1]+b[1])/2) for a, b in zip(geo.SUK[0][::len(geo.SUK[0])-1], geo.SUK[1][::len(geo.SUK[1])-1])]
    import math
    ux, uy = mid[1][0]-mid[0][0], mid[1][1]-mid[0][1]; l = math.hypot(ux, uy); ux/=l; uy/=l
    via = [mid[0], geo.STN, mid[1]]
    o.append(f'<path class="m-bts" stroke-width="3.4" d="{L(via)}"/>')
    st = [(geo.STN[0]+ux*t, geo.STN[1]+uy*t) for t in (-62, 62)]
    o.append(f'<path class="m-stn" stroke-width="13" d="{L(st)}"/>')
    def label(p, t, cls='', dy=0, a='middle', s=1):
        x, y = T(p); return f'<text class="m-t {cls}" x="{x:.1f}" y="{y+dy:.1f}" text-anchor="{a}" font-size="{9*k*s:.1f}">{E(t)}</text>'
    # lane names, turned along the lane
    def on(n, t0, t, cls=''):
        P = geo.LANES[n]; s = 0
        for a, b in zip(P, P[1:]):
            seg = math.dist(a, b)
            if s+seg >= t0:
                f = (t0-s)/seg; q = (a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f); A, B = T(a), T(b)
                ang = math.degrees(math.atan2(B[1]-A[1], B[0]-A[0])); ang = ang+180 if ang > 90 or ang < -90.01 else ang
                x, y = T(q); return f'<text class="m-n {cls}" transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})" y="{2.6*k:.1f}" text-anchor="middle" font-size="{7.4*k:.1f}">{E(t)}</text>'
            s += seg
    o.append(on('Soi 95', 130, 'Soi 95')); o.append(on('Soi 97', 170, 'Soi 97')); o.append(on('Soi 93', 200, 'Soi 93')); o.append(on('Soi 97/1', 230, 'Soi 97/1'))
    if north or not k == 1 or base is not None: o.append(on('Soi 95/1', 60, 'ซอยสุขุมวิท 95/1', 'big')); o.append(on('Soi 95/1', 380, 'Soi 95/1', 'big'))
    return o, label
def north_map(base, focus=None):
    T = lambda p: (p[0], -p[1])
    o, label = world(T, 1.25, base, True)
    x, y = T(geo.STN); o.append(f'<text class="m-n stn" transform="translate({x:.1f} {y:.1f}) rotate(66)" y="3.4" text-anchor="middle" font-size="9.5">BTS Bang Chak</text>')
    for n in ('1',):
        x, y = T(geo.EXITS[n]); o.append(f'<circle class="m-ex" cx="{x+9:.1f}" cy="{y:.1f}" r="5.5"/><text class="m-exn" x="{x+9:.1f}" y="{y+3:.1f}" text-anchor="middle" font-size="8.5">1</text>')
    for nm, p in geo.POI:
        x, y = T(p); right = rot(p)[1] < 10
        o.append(f'<circle class="m-poi" cx="{x:.1f}" cy="{y:.1f}" r="3"/><text class="m-t" x="{x+(6 if right else -6):.1f}" y="{y+3.6:.1f}" text-anchor="{"start" if right else "end"}" font-size="10.5">{E(nm)}</text>')
    x, y = T(along(6, -14)); o.append(plate(x, y, '2357', 1.1, base+'b/rosdee/', 'me' if focus == 'rosdee' else ''))
    for no, slug, side in DOORS:
        if no in ('55','73'): off = -20
        else: off = 20
        x, y = T(along(door(int(no)), off)); o.append(plate(x, y, no, 1.15, base+f'b/{slug}/', 'me' if focus == slug else ''))
    x, y = T(m_mkt()); o.append(f'<a href="{base}b/bang-chak-market/"><text class="m-t mk" x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="11.5">Bang Chak Market</text></a>')
    if focus:
        at = {'rosdee': along(6, -14), 'bang-chak-market': m_mkt(), **{s: along(door(int(n))) for n, s, _ in DOORS}}[focus]; x, y = T(at)
        x0 = min(max(x-150, -70), 60); y0 = min(max(y-90, -190), -60)
        return f'<svg class="nmap mini" viewBox="{x0:.0f} {y0:.0f} 270 200" role="group" aria-label="Where it is, between BTS Bang Chak and the far end of the soi">{"".join(o)}</svg>'
    return f'<svg class="nmap" viewBox="-160 -225 590 415" role="group" aria-label="Map of Soi Sukhumvit 95/1 and the lanes around it, with BTS Bang Chak at the bottom">{"".join(o)}<g class="m-north" transform="translate(-130 150)"><path d="M0 -14 7 8 0 3-7 8z"/><text y="22" text-anchor="middle" font-size="11">N</text></g><g class="m-scale" transform="translate(300 172)"><path d="M0 0v5h100V0"/><text x="50" y="-3" text-anchor="middle" font-size="10">100 m, about 1½ minutes</text></g></svg>'
def m_mkt():  # between Soi 95 and Soi 95/1, near the main road
    a, b = along(62), geo.LANES['Soi 95'][1]; f = .74; return (a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f)
def walk_map(base=None):
    T = rot; o, label = world(T, 1, base)
    x, y = T(geo.STN); o.append(f'<text class="m-n stn" x="{x+4 if base is None else 80}" y="{y+3.4 if base is None else 9.5}" text-anchor="middle" font-size="{9 if base is None else 8.4}">BTS Bang Chak</text>')
    x, y = T(geo.EXITS['1']); x += 6 if base is None else 0; o.append(f'<circle class="m-ex" cx="{x:.1f}" cy="{y+1:.1f}" r="4.6"/><text class="m-exn" x="{x:.1f}" y="{y+3.6:.1f}" text-anchor="middle" font-size="7.4">1</text>')
    for nm, p in geo.POI:
        x, y = T(p); 
        if x < -95 or (base is not None and (nm == 'Starbucks' or x > 90)): continue
        o.append(f'<circle class="m-poi" cx="{x:.1f}" cy="{y:.1f}" r="2"/><text class="m-t" x="{x:.1f}" y="{y+7:.1f}" text-anchor="middle" font-size="4.6">{E(nm)}</text>')
    o.append('<circle class="m-poi" cx="26" cy="-13" r="2"/><text class="m-t" x="26" y="-17" text-anchor="middle" font-size="4.6">7-Eleven</text>')
    x, y = T(along(8, -15)); o.append(plate(x, y, '2357', .8 if base is None else 1.15, None if base is None else base+'b/rosdee/'))
    for no, slug, side in DOORS:
        x, y = T(along(door(int(no)), -14 if no in ('55','73') else 14)); o.append(plate(x + (0 if base is None else 4 if x > 0 else -4), y, no, .95 if base is None else 1.35, None if base is None else base+f'b/{slug}/'))
    x, y = T(m_mkt()); o.append((f'<a href="{base}b/bang-chak-market/">' if base is not None else '') + f'<text class="m-t mk" x="{x:.1f}" y="{y:.1f}" text-anchor="middle" font-size="5.2">Bang Chak Market</text>' + ('</a>' if base is not None else ''))
    ex = T(geo.EXITS['1']); mouth = (3, 2)
    trail = [(ex[0]-5, ex[1]+1), (4, -1.5)] + [T(along(s)) for s in (7, 60, 113, 163, 190, 240, 271.2)]
    import math
    ln = sum(math.dist(a, b) for a, b in zip(trail, trail[1:]))
    if base is not None: return f'<svg class="nmap tall" viewBox="-115 -300 230 345" role="group" aria-label="Map of Soi Sukhumvit 95/1 with BTS Bang Chak at the bottom and the lane running up">{"".join(o)}<g class="m-north" transform="translate(-98 -270) rotate(-68)"><path d="M0 -11 5.5 6 0 2.4-5.5 6z"/></g><text class="m-t" x="-98" y="-250" text-anchor="middle">North</text></svg>'
    svg = f'<svg class="wmap" viewBox="-115 -320 260 375" width="1300" height="1875" aria-hidden="true">{"".join(o)}<text class="m-t" transform="translate(-10 -62) rotate(-90)" text-anchor="middle" font-size="7.4" style="font-family:var(--h);font-weight:500">ซอยสุขุมวิท 95/1</text><path class="m-case" d="{d(trail)}"/><path class="m-trail" pathLength="1" d="{d(trail)}"/></svg>'
    return svg, trail, lambda no: sum(math.dist(a, b) for a, b in zip(trail[:3], trail[1:3])) - 7 + door(no)
if __name__ == '__main__':
    s, t, f = walk_map(); print(f(72)); print(len(s), len(north_map('')), t)
