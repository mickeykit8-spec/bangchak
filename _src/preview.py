"""Bundles every page into one private preview page. python3 _src/preview.py OUTDIR"""
import os, re, shutil, sys, json
import build as B
O = sys.argv[1]; R = os.path.dirname(B.HERE)
shutil.rmtree(O, ignore_errors=True); os.makedirs(O + '/assets/js')
for d in ('72', '73', 'fonts'): shutil.copytree(f'{R}/assets/{d}', f'{O}/assets/{d}')
for f in ('three-0.160.0.min.js', 'three-LICENSE.txt', 'tour-core.js', 'tour-72.js', 'tour-73.js'): shutil.copy(f'{R}/assets/js/{f}', f'{O}/assets/js/')
shutil.copy(f'{R}/assets/tour.css', f'{O}/assets/')
rid = lambda k: k.strip('/').replace('/', '-') or 'home'
KEYS = set(B.PAGES)
def fix(h, key):
    depth = '../' * key.count('/')
    h = h.replace('="' + depth + 'assets/', '="assets/') if depth else h
    def lk(m):
        u = m[1]
        if re.match(r'(https?:|tel:|sms:|mailto:|assets/)', u): return m[0]
        if u.startswith('#'): return f'href="#{rid(key)}~{u[1:]}"'
        p = u[len(depth):] if depth and u.startswith(depth) else u
        p, _, a = p.partition('#'); p = '' if p in ('./', '') else p
        assert p in KEYS, (key, u)
        return f'href="#{rid(p)}{"~"+a if a else ""}"'
    return re.sub(r'href="([^"]*)"', lk, h)
pages = ''.join(f'<div data-page="{rid(k)}" {"lang=th " if k == "th/" else ""}data-title="{B.X(B.meta(k)[0] if k in B.PAGES else "Page not found")}"{"" if k == "" else " hidden"}>{fix(fn(), k)}</div>' for k, fn in list(B.PAGES.items()) + [('404/', lambda: B.e404('../'))])
css = open(B.HERE + '/fonts.css').read().replace('url(fonts/', 'url(assets/fonts/') + open(B.HERE + '/site.css').read()
js = open(f'{R}/assets/js/site.js').read()
route = '''(function(){function go(){var h=decodeURIComponent(location.hash.slice(1)),p=h.split('~'),n=document.querySelector('[data-page="'+(p[0]||'home')+'"]')||document.querySelector('[data-page="home"]');document.querySelectorAll('[data-page]').forEach(function(d){d.hidden=d!==n});document.title=n.dataset.title;document.querySelectorAll('.top nav a').forEach(function(a){a.getAttribute('href')==='#'+(p[0]||'home')?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current')});document.querySelectorAll('.menu').forEach(function(m){m.open=false});var t=p[1]&&n.querySelector('#'+CSS.escape(p[1]));if(t)t.scrollIntoView();else scrollTo(0,0);dispatchEvent(new Event('resize'))}
document.addEventListener('click',function(e){var a=e.target.closest('a[href^="#"]');if(!a||a.classList.contains('skip'))return;if(a.getAttribute('href')===location.hash){e.preventDefault();go()}});addEventListener('hashchange',go);go()})();'''
bar = '<p class="pv">Private preview 2. The live guide has not changed. New here: <a href="#b-thaithong-73~floors">No. 73 opens floor by floor</a>, and four soi characters: <a href="#home">cat</a>, <a href="#food~need">duck</a>, <a href="#getting-here">dog</a>, <a href="#404">gecko</a></p>'
css += '.pv{margin:0;padding:9px var(--pad);background:var(--ink);color:#fff;font-size:15.5px;max-width:none}.pv a{color:#fff;display:inline-block;padding-block:4px}'
T = 'Bangchak guide, preview 2'
HOT = '<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener(\'DOMContentLoaded\',r)).then(()=>document.querySelectorAll(\'input,textarea,select\').forEach(e=>{was[e.id]=v(e)}));let n=0;for(const x of[\'keydown\',\'pointerdown\'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener(\'input\',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b){e.value=b;for(const x of[\'input\',\'change\'])e.dispatchEvent(new Event(x,{bubbles:true}))}})})</script>'
html = f'''<!DOCTYPE html>
<html lang="en" data-base="">
<head>
<meta charset="utf-8">
<title>{T}</title>
<meta name="claude:search" content="Private preview of a redesigned neighbourhood guide to one Bangkok lane, Soi Sukhumvit 95/1 by BTS Bang Chak. Street-sign look, a map that walks with you as you scroll, opening hours, two houses you can walk through in 3D, one that opens floor by floor, and a small cast of drawn soi characters.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>{css}</style>
</head>
<body>
{bar}{fix(B.header('', ''), '')}
<main id="main">{pages}</main>
{fix(B.footer(''), '')}
<script>{route}</script>
<script>{js}</script>
{HOT}
</body>
</html>'''
html = html.replace('href="#home~main"', 'href="#main"')
ids = re.findall(r' id="([^"]+)"', html); dup = {i for i in ids if ids.count(i) > 1}
print('dup ids', dup, len(html)//1024, 'KB'); open(O + '/index.html', 'w').write(html)
