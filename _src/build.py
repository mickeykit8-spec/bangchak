#!/usr/bin/env python3
"""Builds the Soi Sukhumvit 95/1 guide into the repository root.  python3 _src/build.py"""
import json, os, re, shutil, sys
from html import escape as X
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from places import *
import mapsvg, pages_text as PT, chars
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
URL = 'https://mickeykit8-spec.github.io/bangchak/'
DATE = '2026-12-23'
LIVE = json.load(open(os.path.join(HERE, 'live-seo.json')))
BY = {p['slug']: p for p in PLACES}
CHECK = 'December 2026'

# Descriptions that said something untrue on the old site. Everything else is kept word for word.
DESC = {
 'b/rosdee/': 'Hainanese roast duck and stir-fried pork noodles. Corner of Soi 95/1 and Sukhumvit Rd, near BTS Bang Chak, Bangkok.',
 'businesses/': 'All the places in this guide, on Soi 95/1 and just around the corner. Filter by type or search by name.',
 'map/': 'Street map of Soi Sukhumvit 95/1 with house numbers, BTS Bang Chak exit 1 and Bang Chak Market.',
 'b/bang-chak-market/': "Cooked food, fruit and snacks; the neighbourhood's main market. By Soi 95, two or three minutes on foot from BTS Bang Chak exit 1, Bangkok.",
 'blogs/': 'Longer pieces on staying in Bang Chak: choosing a place to sleep, getting in from the airport, and a day of eating on Soi 95/1.',
 'essentials/': 'What you need in your first hour near Soi 95/1: a 24-hour 7-Eleven, a 24-hour pharmacy, cash machines, laundry and a clinic, all by BTS Bang Chak.',
 'street-food/': 'Bang Chak is not a night-market district. The food is in Bang Chak Market by Soi 95, open all day, and at the soup and noodle shops on the soi.',
 'things-to-do/': 'A quiet neighbourhood with a few good reasons to linger: the market, a handful of cafés, and True Digital Park one stop east.',
 'b/thaithong-73/': 'Whole loft shophouse for groups, sleeps 8; run by the makers of this guide. No. 73, Soi 95/1, about 3 minutes on foot from BTS Bang Chak, Bangkok. Opening soon.',
 'b/familymart/': 'This FamilyMart has closed. The nearest convenience store to Soi 95/1 is the 24-hour 7-Eleven beside the soi, near BTS Bang Chak, Bangkok.',
 'b/gelato-agency/': 'Gelato Agency on Soi Sukhumvit 95 is marked permanently closed. Cafés still open near BTS Bang Chak, Bangkok.',
 'b/cheerio-piza/': 'Cheerio Piza on Soi 95/1 has probably closed. Places to eat that are open near BTS Bang Chak, Bangkok.',
 'b/ministry-of-roasters/': 'Coffee roaster and bakery at 1 Sukhumvit 101/1, about 2 km from Soi 95/1 and BTS Bang Chak, Bangkok.',
}
NAV = [('food/', 'Food'), ('stay/', 'Stay'), ('essentials/', 'Essentials'), ('things-to-do/', 'Things to do'), ('getting-here/', 'Getting here'), ('map/', 'Map'), ('businesses/', 'Businesses'), ('blogs/', 'Blogs'), ('th/', '<span lang="th">ไทย</span>')]
MENU = [('', 'Home'), ('th/', '<span lang="th">ภาษาไทย</span>'), ('food/', 'Where to eat'), ('street-food/', 'Street food'), ('stay/', 'Where to stay'), ('essentials/', 'Essentials'), ('local-shops/', 'Local shops'), ('things-to-do/', 'Things to do'), ('places-to-visit/', 'Places to visit'), ('getting-here/', 'Getting here'), ('map/', 'Map'), ('businesses/', 'Businesses'), ('blogs/', 'Blogs'), ('guide/', 'All guide pages'), ('submit/', 'List a business <span lang="th" class="nb">ลงร้านฟรี</span>')]

def th(s): return f'<span lang="th">{X(s)}</span>' if s else ''
def H(h): return X(json.dumps(h), quote=True)
def now(h): return f'<span class="now" data-h="{H(h)}"></span>' if h else ''
def pl(p):
    if p['no']: return f'<span class="pl{" off" if p["status"] == "closed" else ""}">{p["no"]}</span>'
    return f'<span class="pl st{" off" if p["status"] == "closed" else ""}">{dict(near="Market", far="101/1").get(p["street"], "Soi "+p["street"]) if p["street"] != "corner" else "Corner"}</span>'
def st(t): return f'<span class="pl st">{X(t)}</span>'
def mins(m): return max(1, round(m/75))
def door(p, b, kind=False, stay=False):
    ty = p.get('both', p['type'])
    if stay and p['slug'] == '72-house': return f'<li>{pl(p)}<div><h3><a href="{b}b/72-house/">72 House &amp; Cafe</a> <span class="own">Ours</span></h3><p>A whole house for up to 12, with a café downstairs and a rooftop.</p></div><p class="h">On Airbnb, two nights minimum<br>225 m from BTS exit 1</p></li>'
    m = f'<br>{p["m"]} m from BTS exit 1' if p.get('m') else ''
    note = {'soon': 'Not open yet', 'closed': 'Closed', 'unsure': 'Not confirmed', 'far': 'About 2 km away'}.get(p['status'])
    hrs = X(p['hours']) if p['hours'] and p['status'] not in ('soon', 'unsure') else ''
    k = f'<p class="kind">{p["type"]}</p>' if kind else ''
    return f'<li data-type="{ty}">{pl(p)}<div>{k}<h3><a href="{b}b/{p["slug"]}/">{X(p["name"])} {th(p["th"])}</a>{" <span class=own>Ours</span>" if p.get("own") else ""}</h3><p>{X(p["short"])}.</p></div><p class="h">{now(p["hrs"]) if p["status"] in ("ok","far") else ""}{"<strong>"+note+"</strong>" + ("<br>" if hrs else "") if note else ""}{hrs}{m}</p></li>'
sid = lambda n: re.sub('[^a-z0-9]+', '-', n.lower()).strip('-')
def row(r, plate):
    n, t, what, where, hrs, H_ = r
    return f'<li id="{sid(n)}">{plate}<div><h3>{X(n)} {th(t)}</h3><p>{X(what)}</p></div><p class="h">{now(H_)}{X(hrs)}<br>{X(where)}</p></li>'
def plate_for(where):
    m = re.search(r'Soi (?:Sukhumvit )?(\d+(?:/1)?)', where)
    return st('Market') if 'Market' in where else st('Soi ' + m[1]) if m else st('Main rd')
def gate(no, b, img, alt, label, small, start=''):
    return f'<button class="gate" type="button" data-tour="{no}"{f" data-start={start}" if start else ""}><img src="{b}assets/{img}" alt="{X(alt)}" width="1295" height="864" loading="lazy"><span class="leaf l"></span><span class="leaf r"></span><span class="go">{label}<small>{small}</small></span></button>'
def pic(b, d, n, alt, w=1295, h=864, cls=''): return f'<img src="{b}assets/{d}/{n}.webp" alt="{X(alt)}" width="{w}" height="{h}" loading="lazy"{f" class={cls}" if cls else ""}>'
FMT = lambda s, b: s.replace('{b}', b)

PAGES = {}   # key -> (h1 text for crumbs, body html)

STRIP = [('2357', 60, 'rosdee', 0), ('50', 173, 'hostel-24', 1), ('55', 184, 'asa-matcha', 0), ('72', 223, '72-house', 1), ('73', 225, 'thaithong-73', 0), ('84', 250, 'ajar-hostel', 1), ('120', 309, 'phudit', 1)]
def strip(b, on, spots=(), span=330):
    # the soi as one straight line, to scale from BTS exit 1; left-hand doors above, right-hand doors below
    f = lambda m: f'{m/span*100:.1f}%'
    o = ''.join(f'<a class="{"on" if s in on else ""} {"dn" if r else "up"}" style="left:{f(m)}" href="{b}b/{s}/" aria-label="{X(BY[s]["name"])}, No. {n}, {m} metres in"><span class="pl">{n}</span></a>' for n, m, s, r in STRIP if (s in on or not spots) and m <= span)
    o += ''.join(f'<span class="sp {"dn" if r else "up"}{" rt" if m > span*.88 else ""}" style="left:{f(m)}">{X(t)}</span>' for t, m, r in spots)
    return f'<div class="strip" role="group" aria-label="These doors along the soi, in metres from BTS exit 1"><div class="ln"><i style="left:0;width:{f(60)}"></i><b class="{("hi low" if any(m < 70 for _, m, _r in spots) and span > 200 else "hi") if spots else ""}" style="left:0">BTS exit 1</b>{"" if spots else f'<b class="mo" style="left:{f(60)}">Soi 95/1 starts</b><b class="en" style="right:0">{span} m</b>'}{o}</div></div>'
def head(h1, lead, colour, b, crumbs=(), lane=''):
    c = ''.join(f'<a href="{b}{u}">{X(t)}</a> / ' for u, t in (('', 'Home'),) + tuple(crumbs))
    return f'<div class="pg {colour}"><div class="in"><p class="crumb">{c}{h1}</p><h1>{h1}</h1><p class="lead">{lead}</p></div></div>{lane}'
def sec(h, inner, lead='', cls='sec', id=''): return f'<section class="{cls}"{f" id={id}" if id else ""}><div class="in">{f"<h2>{h}</h2>" if h else ""}{f"<p class=lead>{lead}</p>" if lead else ""}{inner}</div></section>'
def perch(h, ck, inner, id=''): return f'<section class="sec"{f" id={id}" if id else ""}><div class="in"><div class="hk"><h2>{h}</h2>{ck}</div>{inner}</div></section>'
def ul(items): return f'<ul class="ds">{"".join(items)}</ul>'
def next_up(b, *keys):
    d = dict(MENU); d['b/72-house/'] = 'Walk inside No. 72'; d['b/bang-chak-market/'] = 'Bang Chak Market'
    return f'<section class="band cream"><div class="in"><h2>Where next</h2><ul class="ch">{"".join(f"""<li><a href="{b}{k}"><b>{d[k]}</b><span>{PT.NEXT[k]}</span></a></li>""" for k in keys)}</ul></div></section>'

# ---------------------------------------------------------------- home
def home():
    b = ''; svg, trail, at = mapsvg.walk_map(); P = BY
    def li(p): return f'<li>{pl(p)}<div><a href="b/{p["slug"]}/">{X(p["name"])}</a> {th(p["th"])}<br>{X(p["short"])}</div></li>'
    def step(m, h, p, extra='', plate='', d=None): return f'<li class="step" data-m="{(at(d) if d else m):.1f}" data-l="{m}"><p class="m">{plate}{("At BTS exit 1" if m == 0 else f"{m} m from BTS exit 1")}</p><h3>{h}</h3><p>{p}</p>{extra}</li>'
    steps = ''.join([
      step(0, 'Come down at exit 1', 'Keep Sukhumvit Road on your left and walk back towards On Nut. You pass a 7-Eleven, open 24 hours, and there are cash machines and a 24-hour pharmacy by the mouth of the soi. <a href="essentials/">Other essentials</a>'),
      step(60, 'Turn right just before Rosdee', 'The duck restaurant is on the far corner, and the blue street sign says <span lang="th">ซอยสุขุมวิท 95/1</span>.', f'<ul>{li(P["rosdee"])}</ul><p style="margin-top:12px">Bang Chak Market is one lane further along, by Soi 95. <a href="b/bang-chak-market/">Market hours</a></p>', '<span class="pl">2357</span>'),
      step(90, 'Soup first', 'Two pork soup shops share the start of the soi: <strong>Lung Pin</strong> from 6:00 to 13:00, <strong>Jae Jiab</strong> from 16:00 to 22:00. Lung Pin rests on Monday, Jae Jiab on Sunday.', '<p style="margin-top:12px"><a href="street-food/">Street food by the station</a></p>'),
      step(185, 'Matcha behind the beauty salon', 'Asa Matcha is inside Namtal Beauty Studio at No. 55. Hostel 24 is across the lane at No. 50.', f'<ul>{li(P["asa-matcha"])}{li(P["hostel-24"])}</ul>', '<span class="pl">55</span>', 55),
      step(225, 'Ours: No. 72 and No. 73', 'You are about three minutes from the train. Look for the white window grille and the oak slats.', f'<ul>{li(P["72-house"])}{li(P["thaithong-73"])}</ul><button class="btn" type="button" data-tour="72">Walk inside No. 72</button>', '<span class="pl">72</span><span class="pl">73</span>', 72.5),
      step(310, 'Noodles at the far end', 'Phudit does crab curry over soft rice noodles at No. 120. Call before you go, it may be takeaway only. AJAR Hostel is on the way, at No. 84.', f'<ul>{li(P["ajar-hostel"])}{li(P["phudit"])}</ul>', '<span class="pl">120</span>', 120),
    ])
    board = [P[k] for k in ('rosdee', 'asa-matcha', '72-house', 'phudit', 'bang-chak-market')]
    bi = ''.join(f'<li>{pl(p)}<h3><a href="b/{p["slug"]}/">{X(p["name"])}</a>{" <span class=own>Ours</span>" if p.get("own") else ""}</h3><p class="h">{now(p["hrs"])}<span>{X(p["hours"].replace("Café: ",""))}</span></p></li>' for p in board)
    bi += ''.join(f'<li>{pt}<h3>{X(r[0])}</h3><p class="h">{now(r[5])}<span>{X(r[4])}</span></p></li>' for r, pt in ((STREET[0], st('95/1')), (STREET[1], st('95/1')), (STREET[4], st('Soi 95'))))
    bi += f'<li>{st("Corner")}<h3>7-Eleven</h3><p class="h">{now(ESSENTIALS[0][5])}<span>24 hours</span></p></li>'
    faq = ''.join(f'<details><summary>{X(q)}</summary><p>{a}</p></details>' for q, a in PT.FAQ)
    ch = ''.join(f'<li><a href="{k}"><b>{t}</b><span>{PT.NEXT[k]}</span></a></li>' for k, t in MENU[2:11] if k != 'map/') + f'<li><a href="businesses/"><b>Businesses</b><span>{PT.NEXT["businesses/"]}</span></a></li>'
    return f'''<div class="hero"><img src="assets/72/street.webp" alt="Shophouses on Soi Sukhumvit 95/1: a pale blue front, the white grille of No. 72 and a blue folding gate next door" width="1295" height="864" fetchpriority="high"><div class="sign">{chars.cat()}<h1><span lang="th">ซอยสุขุมวิท 95/1</span> <span class="en">Soi Sukhumvit 95/1</span></h1></div></div>
<div class="in intro"><p>One Bangkok soi, door by door. Where to sleep, what to eat and what is open, from the steps of BTS Bang Chak to No. 120. Made by the people who run No. 72.</p><p class="live" hidden></p><div class="acts"><a class="btn" href="#walk">Walk the soi</a><a class="btn lt" href="#inside">Step inside No. 72</a></div></div>
<section class="walk" id="walk" data-trail="{H([[round(a,1),round(c,1)] for a,c in trail])}"><div class="in head"><h2>From the train to No. 120</h2><p>310 metres, about four minutes. Scroll and the map walks with you. <a href="#now" style="color:#fff">Skip to what is open</a></p></div>
<div class="stage">{svg}<span class="you"></span><p class="dist"><b>0 m</b><span>at BTS exit 1</span></p></div><ol class="steps">{steps}</ol></section>
<section class="band sky" id="now"><div class="in board"><div><h2>On the soi right now</h2><p class="clock" hidden></p><p class="nopen"></p><p>Bangkok time, from hours listed online in {CHECK}. Small shops take days off without notice, so call ahead for anything you would cross town for.</p><button class="btn lt allh" type="button" hidden>Show all hours</button></div><ul class="ds" data-sort>{bi}</ul></div></section>
<section class="band" id="inside"><div class="in"><h2>Open the gate and walk in</h2><p class="lead">Two of the shophouses on the soi are ours. Go through them room by room, from the front door to the roof, on your phone.</p>
<div class="doors"><div><div class="door-h"><span class="pl">72</span><h3>72 House &amp; Cafe</h3></div>{gate('72', '', '72/cafe-door.webp', 'Looking into the café at No. 72 from the front door', 'Walk inside', 'Real photos, 17 stops')}<p class="door-n">Café, four rooms and a rooftop, built from the owner’s own photos. <a href="b/72-house/">See every room and how to book</a></p></div>
<div><div class="door-h"><span class="pl">73</span><h3>Thaithong 73</h3></div>{gate('73', '', '73/door.webp', 'Computer drawing of the planned living room at No. 73, two storeys high with a loft', 'Walk the preview', 'Design preview, 12 stops')}<p class="door-n"><strong>Not furnished yet.</strong> The building is there. The rooms you see are drawings made from its measured floor plan. <a href="b/thaithong-73/#floors">Open it floor by floor</a></p></div></div></div></section>
<section class="band"><div class="in"><h2>The whole stay, start to finish</h2><ul class="ch two">{ch}</ul></div></section>
<section class="band cream"><div class="in"><h2>Questions people ask</h2><div class="faq">{faq}</div></div></section>'''

# ---------------------------------------------------------------- inner pages
def WHEN(b):
    A, B = 6, 23; pc = lambda h: max(0, min(100, (h-A)/(B-A)*100)); t = lambda h: f'{int(h)}:{int(h%1*60):02d}'
    L = [(BY[k]['name'].replace(' Restaurant', '').replace('Matcha by ', ''), BY[k]['hrs'], f'{b}b/{k}/') for k in ('bang-chak-market', 'rosdee', 'asa-matcha', '72-house', 'phudit')] + [(r[0], r[5], '#' + sid(r[0])) for r in STREET]
    L.sort(key=lambda x: (x[1][1][0][0], x[1][1][0][1]))
    rows = ''.join(f'<li><span class="who">' + (f'<a href="{u}">{X(n)}</a>' if u else X(n)) + f'</span><span class="bar" data-bar="{H(h)}">' + ''.join(f'<i style="left:{pc(a):.1f}%;width:{pc(z)-pc(a):.1f}%"><span>{t(a)} to {t(z)}</span></i>' for a, z in h[1]) + '</span></li>' for n, h, u in L)
    ticks = ''.join(f'<b style="left:{pc(h):.1f}%">{h}</b>' for h in (6, 9, 12, 15, 18, 21))
    return f'<section class="sec"><div class="in"><h2>Who is open when</h2><p class="day">On a Tuesday</p><div class="when" data-a="{A}" data-b="{B}"><div class="hrs" aria-hidden="true">{ticks}</div><ul>{rows}</ul><div class="tnow" hidden aria-hidden="true"></div></div></div></section>'
def food():
    b = '../'
    return head('Where to eat on and around Soi 95/1', 'Restaurants and cafés on the soi and the next one over. Most are lunch-and-early-dinner places that close by 21:00.', 'pink', b, lane=strip(b, ('rosdee', 'asa-matcha', '72-house', 'phudit'))) + \
      WHEN(b) + perch('If you need', chars.duck(), PT.NEED, 'need') + \
      sec('On the soi', ul([door(BY['rosdee'], b), row(STREET[0], st('95/1')), row(STREET[1], st('95/1')), row(STREET[2], st('95/1')), door(BY['phudit'], b)])) + \
      sec('In the market', ul([door(BY['bang-chak-market'], b), row(STREET[3], st('Market'))])) + \
      sec('Coffee and matcha', ul([door(BY['asa-matcha'], b), door(BY['72-house'], b)] + [row(r, plate_for(r[3])) for r in CAFES])) + \
      sec('Past the station, Soi 97 and 97/1', ul([row(r, plate_for(r[3])) for r in NEARFOOD])) + sec('The lane before, Soi 95', ul([row(STREET[4], st('Soi 95')), door(BY['ta-lam'], b)])) + \
      f'<div class="in"><p class="src">Hours as listed on Google Maps and Wongnai in {CHECK}. 72 House &amp; Cafe is run by the people who make this guide.</p></div><div style="height:48px"></div>' + next_up(b, 'street-food/', 'essentials/', 'stay/', 'map/')
def street_food():
    b = '../'
    return head('Street food by BTS Bang Chak', DESC['street-food/'], 'pink', b, lane=strip(b, ('phudit',), (('Lung Pin', 78, 1), ('Jae Jiab', 96, 0), ('Non Noodles', 306, 0)))) + \
      sec('The market', ul([door(BY['bang-chak-market'], b), row(STREET[3], st('Market'))])) + \
      sec('Shophouse kitchens', ul([row(r, plate_for(r[3])) for r in (STREET[0], STREET[2], STREET[1], STREET[4])])) + \
      sec('How to order', PT.ORDER) + next_up(b, 'food/', 'blogs/', 'essentials/', 'map/')
def stay():
    b = '../'
    return head('Where to stay on Soi Sukhumvit 95/1', 'Places to sleep on Soi 95/1, from hostel beds to a whole house for a group. All are a few minutes on foot from BTS Bang Chak.', 'sky', b, lane=strip(b, ('hostel-24', '72-house', 'thaithong-73', 'ajar-hostel'))) + \
      sec('Four doors, in walking order', ul([door(BY[k], b, stay=True) for k in ('hostel-24', '72-house', 'thaithong-73', 'ajar-hostel')]) + '<p class="src"><strong>Two of these are ours.</strong> 72 House &amp; Cafe and Thaithong 73 are run by the people who make this guide. The two hostels are not, and have not paid to be here.</p>') + \
      f'<section class="band cream"><div class="in cols"><div><h2>See the house before you book</h2><p class="lead">No. 72 takes up to 12 people over five floors, with stairs only. Walk it first and check that it suits your group.</p><p style="margin-top:20px"><a class="btn" href="{b}b/72-house/">Rooms, rules and photos</a></p></div><div>{gate("72", b, "72/cafe-door.webp", "Looking into the café at No. 72 from the front door", "Walk inside", "Real photos")}</div></div></section>' + \
      sec('Which one suits you', PT.WHICH) + next_up(b, 'getting-here/', 'essentials/', 'food/', 'blogs/')
def essentials():
    b = '../'
    items = ''.join(f'<li>{plate_for(w) if "soi mouth" not in w and "mouth of" not in w else st("Corner")}<div><p class="kind">{k}</p><h3>{X(n)} {th(t)}</h3><p>{X(w)}</p></div><p class="h">{now(H_)}{X(h)}</p></li>' for k, n, t, w, h, H_ in ESSENTIALS)
    return head('Essentials near Soi 95/1', DESC['essentials/'], 'sky', b, lane=strip(b, (), (('7-Eleven', 33, 1), ('Pharmacy', 52, 0), ('Cash', 72, 1)), 120)) + sec('What is where', f'<ul class="ds">{items}</ul><p class="src">Hours as listed on Google Maps in {CHECK}. The FamilyMart that used to be at the soi mouth has gone.</p>') + sec('Numbers worth saving', PT.NUMBERS) + next_up(b, 'local-shops/', 'getting-here/', 'food/', 'map/')
def local_shops():
    b = '../'
    return head('Local shops near Soi 95/1', 'A barber, a massage shop, a laundry and a gym, all near BTS Bang Chak. None of them is on Soi 95/1 itself.', 'cream', b) + sec('Haircuts, massage, laundry', ul([row(r, plate_for(r[3])) for r in SHOPS]) + f'<p class="src">Hours as listed on Google Maps in {CHECK}. Know a shop we have missed? <a href="{b}submit/">List it for free</a>.</p>') + next_up(b, 'essentials/', 'businesses/', 'submit/', 'map/')
def things():
    b = '../'
    return head('Things to do around Bang Chak', DESC['things-to-do/'], 'cream', b) + sec('On foot', PT.TODO_FOOT.replace('{b}', b)) + sec('One stop on the BTS', ul([row((v[0], v[1], v[2], v[3], v[4], v[5]), st('E11')) for v in VISIT if v[6] == 1])) + sec('When it rains', PT.RAIN.replace('{b}', b)) + next_up(b, 'places-to-visit/', 'food/', 'local-shops/', 'getting-here/')
def visit():
    b = '../'
    return head('Places to visit near Bang Chak', 'Bang Chak is residential, so the sights are a short ride away. These are the ones worth the trip.', 'cream', b) + \
      sec('One stop on the BTS', ul([row(v[:6], st('E11')) for v in VISIT if v[6] == 1])) + sec('A short taxi ride', ul([row(v[:6], st('Taxi')) for v in VISIT if v[6] == 2])) + \
      sec('Half a day out', ul([row(v[:6], st('Ferry')) for v in VISIT if v[6] == 3]) + f'<p class="src">Hours as listed online in {CHECK}. Bang Kachao looks close on the map, but the river is in the way: there is no direct bridge from this side.</p>') + next_up(b, 'things-to-do/', 'getting-here/', 'food/', 'blogs/')
def getting():
    b = '../'
    return head('Getting to Soi Sukhumvit 95/1', 'Soi 95/1 starts at BTS Bang Chak, on the Sukhumvit Line between On Nut and Punnawithi.', 'blue', b) + \
      perch('From the platform to the soi', chars.dog(), PT.WALK_IN + f'<p style="margin-top:22px"><a class="btn lt" href="{b}#walk">Walk it on the map</a></p>') + \
      sec('Show this to a driver', '<div class="sign show"><p lang="th">กรุณาไปส่งที่ <span class="nb">ซอยสุขุมวิท 95/1</span><br>ใกล้บีทีเอสบางจาก <span class="nb">ทางออก 1</span><br>ปากซอยมีร้านรสดี</p><p class="en">Please take me to Soi Sukhumvit 95/1, near BTS Bang Chak exit 1. Rosdee restaurant is at the corner.</p></div>') + \
      sec('From the airports', PT.AIRPORT) + sec('Getting about once you are here', PT.ABOUT) + next_up(b, 'stay/', 'essentials/', 'map/', 'blogs/')
def map_():
    b = '../'
    L = [p for p in PLACES if p['status'] in ('ok', 'soon', 'unsure')]
    return head('Map of the soi', 'Red plates are house numbers. Tap one to open its page.', 'sky', b) + f'<section class="sec"><div class="in">{mapsvg.north_map(b)}{mapsvg.walk_map(b)}<ul class="keys"><li><span class="pl">72</span>In this guide</li><li><span class="exk">1</span>BTS exit</li></ul><p class="src">Streets © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>. Doors are placed by house number, so expect them to be a few metres out.</p></div></section>' + sec('In walking order', ul([door(p, b) for p in sorted([q for q in L if q['m']], key=lambda p: p['m'])])) + sec('Off the lane', ul([door(BY['ta-lam'], b)])) + next_up(b, 'getting-here/', 'essentials/', 'food/', 'businesses/')
def businesses():
    b = '../'
    L = [p for p in PLACES if p['status'] in ('ok', 'soon', 'unsure')]
    opts = ''.join(f'<option value="{t}">{t}</option>' for t in ('Food', 'Street food', 'Café', 'Stay'))
    gone = ', '.join(f'<a href="{b}b/{p["slug"]}/">{X(p["name"])}</a>' for p in PLACES if p['status'] == 'closed')
    return head('Businesses', 'All the places in this guide, on Soi 95/1 and just around the corner, in the order you walk past them.', 'cream', b, lane=strip(b, tuple(x[2] for x in STRIP))) + f'<section class="sec"><div class="in"><h2 class="vh">All places</h2><div class="tools" hidden><label>Type<select data-filter="dir"><option value="">All types</option>{opts}</select></label><label>Search<input id="q" type="search" autocomplete="off"></label><p id="count" role="status" style="margin:0 0 12px"></p></div><ul class="ds" id="dir">{"".join(door(p, b, True) for p in sorted(L, key=lambda p: p["m"] or 999))}</ul><p class="src">Checked in {CHECK} against Google Maps, Wongnai and Trip.com. No one pays to be listed. 72 House &amp; Cafe and Thaithong 73 are run by the people who make this guide.</p><p class="src">Taken off the list: {gone}, which have closed or probably closed, and <a href="{b}b/ministry-of-roasters/">Ministry of Roasters</a>, which is about 2 km away.</p></div></section>' + f'<section class="band pink"><div class="in"><h2>Is your shop on the soi?</h2><p class="lead">A listing is free. <span lang="th">ลงร้านในไกด์นี้ได้ฟรี</span></p><p style="margin-top:20px"><a class="btn" href="{b}submit/">List a business</a></p></div></section>'
def thai():
    b = '../'; P = lambda no: f'<span class="pl{"" if no.isdigit() else " st"}">{no}</span>'
    def hr(k): return STREET[int(k[1])][5] if k[0] == 'S' and k[1:].isdigit() else BY[k]['hrs']
    def r(no, n, d, h, k): return f'<li>{P(no)}<div><h3>{n if k[0] == "S" and k[1:].isdigit() else f'<a href="{b}b/{k}/">{X(n)}</a>'}</h3><p>{X(d)}</p></div><p class="h">{now(hr(k))}{h}</p></li>'
    stay_ = [('50', 'Hostel 24 Backpackers', 'โฮสเทลราคาประหยัด เช็กอิน 14.00-23.30 น.', 'โทร 099 226 9178', 'hostel-24'), ('72', '72 House &amp; Cafe <span class="own">ของเรา</span>', 'บ้านทั้งหลัง พักได้ 12 คน 4 ห้องนอน มีดาดฟ้า ไม่มีลิฟต์ ไม่เหมาะกับเด็กเล็ก', 'จองผ่าน Airbnb อย่างน้อย 2 คืน', '72-house'), ('73', 'Thaithong 73 <span class="own">ของเรา</span>', 'บ้านสไตล์ลอฟต์ วางแผนให้พักได้ 8 คน ยังไม่ได้ตกแต่งและยังไม่เปิดจอง', 'ยังไม่เปิด', 'thaithong-73'), ('84', 'AJAR Hostel', 'โฮสเทลอีกแห่งในซอย มีเตียงรวม', 'จองได้ที่ Hostelworld, Agoda หรือ Trip.com', 'ajar-hostel')]
    return head('ซอยสุขุมวิท 95/1', 'ไกด์ซอยเล็ก ๆ ข้างบีทีเอสบางจาก ร้านไหนเปิดกี่โมง พักที่ไหนได้ และเดินเข้าซอยยังไง', 'blue', b, lane=strip(b, tuple(x[2] for x in STRIP))).replace('>Home</a>', '>หน้าแรก</a>') + \
      sec('เดินจากบีทีเอส', '<ol class="how"><li><h3>ออกทางออก 1</h3><p>เดินย้อนไปทางอ่อนนุช ให้ถนนสุขุมวิทอยู่ซ้ายมือ</p></li><li><h3>เลี้ยวขวาก่อนถึงร้านรสดี</h3><p>เดินประมาณ 60 เมตรก็ถึงปากซอย มี 7-Eleven ร้านยา 24 ชั่วโมง และตู้เอทีเอ็มอยู่แถวนั้น</p></li><li><h3>ดูเลขบ้าน</h3><p>เลขที่ 72 ห่างจากบีทีเอสประมาณ 225 เมตร เดินราว 3 นาที ส่วนเลขที่ 120 ประมาณ 310 เมตร</p></li></ol>') + \
      sec('กินอะไรดี', ul([r(*x) for x in PT.TH_ROWS]) + '<p class="src">เวลาเปิด-ปิดเช็กจาก Google Maps และวงใน เมื่อธันวาคม 2569 ร้านเล็กอาจหยุดโดยไม่แจ้ง โทรถามก่อนถ้าตั้งใจมาไกล</p>') + \
      sec('ที่พักในซอย', ul([f'<li>{P(no)}<div><h3><a href="{b}b/{k}/">{n}</a></h3><p>{d}</p></div><p class="h">{h}</p></li>' for no, n, d, h, k in stay_])) + \
      f'<section class="band cream"><div class="in cols"><div><h2>เดินดูข้างในเลขที่ 72</h2><p class="lead">เดินดูทีละห้องตั้งแต่หน้าร้านถึงดาดฟ้า จากรูปถ่ายจริงของบ้าน</p></div><div>{gate("72", b, "72/cafe-door.webp", "มองเข้าไปในคาเฟ่เลขที่ 72 จากประตูหน้า", "เข้าไปดูข้างใน", "รูปถ่ายจริง 17 จุด")}</div></div></section>' + \
      f'<section class="band pink"><div class="in"><h2>มีร้านอยู่ในซอยนี้ใช่ไหม</h2><p class="lead">ลงร้านในไกด์นี้ได้ฟรี ร้านอื่นในไกด์ไม่ได้จ่ายเงินเพื่อลง เว็บนี้ทำโดยเจ้าของ 72 House &amp; Cafe และ Thaithong 73</p><p style="margin-top:20px"><a class="btn" href="{b}submit/">ลงร้านฟรี</a></p></div></section>'
def guide():
    b = '../'
    return head('Guide', 'Eight short pages answering what visitors actually ask: where to sleep, what to eat, where the essentials are and how to get here.', 'sky', b) + '<section class="sec"><div class="in"><ul class="ch" style="margin-top:0">' + ''.join(f'<li><a href="{b}{k}"><b>{t}</b><span>{PT.NEXT[k]}</span></a></li>' for k, t in [m for m in MENU if m[0] in ('stay/', 'food/', 'street-food/', 'essentials/', 'getting-here/', 'things-to-do/', 'places-to-visit/', 'local-shops/')]) + '</ul></div></section>' + next_up(b, 'map/', 'businesses/', 'blogs/', 'submit/')
def submit():
    b = '../'
    return head('<span class="lg" data-lg="th" lang="th">ลงร้านฟรี</span> <span class="lg" data-lg="en">List a business</span>', '<span class="lg" data-lg="th" lang="th">ร้านค้า แผงลอย คาเฟ่ หรือที่พักในซอยสุขุมวิท 95/1 และละแวกใกล้เคียง ลงได้ฟรี</span> <span class="lg" data-lg="en">Free for any shop, stall, café or stay on Soi 95/1 and the streets around it. We check each listing before it goes up.</span>', 'pink', b) + PT.SUBMIT
def blogs():
    b = '../'
    return head('Blogs', DESC['blogs/'], 'cream', b) + '<section class="sec"><div class="in"><ul class="pi">' + ''.join(f'<li><h2><a href="{b}blogs/{k}/">{X(v["title"])}</a></h2><p>{X(v["desc"])}</p></li>' for k, v in PT.POSTS.items()) + '</ul></div></section>'
PT.POSTS['where-to-stay-bts-bang-chak'].update(doors=('hostel-24', '72-house', 'thaithong-73', 'ajar-hostel'), lane=lambda b: strip(b, ('hostel-24', '72-house', 'thaithong-73', 'ajar-hostel')))
PT.POSTS['suvarnabhumi-to-soi-95-1'].update(doors=('rosdee', 'hostel-24', '72-house', 'ajar-hostel'), lane=lambda b: strip(b, ('rosdee', 'hostel-24', '72-house', 'ajar-hostel')))
PT.POSTS['day-of-eating-soi-95-1'].update(doors=('bang-chak-market', 'asa-matcha', '72-house', 'phudit', 'rosdee'), lane=lambda b: strip(b, (), (('18:30 duck', 60, 1), ('6:00 soup', 82, 0), ('10:00 matcha', 184, 0), ('12:30 noodles', 309, 1))))
def post(k):
    b = '../../'; v = PT.POSTS[k]
    return head(X(v['title']), X(v['desc']), 'cream', b, (('blogs/', 'Blogs'),), lane=v['lane'](b)) + f'<article class="sec"><div class="in cols"><div class="post">{FMT(v["body"], b)}<p class="src">Written in {CHECK}. 72 House &amp; Cafe and Thaithong 73 are run by the people who make this guide.</p></div><aside aria-label="In this piece"><h2 style="font-size:1.375rem">In this piece</h2><ul class="ds slim">{"".join(door(BY[x], b) for x in v["doors"])}</ul></aside></div></article>' + next_up(b, *v['next'])

def facts(p, extra=()):
    r = [('Address', X(p['addr'])), ('Hours', now(p['hrs']) + X(p['hours'])), ('Phone', f'<a href="tel:+66{p["phone"].replace(" ","")[1:]}">{p["phone"]}</a>' if p['phone'] else ''), ('Walk', f'{p["m"]} m from BTS exit 1, about {mins(p["m"])} minute{"s" if mins(p["m"]) > 1 else ""}' if p['m'] else '')] + list(extra)
    return '<dl class="facts">' + ''.join(f'<div><dt>{a}</dt><dd>{c}</dd></div>' for a, c in r if c) + '</dl>'
MAPPED = {'rosdee', 'bang-chak-market'} | {s for _, s, _ in mapsvg.DOORS}
def biz(p):
    b = '../../'; s = p['status']
    if p['slug'] == '72-house': return house72(p, b)
    if p['slug'] == 'thaithong-73': return house73(p, b)
    col = {'Food': 'pink', 'Street food': 'pink', 'Café': 'cream', 'Stay': 'sky'}.get(p['type'], 'cream')
    if s == 'closed':
        alt = {'cheerio-piza': ('rosdee', 'phudit'), 'gelato-agency': ('asa-matcha', '72-house'), 'familymart': ()}[p['slug']]
        inst = ul([door(BY[a], b) for a in alt]) if alt else f'<ul class="ds"><li>{st("Corner")}<div><h3>7-Eleven {th(ESSENTIALS[0][2])}</h3><p>{ESSENTIALS[0][3]}</p></div><p class="h">{now(ESSENTIALS[0][5])}24 hours</p></li></ul>'
        return head(X(p['name']) + (' ' + th(p['th']) if p['th'] else ''), {'cheerio-piza': 'This shop has probably closed.'}.get(p['slug'], 'This shop has closed.'), 'cream', b, (('businesses/', 'Businesses'),)) + f'<section class="sec"><div class="in"><p class="lead" style="margin-top:0">{p["more"]}</p><p class="src">Last known address: {X(p["addr"].replace(" (last known)", ""))}. Checked in {CHECK} against {p["src"]}. If it is yours and it is open, <a href="{b}submit/">tell us</a> and we will put it back.</p></div></section>' + sec('Open instead', inst)
    near = sorted([q for q in PLACES if q is not p and q['status'] == 'ok' and q['m']], key=lambda q: abs(q['m'] - (p['m'] or 170)))[:3]
    g = f'<p style="margin-top:22px"><a class="btn" href="{X(p["url"])}">Find it on Google Maps</a></p>' if p['url'] else ''
    return head(X(p['name']) + (' ' + th(p['th']) if p['th'] else ''), X(p['what'][0].upper() + p['what'][1:]) + '.', col, b, (('businesses/', 'Businesses'),)) + f'<section class="sec"><div class="in cols"><div><p class="lead" style="margin-top:0">{p["more"]}</p>{g}<p class="src">Checked in {CHECK} against {p["src"]}. {p.get("note", "Hours change, so confirm before you go.")} Is this your place? <a href="{b}submit/">Send us a correction</a>.</p></div><div>{facts(p, [("Order", p.get("dish", "")), ("Price", p.get("price", ""))])}{mapsvg.north_map(b, p["slug"]) if p["slug"] in MAPPED else ""}</div></div></section>' + sec('Nearest doors', ul([door(q, b) for q in near]))
def house72(p, b):
    f = lambda lv, h, t, ph: f'<div class="flr"><div><p class="lv">{lv}</p><h3>{h}</h3><p style="margin-top:10px">{t}</p></div><div class="ph">{ph}</div></div>'
    P = lambda n, a, **k: pic(b, '72', n, a, **k)
    floors = ''.join([
     f('Roof', 'Rooftop', 'Open sky, string lights, a folding table for four and a charcoal grill.', P('roof', 'Rooftop with a folding table, string lights and tower blocks behind') + P('roof-bbq', 'Charcoal barbecue on the rooftop')),
     f('Floor 4', 'Penthouse', 'King bed, sofa bed, desk, private bathroom and a terrace at the back with stairs to the roof.', P('room4', 'Penthouse with a king bed and sofa corner') + P('terrace', 'Terrace behind the penthouse with steel stairs to the roof')),
     f('Floors 2 and 3', 'Two family rooms', 'One on each floor, the same layout: a queen bed, two singles, a desk, a small fridge, a seat by the street window and a private bathroom.', P('room3', 'Family room with three beds in a row and a window at the end') + P('room2-window', 'Sitting area by the street window of a family room') + P('room2', 'Family room looking back to the door') + P('bath', 'Bathroom with a rain shower')),
     f('Floor 1.5', 'Small room on the half-floor', 'Queen bed and a sofa bed. It has no window and uses the bathroom on the ground floor.', P('room1', 'Room on floor 1.5 with a desk, sofa bed and queen bed') + P('room1-bed', 'Queen bed in the room on floor 1.5')),
     f('Ground floor', 'Café and kitchen', 'The café in front, the kitchen and washing machine behind. Book the whole house and the café closes to the public while you stay.', P('cafe', 'Café with a long wooden table and counter') + P('kitchen', 'Kitchen with a microwave, air fryer and sink'))])
    return head('72 House &amp; Cafe', 'Ground-floor café with four guest rooms above: a penthouse, two family rooms and a small one. This is our own place.</p><p class="cta"><a class="btn" href="https://www.airbnb.com/h/72houseandcafe">Check dates on Airbnb</a> <span>Sleeps 12. Two nights minimum. Stairs only.</span>', 'sky', b, (('businesses/', 'Businesses'),)) + \
     f'<section class="sec"><div class="in big-gate">{gate("72", b, "72/cafe-door.webp", "Looking into the café at No. 72 from the front door", "Walk inside No. 72", "Real photos, 17 stops")}<p class="src">Drag to look around, tap a dot to walk. The photos are the owner’s own. It loads only when you tap, about 0.7 MB plus the photos.</p></div></section>' + \
     f'<section class="sec"><div class="in cols"><div><h2>The café</h2><p class="lead">Coffee, matcha drinks and bagels at a long wooden table, under a ceiling two storeys high. Free Wi-Fi. Cash only.</p><p class="src">Closed for the holidays on December 21 to 25, 2026 and December 31 to January 1, as shown on Google Maps. The café also closes when one group books the whole house, so call first if you are coming a long way.</p></div>{facts(p, [("Maps", "<a href=https://maps.google.com/?cid=4595746296937705468>Open in Google Maps</a>")])}</div></section>' + \
     f'<section class="sec"><div class="in cols"><div><h2>Staying here</h2><p class="lead">The whole house sleeps 12 in four bedrooms. Book it on Airbnb, where guests rate it 4.92 from 12 reviews.</p><p style="margin-top:20px"><a class="btn" href="https://www.airbnb.com/h/72houseandcafe">Check dates on Airbnb</a></p><p class="src">Rating read on December 23, 2026.</p></div><dl class="facts"><div><dt>Beds</dt><dd>10 beds, 4 bathrooms</dd></div><div><dt>Times</dt><dd>Check in from 15:00 by yourself, out by 12:00. Two nights minimum</dd></div><div><dt>Has</dt><dd>Fast Wi-Fi, washing machine, kitchen with a portable electric stove, one parking spot</dd></div><div><dt>Know first</dt><dd>Stairs only, no lift. No dryer, no oven. Not suitable for small children</dd></div></dl></div></section>' + \
     f'<section class="band cream"><div class="in cols" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))"><div><h2>Already booked?</h2><p class="lead">Take exit 1 and look for the white window grille, about three minutes in. You let yourself in from 15:00. For your arrival details, bags or a late landing, write in your Airbnb chat.</p><p style="margin-top:18px"><a class="btn lt" href="{b}getting-here/">Directions from the station</a></p><div class="sign show"><p lang="th">กรุณาไปส่งที่ <span class="nb">บ้านเลขที่ 72</span><br><span class="nb">ซอยสุขุมวิท 95/1</span></p><p class="en">Please take me to No. 72, Soi Sukhumvit 95/1.</p></div></div><div><h2>Coming with a toddler or grandparents?</h2><p class="lead">Think twice. There is no lift, and we do not recommend the house for small children. The fewest stairs are to the room on floor 1.5, which is half a floor up and shares the bathroom on the ground floor. Everything else is on floor 2 or higher.</p></div></div></section>' + \
     f'<section class="sec" id="rooms-72"><div class="in"><h2 style="margin-bottom:28px">Floor by floor</h2>{floors}<p class="src"><strong>Run by the people who make this guide.</strong></p></div></section>' + sec('Eat nearby', ul([door(BY[k], b) for k in ('rosdee', 'asa-matcha', 'phudit', 'bang-chak-market')]))
XP = (('g', 'G', 'living', 'Living and kitchen', 'With bathroom 1 and the washing machine at the back', 0), ('1-5', '1.5', 'loft', 'Loft lounge', 'Looks down over the living room', 2.7), ('2', '2', 'bed1', 'Bedroom 1', 'A queen and two singles, and bathroom 2', 5.7), ('3', '3', 'bed2', 'Bedrooms 2 and 3', 'A queen in each. No bathroom up here', 8.8), ('4', '4', 'top', 'Hang-out space', 'For later. Empty at first', 11.9))
def open73(b):
    """The house opens floor by floor. Layers are drawn from the walk model (metres * .0678 = share of the drawing's width). Without script or motion it shows open."""
    im = ''.join(f'<img src="{b}assets/73/floors/{f}.webp" alt="" width="1295" height="870" loading="lazy" style="--o:{m*.0678 + n*.136:.4f}" data-o="{m*.0678:.4f}">' for n, (f, _, _, _, _, m) in enumerate(XP))
    la = ''.join(f'<li style="--o:{m*.0678 + n*.136:.4f}"{"" if n else ' class="gr"'}><button type="button" data-tour="73" data-start="{s}"><span class="pl st">{l}</span><span><b>{t}</b><small>{d}</small></span></button></li>' for n, (_, l, s, t, d, m) in reversed(list(enumerate(XP))))
    return f'''<section class="xp" id="floors"><div class="xp-s"><div class="xp-h"><p><span class="tag">Design preview, not furnished yet</span></p><h2>Open the house, floor by floor</h2><p class="xp-t">Drawn from the measured floor plan. <span class="xp-m">Keep scrolling and it opens, top floor first. </span>Tap a floor to walk into it.</p></div><div class="xp-b"><div class="xp-i" role="img" aria-label="Cutaway drawing of the planned house with its five levels lifted apart: living room, dining and kitchen at the bottom, then the loft lounge, bedroom 1, bedrooms 2 and 3, and an open top floor">{im}</div><ol class="xp-l">{la}</ol></div></div></section>'''
def house73(p, b):
    P = lambda n, a: pic(b, '73', n, a, w=1280, h=800)
    f = lambda lv, h, t, ph: f'<div class="flr"><div><p class="lv">{lv}</p><h3>{h}</h3><p style="margin-top:10px">{t}</p></div>{"<div class=ph>"+ph+"</div>" if ph else ""}</div>'
    floors = ''.join([
     f('Ground floor', 'Living, dining and kitchen', 'The front half is open two storeys up. Behind it, under the loft: a table for four, the kitchen, and the first bathroom with the washing machine.', P('living', 'Drawing of the planned living room')),
     f('Floor 1.5', 'Loft lounge', 'A second sitting room that looks down over the first.', P('loftview', 'Drawing of the view from the loft to the street window')),
     f('Floor 2', 'Bedroom 1', 'A queen and two singles with a curtain between, and the second bathroom.', P('bed1', 'Drawing of planned bedroom 1')),
     f('Floor 3', 'Bedrooms 2 and 3', 'A queen in each. You reach the street-side room through the other one, and the bathroom is one floor down.', ''),
     f('Floor 4', 'Hang-out space, later', 'The top floor stays empty at first. The idea is floor cushions, a low table and fans.', '')])
    return head('Thaithong 73', 'A whole loft shophouse for groups, planned for 8 guests. This is our own place. It is not furnished yet and not open for booking.', 'pink', b, (('businesses/', 'Businesses'),)) + \
     f'<section class="sec"><div class="in big-gate"><p style="margin-bottom:14px"><span class="tag">Design preview, not real photos</span></p>{gate("73", b, "73/door.webp", "Computer drawing of the planned living room, two storeys high with a loft", "Walk the preview", "12 stops, drawn from the floor plan")}<p class="src">The rooms are drawn to the measured floor plan. Ceiling heights are our estimate, and the furniture and colours will change. Real photos will replace this when the house is ready.</p></div></section>' + open73(b) + \
     f'<section class="sec"><div class="in cols"><div><h2>What is planned</h2><p class="lead">Three bedrooms, two bathrooms and a living room two storeys high a few steps from our café at No. 72. Bare concrete, warm wood and mid-century shapes.</p></div><div>{facts(p, [("Sleeps", "8, in two queens on floor 3, and a queen and two singles on floor 2"), ("Bathrooms", "2, on the ground floor and floor 2. None on floor 3"), ("Width", "3.8 m"), ("Stairs", "Yes, and no lift")])}</div></div></section>' + \
     f'<section class="sec" id="rooms-73"><div class="in"><h2 style="margin-bottom:28px">The plan in pictures</h2>{floors}<p class="src">These pictures are drawings, not photos. The other rooms are in the walk above. <strong>Run by the people who make this guide.</strong></p></div></section>' + \
     f'<section class="band sky"><div class="in"><h2>Need a house for a group now?</h2><p class="lead">72 House &amp; Cafe, a few steps away, is open and sleeps 12.</p><p style="margin-top:20px"><a class="btn" href="{b}b/72-house/">See No. 72</a></p><p style="margin-top:20px">To hear when No. 73 opens, call us at No. 72 on 063 187 9655.</p></div></section>'
def e404(b): return head('No door at this number', 'The page has moved or never existed. The soi is still here.', 'sky', b).replace('</div></div>', chars.gecko() + '</div></div>', 1) + next_up(b, 'food/', 'stay/', 'map/', 'businesses/')

PAGES = {'': home, 'th/': thai, 'food/': food, 'street-food/': street_food, 'stay/': stay, 'essentials/': essentials, 'local-shops/': local_shops, 'things-to-do/': things, 'places-to-visit/': visit, 'getting-here/': getting, 'map/': map_, 'businesses/': businesses, 'guide/': guide, 'submit/': submit, 'blogs/': blogs}
for k in PT.POSTS: PAGES[f'blogs/{k}/'] = (lambda k=k: post(k))
for p in PLACES: PAGES[f'b/{p["slug"]}/'] = (lambda p=p: biz(p))

# ---------------------------------------------------------------- shell
def header(b, key):
    n = ''.join(f'<a href="{b}{k}"{" aria-current=page" if k == key else ""}>{t}</a>' for k, t in NAV)
    m = ''.join(f'<li><a href="{b}{k}">{t}</a></li>' for k, t in MENU)
    return f'<a class="skip" href="#main">Skip to the page</a><header class="top"><div class="in"><a class="logo" href="{b or "./"}"><span class="pl st">95/1</span>Bangchak guide</a><nav aria-label="Main">{n}</nav><details class="menu"><summary>Menu</summary><ul>{m}</ul></details></div></header>'
def footer(b):
    li = lambda ks: ''.join(f'<li><a href="{b}{k}">{t}</a></li>' for k, t in ks)
    return f'<footer class="ft"><div class="in"><div class="g"><div><h2 style="font-size:28px" lang="th">ซอยสุขุมวิท 95/1</h2><p style="margin-top:12px">A free guide to one soi, made by the people who run 72 House &amp; Cafe and Thaithong 73 on it. Other shops are not paying to be here.</p></div><ul>{li(MENU[2:9])}</ul><ul>{li(MENU[9:] + MENU[1:2])}</ul></div><p class="sm">Business details checked in {CHECK} against public listings. Something wrong? Call 72 House &amp; Cafe on 063 187 9655 and we will fix it. Street map data © OpenStreetMap contributors.</p></div></footer>'
def ld(key):
    d = LIVE.get(key, {}).get('ld')
    if key.startswith('blogs/') and key != 'blogs/':
        v = PT.POSTS[key.split('/')[1]]
        d = {'@context': 'https://schema.org', '@graph': [{'@type': 'BlogPosting', 'headline': v['title'], 'description': v['desc'], 'url': URL+key, 'datePublished': DATE, 'inLanguage': 'en', 'author': {'@type': 'Organization', 'name': 'Soi Sukhumvit 95/1 guide', 'url': URL}}, {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i+1, 'name': n, 'item': URL+u} for i, (n, u) in enumerate((('Home', ''), ('Blogs', 'blogs/'), (v['title'], key)))]}]}
    if not d: return ''
    d = json.loads(json.dumps(d))
    if key == '':
        for g in d['@graph']:
            for q in g.get('mainEntity', []):
                if 'Suvarnabhumi' in q['name']: q['acceptedAnswer']['text'] = q['acceptedAnswer']['text'].replace('About 15 km.', 'About 15 km in a straight line, more by road.')
                if 'market' in q['name']: q['acceptedAnswer']['text'] = "Yes. Bang Chak Market is by Soi 95, two or three minutes on foot from BTS exit 1."
    if key == 'b/rosdee/': d['@graph'][0]['description'] = BY['rosdee']['what']
    if key.startswith('b/'):
        p = BY[key.split('/')[1]]
        if p['status'] in ('closed', 'unsure', 'soon'): d['@graph'] = [g for g in d['@graph'] if g['@type'] == 'BreadcrumbList']
        else:
            for g in d['@graph']:
                if 'address' in g:
                    g['address']['streetAddress'] = p['addr'].split(', inside')[0]
                    if p['slug'] == 'ministry-of-roasters': g['address']['addressLocality'] = 'Bang Chak, Phra Khanong'
    return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'
def meta(key):
    if key == 'th/': return 'ซอยสุขุมวิท 95/1 กินอะไร พักที่ไหน ใกล้บีทีเอสบางจาก', 'ไกด์ซอยสุขุมวิท 95/1 ข้างบีทีเอสบางจาก เวลาเปิด-ปิดร้านอาหารและคาเฟ่ ที่พักในซอย และทางเดินจากสถานี'
    if key.startswith('blogs/') and key != 'blogs/': v = PT.POSTS[key.split('/')[1]]; return v['title'] + ' | Soi Sukhumvit 95/1 guide', v['desc']
    return LIVE[key]['title'], DESC.get(key, LIVE[key]['desc'])
def write(path, s):
    f = os.path.join(OUT, path); os.makedirs(os.path.dirname(f) or '.', exist_ok=True); open(f, 'w', encoding='utf-8').write(s)
def page(key, body, noindex=False, b=None):
    b = '../' * key.count('/') if b is None else b
    t, d = meta(key) if key in PAGES else ('Page not found: Soi Sukhumvit 95/1 guide', 'This page does not exist.')
    alt = f'<link rel="alternate" hreflang="en" href="{URL}"><link rel="alternate" hreflang="th" href="{URL}th/"><link rel="alternate" hreflang="x-default" href="{URL}">' if key in ('', 'th/') else ''
    hd = f'<link rel="canonical" href="{URL}{key}">{alt}' if not noindex else '<meta name="robots" content="noindex">'
    pre = f'<link rel="preload" as="image" href="{b}assets/72/street.webp"><link rel="preload" as="font" type="font/woff2" crossorigin href="{b}assets/fonts/mitr-500-thai.woff2">' if key == '' else ''
    return f'''<!DOCTYPE html>
<html lang="{"th" if key == "th/" else "en"}" data-base="{b}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{X(t)}</title>
<meta name="description" content="{X(d)}">
{hd}
<meta property="og:type" content="website"><meta property="og:title" content="{X(t)}"><meta property="og:description" content="{X(d)}"><meta property="og:url" content="{URL}{key}"><meta property="og:site_name" content="Bangchak — a guide to Soi Sukhumvit 95/1"><meta property="og:image" content="{URL}assets/og.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#14508c"><link rel="icon" href="{b}assets/icon.svg" type="image/svg+xml">
{pre}<link rel="preload" as="font" type="font/woff2" crossorigin href="{b}assets/fonts/mitr-500-latin.woff2">
<link rel="stylesheet" href="{b}assets/site.css">
{ld(key)}
</head>
<body>
{header(b, key)}
<main id="main">{body}</main>
{footer(b)}
<script src="{b}assets/js/site.js" defer></script>
</body>
</html>
'''
if __name__ == '__main__':
    css = open(os.path.join(HERE, 'fonts.css')).read()
    open(os.path.join(HERE, 'fonts.css'), 'w').write(css)
    write('assets/site.css', css + '\n' + open(os.path.join(HERE, 'site.css')).read())
    write('assets/icon.svg', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="10" fill="#14508c"/><rect x="5" y="5" width="54" height="54" rx="6" fill="none" stroke="#fff" stroke-width="2.5"/><text x="32" y="43" font-family="Arial Narrow,Arial,sans-serif" font-weight="700" font-size="30" text-anchor="middle" fill="#fff">95</text></svg>')
    for k, fn in PAGES.items(): write(k + 'index.html', page(k, fn()))
    R = '/bangchak/'
    write('404.html', page('404', e404(R), True, R))
    pr = lambda k: '1.0' if k == '' else '0.6' if k.startswith('b/') else '0.8'
    keys = [k for k in PAGES if not (k.startswith('b/') and BY[k.split('/')[1]]['status'] == 'closed')]
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{URL}{k}</loc><lastmod>{DATE}</lastmod><priority>{pr(k)}</priority></url>\n' for k in keys) + '</urlset>\n')
    print(len(PAGES), 'pages')
