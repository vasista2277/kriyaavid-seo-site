#!/usr/bin/env python3
"""KRIYAAVID award-level website builder v2.
Top-50 UI/UX principles applied: Apple cinematic hero + huge type, Stripe gradient
meshes + product storytelling, Linear dark precision + micro-interactions, Airbnb
warm photography + trust, Nike bold editorial, Notion clarity, Duolingo/Khan
education warmth. Navy/burgundy/gold, exact crest, Std 3-12, keywords kept in metadata/schema/llms only — never shown as visible lists. Gmail lead forms.
"""
import os, re, json, html, base64, io, shutil, hashlib
from PIL import Image
ROOT=os.path.expanduser('~/workspace/kriyaavid/website')
SRC=os.path.expanduser('~/workspace/kriyaavid')
BASE='https://vasista2277.github.io/kriyaavid-seo-site'
# Bump ONLY when page content actually changes: feeds sitemap <lastmod> + WebPage dateModified.
# Google ignores <priority>/<changefreq>, so neither is emitted; an accurate lastmod is the useful signal.
SITE_UPDATED='2026-12-22'  # AI-include batch 2026-12-22: every canonical page head/answer genuinely changed
# Per-page lastmod: default is the last date ALL pages genuinely changed (2026-12-21 merge batch).
# Future rounds: add ONLY changed slugs here; never bump SITE_UPDATED to fake freshness.
PAGE_LASTMOD={'':'2026-12-22','locations/':'2026-12-22','locations/bengaluru/':'2026-12-22','composite-skill-lab/':'2026-12-22','iot-lab-for-schools/':'2026-12-22','atl-tinkering-lab/':'2026-12-22','best-composite-skill-lab-provider-bengaluru/':'2026-12-22','composite-skill-lab-cost/':'2026-12-22','free-skill-lab-demo/':'2026-12-22','cbse-composite-skill-lab-requirements/':'2026-12-22','robotics-lab-for-schools/':'2026-12-22','kaushal-bodh/':'2026-12-22','ai-ct-lab/':'2026-12-22','school-situations/':'2026-12-22','electronics-lab-for-schools/':'2026-12-22','ai-lab-for-schools/':'2026-12-22','composite-skill-lab-karnataka/':'2026-12-22','stem-lab-for-schools/':'2026-12-22','innovation-lab-for-schools/':'2026-12-22','skill-lab-setup-for-schools/':'2026-12-22','lab-that-actually-runs/':'2026-12-22','locked-school-lab/':'2026-12-22'}
PAGE_LASTMOD.update({'composite-skill-lab-tamil-nadu/':'2026-12-22','composite-skill-lab-chennai/':'2026-12-22','composite-skill-lab-telangana/':'2026-12-22','composite-skill-lab-hyderabad/':'2026-12-22','composite-skill-lab-kerala/':'2026-12-22','composite-skill-lab-delhi-ncr/':'2026-12-22','locations/':'2026-12-22'})
PAGE_LASTMOD.update({'best-composite-skill-lab-provider-bengaluru/':'2026-12-31','cbse-composite-skill-lab-requirements/':'2026-12-31','composite-skill-lab-cost/':'2026-12-31'})
PAGE_LASTMOD.update({'ai-ct-lab/':'2026-12-22','ai-lab-for-schools/':'2026-12-22','atl-vs-composite-skill-lab/':'2026-12-22','best-composite-skill-lab-provider-bengaluru/':'2026-12-22','cbse-composite-skill-lab-requirements/':'2026-12-22','cbse-skill-lab-deadline-2027/':'2026-12-22','coding-curriculum-for-schools/':'2026-12-22','composite-skill-lab-cost/':'2026-12-22','composite-skill-lab-equipment-list/':'2026-12-22','composite-skill-lab-vendor-checklist/':'2026-12-22','composite-skill-lab/':'2026-12-22','electronics-lab-for-schools/':'2026-12-22','how-to-choose-stem-lab-partner/':'2026-12-22','innovation-lab-for-schools/':'2026-12-22','inspection-ready-skill-lab/':'2026-12-22','kaushal-bodh/':'2026-12-22','lab-that-actually-runs/':'2026-12-22','locations/':'2026-12-22','locations/bengaluru/':'2026-12-22','locked-school-lab/':'2026-12-22','robotics-lab-for-schools/':'2026-12-22','school-lab-utilisation-timetable/':'2026-12-22','skill-lab-setup-for-schools/':'2026-12-22','stem-lab-for-schools/':'2026-12-22','stem-teacher-training/':'2026-12-22','atl-tinkering-lab/':'2026-12-22','composite-skill-lab-karnataka/':'2026-12-22'})
PAGE_LASTMOD.update({'cbse-skill-lab-deadline-2027/':'2026-12-29','composite-skill-lab-equipment-list/':'2026-12-29'})  # Dec29 approved FAQ+safety
PAGE_LASTMOD.update({'cbse-skill-lab-deadline-2027/':'2027-01-01'})  # Jan1 boss-approved circular section
PAGE_LASTMOD.update({'composite-skill-lab-equipment-list/':'2027-01-01'})  # Jan1 boss-approved Kaushal/CT-AI equipment section
PAGE_LASTMOD.update({'cbse-skill-lab-deadline-2027/':'2027-01-02'})  # Jan2 boss-approved sources section
os.makedirs(ROOT+'/assets',exist_ok=True)
# og:image / crest / manifest icon are REAL files in assets/ (not only base64 inline);
# build fails loudly if they are missing so the 404 layer cannot silently return.
for _bin in ('kriyaavid-cover.jpg','kriyaavid-crest.png'):
    _bp=f'{ROOT}/assets/{_bin}'
    assert os.path.exists(_bp) and os.path.getsize(_bp)>10000, 'missing binary asset '+_bp

# ---------- optimized embedded images (GitHub connector is text-only) ----------
PHOTOS=['01-robotics-students-project.jpg','02-teacher-children-electronics.jpg','03-children-robotics-together.jpg',
'04-student-robot-proud.jpg','05-teen-robotics-workshop.jpg','06-teacher-students-robotics-table.jpg',
'07-teens-robotics-teamwork.jpg','08-girl-robot-project.jpg','10-students-laptops-teacher.jpg',
'12-3d-printer-workshop.jpg','15-science-students-lab.jpg','16-science-girl-experiment.jpg',
'new-hero-composite-lab.jpg','new-student-presentation.jpg','new-ai-robotics-coding.jpg','new-fabbay-3d-printing.jpg',
'17-drone-flight-blue-sky.jpg','18-student-microscope-lab.jpg','19-solar-panels-closeup.jpg','20-teacher-training-workshop.jpg','21-student-soldering-circuit.jpg','22-breadboard-wires-closeup.jpg','23-girls-coding-laptop.jpg','24-teacher-guiding-coding.jpg','25-3d-printing-precision.jpg','26-hydroponics-greenhouse-india.jpg','27-greenhouse-plant-check.jpg','28-solar-system-project-home.jpg','29-students-presenting-science.jpg','30-children-science-class.jpg']
def data_uri(path,w,q=66):
    im=Image.open(path).convert('RGB')
    if im.height>im.width*1.2:  # portrait source, landscape slots: centre-crop to 3:2
        th=int(im.width*2/3); y=(im.height-th)//2; im=im.crop((0,y,im.width,y+th))
    if im.width>w: im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6)
    return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
IMGS={}
for f in PHOTOS:
    fp=f'{ROOT}/assets/{f}'
    assert os.path.exists(fp), 'missing photo '+fp
    IMGS[f]=data_uri(fp,640,60)
crest_im=Image.open(f'{ROOT}/assets/kriyaavid-crest.png').convert('RGBA').resize((144,144),Image.LANCZOS)
# Real text-format crest/cover files so og/logo/manifest URLs resolve live (connector is text-only)
# Perf 2026-12-26: crest displays at 52px (header) / 180px (apple-touch); 192px is >3.5x display
# size and above Google's 112px logo minimum, so 512px was pure per-page weight. Same crest, no redesign.
open(f'{ROOT}/assets/kriyaavid-crest.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" width="192" height="192" viewBox="0 0 192 192"><image width="192" height="192" href="'+data_uri(f'{ROOT}/assets/kriyaavid-crest.png',192,85)+'"/></svg>')
open(f'{ROOT}/assets/kriyaavid-cover.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675"><image width="1200" height="675" preserveAspectRatio="xMidYMid slice" href="'+data_uri(f'{ROOT}/assets/kriyaavid-cover.jpg',1200,72)+'"/></svg>')
# Crawlable photo files (Google P0 2026-12-21): text SVG wrappers embedding the raster,
# because the GitHub connector is text-only and binary .jpg/.png cannot be pushed through it.
# Real URLs Google Images/Lens can crawl; boss drag-upload of binaries remains the raster upgrade.
os.makedirs(ROOT+'/assets/photos',exist_ok=True)
def photo_url(fname): return 'assets/photos/'+fname.rsplit('.',1)[0]+'.svg'
def og_url(fname): return 'assets/photos/'+fname.rsplit('.',1)[0]+'-og.svg'  # 1200x675 Discover/social size
for _f in PHOTOS:
    # Perf 2026-12-26: display slots are 560px (hero) / 640px (body) desktop, 100vw mobile;
    # 800px q68 covers ~2x mobile + 1.25x desktop. OG wrapper below stays 1200px for social/Discover.
    open(ROOT+'/'+photo_url(_f),'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="800" height="533" viewBox="0 0 800 533"><title>KRIYAAVID composite skill lab Std 3-12 illustrative photo</title><image width="800" height="533" preserveAspectRatio="xMidYMid slice" href="'+data_uri(f'{ROOT}/assets/{_f}',800,68)+'"/></svg>')
    open(ROOT+'/'+og_url(_f),'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675"><title>KRIYAAVID composite skill lab Std 3-12 illustrative photo</title><image width="1200" height="675" preserveAspectRatio="xMidYMid slice" href="'+data_uri(f'{ROOT}/assets/{_f}',1200,72)+'"/></svg>')
b=io.BytesIO(); crest_im.save(b,'WEBP',quality=85,method=6)
IMGS['kriyaavid-crest.png']='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
# Per-page image bundles (2026-12-18 speed): each page ships only the images it shows,
# instead of all 31 on every page. Swap is IO-gated for lazy imgs; eager (crest/hero) swap at once.
SWAP_JS=(";(function(){function sw(el){var s=window.KV_IMGS[el.getAttribute('data-img')];if(s){if(el.tagName==='IMG')el.src=s;else el.style.backgroundImage='url('+s+')';}}"
"function go(){var io=('IntersectionObserver' in window)?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){sw(e.target);io.unobserve(e.target)}})},{rootMargin:'400px'}):null;"
"document.querySelectorAll('[data-img]').forEach(function(el){if(io&&el.loading==='lazy')io.observe(el);else sw(el)});"
"var f=document.querySelector('link[rel=icon]');if(f&&window.KV_IMGS['kriyaavid-crest.png'])f.href=window.KV_IMGS['kriyaavid-crest.png'];}"
"if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();})();\n")
def img_bundle(slug,needed):
    name=(slug.strip('/').replace('/','-') or 'home')+'.js'
    subset={k:IMGS[k] for k in sorted(needed)}
    assert len(subset)==len(needed), (slug,needed)
    content='window.KV_IMGS='+json.dumps(subset,separators=(',',':'))+SWAP_JS
    os.makedirs(ROOT+'/assets/img',exist_ok=True)
    open(ROOT+'/assets/img/'+name,'w',encoding='utf-8').write(content)
    return name,hashlib.sha256(content.encode()).hexdigest()[:10]
print('images total KB',sum(len(v) for v in IMGS.values())//1024,'per-page bundles in assets/img/')
# Real pixel dimensions for width/height attrs (aspect-ratio => no layout shift). Read from the
# actual files so the attrs can never drift from the images. NOTE: image files are not yet in the
# GitHub repo (connector is text-only) so their URLs 404 live and images render via images.js
# data URIs; do NOT add an image sitemap until assets/*.jpg|png are uploaded as real files.
_DIMS={}
def img_attrs(fname):
    if fname not in _DIMS:
        try:
            with Image.open(f'{ROOT}/assets/{fname}') as im: _DIMS[fname]=im.size
        except Exception: _DIMS[fname]=None
    d=_DIMS[fname]
    if not d: return ''
    w,h=d
    if h>w*1.2: h=int(w*2/3)
    if w>640: h=int(h*640/w); w=640
    return f' width="{w}" height="{h}"'

CSS=r"""
:root{--navy:#071633;--navy2:#0b1e3f;--burg:#5b1020;--burg2:#7a1020;--gold:#c9972f;--gold2:#f3c96b;--cream:#fffaf0;--paper:#fffdf7;--ink:#16233f;--mut:#5a6478;--line:#e8dcc0;--r:22px;--shadow:0 24px 60px -18px rgba(7,22,51,.28)}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-size:1rem;font-family:-apple-system,'Segoe UI',Inter,Roboto,'Helvetica Neue',Arial,sans-serif;color:var(--ink);background:var(--paper);line-height:1.65;-webkit-font-smoothing:antialiased;overflow-x:hidden}
::selection{background:var(--gold);color:var(--navy)}a{color:var(--burg2)}img{max-width:100%}
.skip{position:absolute;left:-999px;top:0;background:var(--gold);color:var(--navy);padding:10px 18px;z-index:99;font-weight:700}.skip:focus{left:12px;top:12px}
:focus-visible{outline:3px solid var(--burg2);outline-offset:2px;box-shadow:0 0 0 6px var(--gold2);border-radius:6px}html{scroll-padding-top:96px}
h1,h2,.display{font-family:Georgia,'Playfair Display','Times New Roman',serif;font-weight:700;letter-spacing:-.015em}
h2{font-size:3.2rem;line-height:1.06;color:var(--navy);margin:.25em 0 .45em}
h3{color:var(--navy);line-height:1.25}.lead{font-size:1.22rem;color:#39445c;max-width:760px}
.kicker{letter-spacing:.24em;text-transform:uppercase;color:var(--burg2);font-weight:800;font-size:.8rem;display:flex;align-items:center;gap:12px}
.kicker:before{content:"";width:38px;height:2px;background:var(--gold)}
.dark .kicker,.hero .kicker{color:var(--gold2)}
/* nav — Linear/Stripe glass */
header{position:fixed;inset:0 0 auto 0;z-index:50;display:flex;align-items:center;gap:14px;padding:12px 4vw;background:rgba(7,22,51,.96);border-bottom:1px solid rgba(243,201,107,.25);transition:background .3s}
header.scrolled{padding:7px 4vw;background:rgba(7,22,51,.94)}
header .crest{width:52px;height:52px;border-radius:50%;background:#fff;object-fit:cover;border:2px solid var(--gold);flex:none}
.brand{color:var(--cream);text-decoration:none;font-size:1.28rem;letter-spacing:.14em;font-weight:800;line-height:1.05}
.brand small{display:block;font-size:.68rem;letter-spacing:.34em;color:var(--gold2);font-weight:700}
#main-nav{margin-left:auto;display:flex;gap:4px;align-items:center}
#main-nav a{display:inline-flex;align-items:center;min-height:44px;white-space:nowrap;color:#e9e2cf;text-decoration:none;font-weight:600;font-size:.93rem;padding:9px 13px;border-radius:999px;transition:background-color .25s,color .25s}
#main-nav a:hover{background:rgba(243,201,107,.16);color:var(--gold2)}
#main-nav a.cta{background:linear-gradient(135deg,var(--gold2),var(--gold));color:var(--navy);font-weight:800;box-shadow:0 8px 24px -8px rgba(201,151,47,.8)}
.burger{display:none;margin-left:auto;background:none;border:1px solid rgba(243,201,107,.5);color:var(--gold2);border-radius:10px;padding:9px 14px;font-size:1.05rem;cursor:pointer}
/* hero — Apple cinematic + Stripe mesh */
.hero{position:relative;color:var(--cream);padding:168px 4vw 90px;overflow:hidden;background:radial-gradient(900px 520px at 88% -10%,rgba(201,151,47,.42),transparent 60%),radial-gradient(800px 600px at -10% 110%,rgba(122,16,32,.85),transparent 62%),linear-gradient(125deg,#050f27 0%,var(--navy2) 48%,var(--burg) 115%)}
.hero:before{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(243,201,107,.055) 1px,transparent 1px),linear-gradient(90deg,rgba(243,201,107,.055) 1px,transparent 1px);background-size:64px 64px;mask-image:radial-gradient(80% 70% at 50% 30%,#000,transparent)}
.hero .wrap{position:relative;display:grid;grid-template-columns:1.12fr .88fr;gap:56px;align-items:center;max-width:1280px;margin:auto}
.hero h1{font-size:5rem;line-height:.99;margin:.28em 0 .32em}
.hero h1 em{font-style:italic;color:var(--gold2)}@supports((-webkit-background-clip:text) or (background-clip:text)){.hero h1 em{background:linear-gradient(92deg,var(--gold2),#fff0c4 55%,var(--gold));-webkit-background-clip:text;background-clip:text;color:transparent}}
.hero p{font-size:1.26rem;color:#e7dfca;max-width:640px}
.hero-photo{position:relative;border-radius:28px;overflow:hidden;box-shadow:var(--shadow);border:1px solid rgba(243,201,107,.45);transform:rotate(1.6deg)}
.hero-photo img{width:100%;height:520px;object-fit:cover;display:block}
.hero-photo figcaption{position:absolute;left:14px;bottom:14px;background:rgba(7,22,51,.86);color:var(--cream);padding:10px 16px;border-radius:14px;font-size:.86rem;}
.hero-photo figcaption b{color:var(--gold2)}
.badge-row{display:flex;gap:10px;flex-wrap:wrap;margin-top:26px}
.pill{display:inline-flex;align-items:center;gap:7px;border:1px solid rgba(243,201,107,.55);color:#f6ead0;border-radius:999px;padding:7px 15px;font-size:.85rem;font-weight:600;background:rgba(255,250,240,.06)}
.pill:before{content:"◆";color:var(--gold2);font-size:.6rem}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;background:linear-gradient(135deg,var(--gold2),var(--gold));color:var(--navy)!important;padding:16px 30px;border-radius:999px;font-weight:800;text-decoration:none;margin:10px 12px 10px 0;box-shadow:0 16px 36px -12px rgba(201,151,47,.85);transition:transform .25s;border:0;cursor:pointer;font-size:1rem}
.btn:hover{transform:translateY(-3px);box-shadow:0 24px 44px -12px rgba(201,151,47,.95)}
.btn.alt{background:transparent;color:var(--gold2)!important;border:2px solid rgba(243,201,107,.75);box-shadow:none}
.btn.dark-btn{background:linear-gradient(135deg,var(--burg2),var(--burg));color:var(--cream)!important}
/* discipline marquee */
.marquee{background:var(--navy);color:#d9cfb2;overflow:hidden;padding:15px 0;border-block:1px solid rgba(243,201,107,.35)}
.marquee .track{display:flex;gap:0;width:max-content;animation:scroll 46s linear infinite}
.marquee:hover .track,.marquee:focus-within .track{animation-play-state:paused}.marquee span{padding:0 26px;white-space:nowrap;font-weight:700;letter-spacing:.06em;font-size:.92rem;text-transform:uppercase}
.marquee b{color:var(--gold2)}
@keyframes scroll{to{transform:translateX(-50%)}}
main{max-width:1280px;margin:auto;padding:10px 4vw 30px}
section{padding:76px 0}
.split{display:grid;grid-template-columns:1fr 1fr;gap:60px;align-items:center}
figure{margin:0}figure img{width:100%;height:430px;object-fit:cover;border-radius:26px;box-shadow:var(--shadow)}
figcaption{font-size:.85rem;color:var(--mut);padding:10px 4px}
.gallery{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:34px}
.gallery figure{background:#fff;border:1px solid var(--line);border-radius:26px;overflow:hidden;box-shadow:0 14px 40px -22px rgba(7,22,51,.35)}
.gallery figure img{height:290px;border-radius:0;box-shadow:none;transition:transform .6s cubic-bezier(.2,.8,.2,1)}
.gallery figure:hover img{transform:scale(1.045)}
.gallery figcaption{padding:18px 20px 20px;font-size:.94rem;line-height:1.55}
.gallery figcaption b{display:block;color:var(--navy);font-size:1.05rem;margin-bottom:4px}
.gallery .wide{grid-column:span 2}.gallery .wide img{height:290px}
@media(max-width:980px){.gallery{grid-template-columns:1fr 1fr}.gallery .wide{grid-column:span 2}}
@media(max-width:620px){.gallery{grid-template-columns:1fr}.gallery .wide{grid-column:span 1}.gallery figure img{height:250px}}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(275px,100%),1fr));gap:22px;margin-top:34px}
.card{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:30px;box-shadow:0 10px 34px -16px rgba(7,22,51,.18);transition:transform .35s cubic-bezier(.2,.8,.2,1),box-shadow .35s;position:relative;overflow:hidden}
.card:before{content:"";position:absolute;inset:0 0 auto;height:5px;background:linear-gradient(90deg,var(--gold),var(--burg2))}
.card:hover{transform:translateY(-8px);box-shadow:var(--shadow)}
.card .num{font-family:Georgia,serif;font-size:2rem;color:#8a6420;line-height:1}
.card h2,.card h3{font-size:1.28rem;font-family:inherit;letter-spacing:0;margin:.5em 0 .4em}.card p{color:#46516a;margin:.3em 0}
.card a{font-weight:800;text-decoration:underline;text-underline-offset:3px}.card a:hover{text-decoration:underline}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:18px;margin-top:36px}
.stat{background:linear-gradient(150deg,var(--navy2),var(--burg));color:var(--cream);border-radius:var(--r);padding:32px 24px;text-align:center;box-shadow:var(--shadow)}
.stat b{font-family:Georgia,serif;font-size:2.7rem;color:var(--gold2);display:block;line-height:1.05}
.dark{background:radial-gradient(700px 420px at 100% 0,rgba(201,151,47,.35),transparent 60%),linear-gradient(130deg,var(--navy),var(--burg));color:var(--cream);border-radius:32px;padding:64px 5vw;margin:30px 0;box-shadow:var(--shadow)}
.dark h2{color:var(--cream)}.dark p{color:#e7dfca}.dark a{color:var(--gold2)}
/* grade tabs */
.tabs{display:flex;gap:10px;flex-wrap:wrap;margin:30px 0 0}
.tabs button{border:2px solid var(--line);background:#fff;color:var(--navy);padding:13px 24px;border-radius:999px;font-weight:800;cursor:pointer;font-size:.98rem;transition:background-color .25s,color .25s}
.tabs button[aria-selected=true]{background:var(--navy);color:var(--gold2);border-color:var(--navy)}
.tabpanel{background:#fff;border:1px solid var(--line);border-radius:26px;padding:40px;margin-top:20px;box-shadow:0 14px 40px -20px rgba(7,22,51,.25)}
.tabpanel[hidden]{display:none}
/* loop steps */
.loop{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(210px,100%),1fr));gap:18px;margin-top:36px;counter-reset:step}
.step{background:var(--cream);border:1px dashed var(--gold);border-radius:var(--r);padding:28px}
.step b{display:block;font-family:Georgia,serif;font-size:1.25rem;color:var(--burg2);margin-bottom:6px}
details{border-bottom:1px solid var(--line);padding:6px 4px}summary{font-weight:800;cursor:pointer;color:var(--navy);font-size:1.05rem;min-height:48px;display:flex;align-items:center}
details p{color:#46516a}
/* form — Airbnb trust + Stripe clarity */
.form-card{background:#fff;border:1px solid var(--line);border-radius:28px;padding:44px;box-shadow:var(--shadow)}
label{font-weight:700;color:var(--navy);display:block;margin-top:16px}
input,textarea,select{width:100%;padding:15px 17px;margin-top:7px;border:1.5px solid #8a7a52;border-radius:14px;font:inherit;background:var(--paper);transition:border .2s,box-shadow .2s}
input:focus,textarea:focus,select:focus{border-color:#77683f;box-shadow:0 0 0 4px rgba(201,151,47,.35);outline:2px solid var(--burg2);outline-offset:1px}
.f2{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.game{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:30px;box-shadow:0 10px 30px -16px rgba(7,22,51,.2)}
.game button{background:var(--cream);border:2px solid var(--gold);color:var(--navy);padding:11px 20px;border-radius:999px;font-weight:800;cursor:pointer;margin:5px 6px 5px 0;transition:background-color .2s,color .2s}
.game button:hover{background:var(--gold2)}
/* reveal motion */
.reveal{opacity:1;transform:none}img[data-img]{background:linear-gradient(135deg,#0b1e3f,#5b1020)}
.reveal.in{opacity:1;transform:none}
footer{background:linear-gradient(130deg,#050f27,var(--burg));color:#e7dfca;padding:70px 4vw 110px;margin-top:40px}
footer a{color:var(--gold2);text-decoration:none;overflow-wrap:anywhere}footer p{overflow-wrap:anywhere}footer a:hover{text-decoration:underline}
footer h3{color:var(--gold2);letter-spacing:.08em}
.cols{display:grid;grid-template-columns:1.4fr 1fr 1fr 1.2fr;gap:36px;max-width:1280px;margin:auto}
footer .fine{max-width:1280px;margin:44px auto 0;border-top:1px solid rgba(243,201,107,.3);padding-top:22px;font-size:.86rem;color:#cbbfa3}
.sticky-cta{position:fixed;left:14px;right:14px;bottom:calc(14px + env(safe-area-inset-bottom));z-index:49;display:none;gap:10px}
.sticky-cta a{flex:1;text-align:center;padding:16px;border-radius:16px;font-weight:800;text-decoration:none;box-shadow:0 8px 24px -8px rgba(7,22,51,.35)}
.sticky-cta .a{background:linear-gradient(135deg,var(--gold2),var(--gold));color:var(--navy)}
.sticky-cta .b{background:var(--navy);color:var(--gold2);border:1px solid var(--gold)}
@media(max-width:980px){.hero h1{font-size:3.6rem}h2{font-size:2.5rem}.hero .wrap,.split{grid-template-columns:1fr}.hero-photo img{height:360px}.cols{grid-template-columns:1fr 1fr}}
@media(max-width:980px){#main-nav{display:flex;max-height:calc(100dvh - 76px);overflow-y:auto;position:absolute;top:100%;left:0;right:0;flex-direction:column;align-items:stretch;background:rgba(7,22,51,.98);padding:16px 5vw 24px;opacity:0;visibility:hidden;pointer-events:none;transform:translateY(-6px) scale(.98);transform-origin:calc(100% - 4vw - 24px) -8px;transition:opacity .18s ease-out,transform .22s cubic-bezier(.22,1,.36,1),visibility 0s linear .22s}#main-nav.open{opacity:1;visibility:visible;pointer-events:auto;transform:none;transition-delay:0s}#main-nav a{padding:14px}.burger{display:block}}@media(max-width:820px){.hero h1{font-size:2.75rem}h2{font-size:2.05rem}.lead{font-size:1.08rem}.sticky-cta{display:flex}body{padding-bottom:96px}section{padding:52px 0}.f2{grid-template-columns:1fr}.form-card{padding:28px 22px}.hero{padding-top:132px}}

.crumbs{max-width:1280px;margin:auto;padding:26px 0 0;font-size:.9rem;color:var(--mut)}.crumbs ol{list-style:none;display:flex;flex-wrap:wrap;gap:8px;margin:0;padding:0}.crumbs li+li:before{content:'›';margin-right:8px;color:var(--gold)}.crumbs a{color:var(--burg2);font-weight:700;text-decoration:none}.crumbs a:hover{text-decoration:underline}.crumbs [aria-current]{color:var(--navy);font-weight:700}
.spec-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(250px,100%),1fr));gap:18px;margin-top:30px}
.spec{background:var(--cream);border:1px solid var(--line);border-top:5px solid var(--gold);border-radius:18px;padding:24px}
.spec h3{margin:.1em 0 .4em;font-size:1.12rem}.spec p{color:#46516a;margin:0}
.table-wrap{overflow-x:auto;margin-top:30px;border:1px solid var(--line);border-radius:20px;background:#fff;box-shadow:0 14px 40px -24px rgba(7,22,51,.3)}
table{width:100%;border-collapse:collapse;min-width:560px}th{background:var(--navy);color:var(--gold2);text-align:left;padding:16px 20px;letter-spacing:.04em}
td{padding:16px 20px;border-top:1px solid var(--line);color:#39445c;vertical-align:top}td:first-child{font-weight:800;color:var(--navy);white-space:nowrap}
.trust-strip{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(180px,100%),1fr));gap:14px;margin:34px 0 6px}
.trust-strip div{background:#fff;border:1px solid var(--line);border-top:5px solid var(--gold);border-radius:16px;padding:20px;text-align:center}
.trust-strip b{display:block;font-family:Georgia,serif;font-size:1.35rem;color:var(--navy)}
.trust-strip span{color:var(--mut);font-size:.92rem}
.evidence{background:linear-gradient(130deg,var(--cream),#fff);border-left:6px solid var(--burg2);border-radius:16px;padding:26px 30px;margin-top:30px;font-size:1.08rem;color:var(--ink)}
main section,[id]{scroll-margin-top:90px}.marquee.paused .track{animation-play-state:paused}@media(max-width:820px){:root{--shadow:0 12px 30px -14px rgba(7,22,51,.28)}}
.tabs{position:relative}.tabs button{position:relative;z-index:1}.tabs .glide{position:absolute;z-index:0;background:var(--navy);border-radius:999px;pointer-events:none;transition:left .42s cubic-bezier(.65,0,.25,1),width .42s cubic-bezier(.65,0,.25,1),top .3s ease}.tabs .glide.no-anim{transition:none}.tabs.has-glide button{background:transparent;border-color:transparent;transition:color .15s}.tabs.has-glide button:hover{color:var(--burg2)}.tabs.has-glide button[aria-selected=true]{background:transparent;transition-delay:.16s}
#main-nav a[aria-current=page]{color:var(--gold2);background:rgba(243,201,107,.16)}
.btn-submit{position:relative;overflow:hidden;isolation:isolate;min-height:56px}.btn-submit .btn-label{position:relative;z-index:1}.btn-submit .btn-bar{position:absolute;left:0;bottom:0;height:4px;width:40%;background:var(--navy);opacity:0;transform:translateX(-100%)}.btn-submit.is-sending{cursor:wait;transform:none}.btn-submit.is-sending .btn-bar{opacity:1;animation:btn-slide 1.1s ease-in-out infinite}@keyframes btn-slide{to{transform:translateX(250%)}}.btn-submit.is-done .btn-bar{width:100%;opacity:1;animation:none;transform:none}
@media(prefers-reduced-motion:reduce){.btn-submit .btn-bar{display:none}}
@media(max-width:560px){.cols{grid-template-columns:1fr}.hero h1{font-size:2.3rem;overflow-wrap:break-word}h2{font-size:1.8rem}.tabpanel{padding:24px 18px}figure img{height:300px}.form-card{padding:24px 18px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}html{scroll-behavior:auto}.reveal{opacity:1;transform:none}}
"""
open(ROOT+'/assets/style.css','w',encoding='utf-8').write(CSS)
CSS_V=hashlib.sha256(CSS.encode()).hexdigest()[:10]
JS=r"""
(function(){
 var h=document.querySelector('header');
 var tick=false,sc=false;addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(function(){var v=scrollY>40;if(v!==sc){sc=v;h.classList.toggle('scrolled',v)}tick=false})}},{passive:true});
 var bg=document.querySelector('.burger'),nv=document.getElementById('main-nav');
 function setMenu(o){nv.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu')}
 if(bg){bg.addEventListener('click',function(){setMenu(!nv.classList.contains('open'))});
 nv.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){setMenu(false)})});
 addEventListener('keydown',function(e){if(e.key==='Escape'&&nv.classList.contains('open')){setMenu(false);bg.focus()}});}
 if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:0,rootMargin:'0px 0px 80px 0px'});document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});}
 var _b=document.currentScript&&document.currentScript.getAttribute('data-img-bundle');
 if(_b){var _done=false,_load=function(){if(_done)return;_done=true;var sc=document.createElement('script');sc.src=_b;document.body.appendChild(sc)};
  var _imgs=document.querySelectorAll('img[data-img]');
  if('IntersectionObserver' in window&&_imgs.length){var _io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){_load();_io.disconnect()}})},{rootMargin:'800px'});_imgs.forEach(function(el){_io.observe(el)});setTimeout(_load,4000)}else _load();}
 var mq=document.querySelector('.marquee');if(mq&&'IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){mq.classList.toggle('paused',!e.isIntersecting)})}).observe(mq)}
 document.querySelectorAll('.tabs').forEach(function(t){
   var btns=[].slice.call(t.querySelectorAll('button'));
   var g=document.createElement('span');g.className='glide';g.setAttribute('aria-hidden','true');t.insertBefore(g,t.firstChild);
   function place(b,anim){var dx=b.offsetLeft-parseFloat(g.style.left||b.offsetLeft),dy=b.offsetTop-parseFloat(g.style.top||b.offsetTop);
     g.style.transitionDelay=!anim?'0s':(dy?'0s,0s,0s':(dx>0?'.12s,0s,0s':'0s,.12s,0s'));
     if(!anim)g.classList.add('no-anim');
     g.style.left=b.offsetLeft+'px';g.style.top=b.offsetTop+'px';g.style.width=b.offsetWidth+'px';g.style.height=b.offsetHeight+'px';
     if(!anim){void g.offsetWidth;g.classList.remove('no-anim');}}
   function select(btn,focus){btns.forEach(function(x){var on=x===btn;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1});
     place(btn,true);t.parentElement.querySelectorAll('.tabpanel').forEach(function(p){p.hidden=p.id!==btn.getAttribute('aria-controls')});
     if(focus)btn.focus();}
   var sel=t.querySelector('[aria-selected=true]')||btns[0];
   btns.forEach(function(x){x.tabIndex=x===sel?0:-1});
   place(sel,false);t.classList.add('has-glide');
   btns.forEach(function(btn,i){btn.addEventListener('click',function(){select(btn,false)});
     btn.addEventListener('keydown',function(e){var n=null;
       if(e.key==='ArrowRight'||e.key==='ArrowDown')n=btns[(i+1)%btns.length];
       else if(e.key==='ArrowLeft'||e.key==='ArrowUp')n=btns[(i-1+btns.length)%btns.length];
       else if(e.key==='Home')n=btns[0];else if(e.key==='End')n=btns[btns.length-1];
       if(n){e.preventDefault();select(n,true);}});});
   var rt;addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(function(){place(t.querySelector('[aria-selected=true]')||btns[0],false)},120)},{passive:true});
 });
 document.querySelectorAll('[data-answer]').forEach(function(b){b.addEventListener('click',function(){var ok={'32':1,'10':1,'1 north, 1 east':1,'Banana':1};b.parentElement.querySelector('.msg').textContent=ok[b.getAttribute('data-answer')]?'✓ Correct — builder thinking!':'Try again — debug it like an engineer.';});});
 document.addEventListener('click',function(e){var a=e.target.closest?e.target.closest('a'):null;if(!a)return;var h=a.getAttribute('href')||'';var ev=h.indexOf('free-demo')>-1?'cta_free_demo_click':(h.indexOf('mailto:')===0?'cta_email_click':(h.indexOf('instagram.com')>-1||h.indexOf('facebook.com')>-1||h.indexOf('youtube.com')>-1?'cta_social_click':null));if(ev){window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:ev,lead_source:location.pathname});}});
 var lf=document.getElementById('lead-form');
 if(lf){var sending=false;
  lf.addEventListener('submit',function(e){e.preventDefault();if(sending)return;
   if(!lf.checkValidity()){lf.reportValidity();return;}
   var f=lf.elements;if(f.website&&f.website.value)return;
   window.dataLayer=window.dataLayer||[];
   var btn=lf.querySelector('button[type=submit]'),lab=btn.querySelector('.btn-label'),note=document.getElementById('lead-note');
   var ep=(lf.getAttribute('data-endpoint')||'').trim();
   if(ep){sending=true;btn.setAttribute('aria-disabled','true');lf.setAttribute('aria-busy','true');
    btn.classList.add('is-sending');lab.textContent='Sending…';if(note)note.textContent='Sending your demo request…';
    var ctl=('AbortController' in window)?new AbortController():null;
    var to=ctl?setTimeout(function(){ctl.abort()},15000):null;
    fetch(ep,{method:'POST',mode:'no-cors',body:new FormData(lf),signal:ctl?ctl.signal:undefined})
     .then(function(){if(to)clearTimeout(to);window.dataLayer.push({event:'generate_lead',lead_method:'form_endpoint',lead_source:location.pathname});btn.classList.remove('is-sending');btn.classList.add('is-done');
       lab.textContent='\u2713 Request sent';lf.removeAttribute('aria-busy');
       if(note)note.textContent='Thank you — we reply from kriyaavid@gmail.com.';lf.reset();})
     .catch(function(){if(to)clearTimeout(to);sending=false;btn.classList.remove('is-sending');
       btn.removeAttribute('aria-disabled');lf.removeAttribute('aria-busy');
       lab.textContent='Send to kriyaavid@gmail.com \u2192';
       if(note)note.innerHTML='Sending failed — please email <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> directly.';
       btn.focus();});return;}
   window.dataLayer.push({event:'lead_mailto_opened',lead_source:location.pathname});sending=true;btn.setAttribute('aria-disabled','true');lab.textContent='Opening your mail app…';
   if(note)note.textContent='Your details are filled in — press Send in your mail app to reach kriyaavid@gmail.com. Nothing is sent yet.';
   var restore=function(){sending=false;btn.removeAttribute('aria-disabled');
     lab.textContent='Send to kriyaavid@gmail.com \u2192';};
   addEventListener('pageshow',restore,{once:true});setTimeout(restore,1500);
   var b=['Name: '+f.name.value.trim(),'School: '+f.school.value.trim(),'City: '+(f.city?f.city.value.trim():''),'Email: '+f.email.value.trim(),'Situation: '+(f.situation?f.situation.value:''),'Message: '+f.message.value.trim()].join('\n');
   window.location.href='mailto:kriyaavid@gmail.com?subject='+encodeURIComponent('KRIYAAVID Lead Enquiry - '+f.school.value.trim())+'&body='+encodeURIComponent(b);});}
})();
"""
open(ROOT+'/assets/app.js','w',encoding='utf-8').write(JS)
JS_V=hashlib.sha256(JS.encode()).hexdigest()[:10]
ANALYTICS_JS=("window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());"
"(function(){var done=false;function load(){if(done)return;done=true;var s=document.createElement('script');s.async=true;"
"s.src='https://www.googletagmanager.com/gtm.js?id=GTM-P3J9HGTG';document.head.appendChild(s);}"
"['pointerdown','keydown'].forEach(function(ev){addEventListener(ev,load,{once:true,passive:true})});"
"if('requestIdleCallback' in window)requestIdleCallback(load,{timeout:2500});else addEventListener('load',function(){setTimeout(load,1200)});})();\n")
open(ROOT+'/assets/analytics.js','w',encoding='utf-8').write(ANALYTICS_JS)
AN_V=hashlib.sha256(ANALYTICS_JS.encode()).hexdigest()[:10]
META_PIXEL_ID='1891661472153229'
PIXEL=("<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?"
"n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';"
"n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];"
"s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');"
"fbq('init','"+META_PIXEL_ID+"');fbq('track','PageView');</script>"
"<noscript><img height=\"1\" width=\"1\" style=\"display:none\" alt=\"\" "
"src=\"https://www.facebook.com/tr?id="+META_PIXEL_ID+"&amp;ev=PageView&amp;noscript=1\"></noscript>")

NAV=[('Catalog','catalog/'),('Proposal & Quote','composite-skill-lab/'),('Teachers','stem-teacher-training/'),('Guides','seo/'),('Contact','free-skill-lab-demo/')]
MARQUEE=['Robotics','Artificial Intelligence','IoT','Cybersecurity','Electronics','3D Fabrication','Coding','Design Thinking','Std 3–12','Build The Future']
def esc(s): return html.escape(s,quote=True)
SITUATIONS={
'cbse-composite-skill-lab-requirements/':("CBSE deadline: what to do first","Start with space, sectors and teachers — not equipment shopping. Confirm the current circular, audit your room and timetable, then approve an itemised BOQ."),
'composite-skill-lab/':("Our lab is locked and no teacher owns it","A locked lab is a timetable and teacher problem, not a kit problem. KRIYAAVID co-teaches weekly periods while your faculty certify through KRIYAAVID internal L1–L3 levels, so the room runs every week."),
'atl-tinkering-lab-india/':("Our ATL exists but students rarely use it","Revival starts with an audit of kits, timetable and teacher confidence, then weekly Std 3–12 projects with documented evidence — no affiliation claim, just utilisation."),
'kaushal-bodh/':("How do we implement Kaushal Bodh Std 6–8?","Map Kaushal Bodh themes to hands-on builds inside regular periods, with lesson packs, assessment evidence and trained co-teachers for Std 6–8 within the Std 3–12 programme."),
'ai-ct-lab/':("How do we teach CT & AI Std 3–8?","Begin with computational-thinking games, then devices that sense and report back. Lesson packs extend Std 3–8 board themes into Std 9–12 AI projects."),
'skill-lab-setup-for-schools/':("We have 600 sq ft — or only 2×400","Plan zones for benching, storage, charging, safety and section rotation around the room you actually have: one 600 sq ft lab or two 400 sq ft labs where the framework allows."),
'composite-lab/':("What equipment and BOQ do we approve?","Approve zones and quantities against grades, sections and existing kits. Pricing is school-specific and itemised — contact kriyaavid@gmail.com for price, never a one-size package."),
'locations/bengaluru/':("Setting up a STEM lab in Bengaluru","Our office is in Bengaluru, Karnataka. Start with a free 20-minute online demo, then a campus visit on request to plan space, sections and teacher model."),
'composite-skill-lab-karnataka/':("Setting up across Karnataka districts","District schools get the same closed loop — lab, toolkits, curriculum, trained teachers — with online demo first and setup at your school."),
'teacher-training/':("We cannot hire a lab teacher","Do not depend on one hire. KRIYAAVID co-teachers run periods while your existing faculty certify through KRIYAAVID internal L1–L3 levels in small hands-on cohorts."),
'take-home-stem-kits/':("Parents keep asking for coding and robotics","Give parents visible proof: take-home builds, showcases and portfolios that show what their child created, linked to lab learning Std 3–12."),
'composite-skill-lab-cost/':("What will the lab cost us?","Approve five cost drivers line by line — space, sectors, sections, teachers, consumables — in an itemised BOQ. Contact kriyaavid@gmail.com for price."),
'locked-school-lab/':("Our lab is locked and unused","Revival is ownership, timetable and grade-mapped kits — audit first, restart weekly periods, certify teachers."),
'parents-coding-robotics-school/':("Parents keep asking for coding and robotics","Answer with working student builds, take-home proof and showcases from weekly Std 3–12 periods."),
'how-to-choose-stem-lab-partner/':("How do we choose a lab partner?","Compare every vendor on space, BOQ, curriculum, teacher model, support and weekly utilisation evidence."),
'inspection-ready-skill-lab/':("Inspection is coming — is our lab ready?","Readiness is layout, equipment list, curriculum map, trained teachers, safety routines and student evidence together. Use the checklist below before any visit."),
}
def situation_html(slug,rel):
    d=SITUATIONS.get(slug)
    if not d: return ''
    t,a=d
    return f'<section><div class="kicker reveal">Principal situation</div><h2 class="reveal">{t}</h2><p class="lead reveal">{a}</p>{cards([("1 · Audit","Grades, board, room, timetable and existing kits — what to keep, what to add.",""),("2 · Plan","Layout, curriculum map and teacher model written for management approval.",""),("3 · Run weekly","Co-taught periods, student evidence and term showcase — Std 3–12.","")])}<p class="reveal">Office: Bengaluru, Karnataka, India · <a href="{rel}school-situations/">All 19 principal situations →</a> · <a href="{rel}free-demo/">Free 20-min demo →</a> · kriyaavid@gmail.com</p></section>'

# Direct answers for AI search (ChatGPT/Gemini/Perplexity/Google AI): one question,
# one 40-60 word answer, visible on page and mirrored as WebPage abstract schema.
AI_ANSWERS={
'':("What is KRIYAAVID?","KRIYAAVID is an Indian school-lab company (office: Bengaluru, Karnataka) that builds and runs composite skill labs for Std 3–12 CBSE, ICSE and State Board schools: lab setup, STEM toolkits, curriculum and trained teachers as one system, so robotics, AI, IoT and cybersecurity run in weekly timetable periods. Contact: kriyaavid@gmail.com."),
'school-situations/':("What problems does KRIYAAVID solve for school principals?","KRIYAAVID solves the situations principals search for: CBSE composite skill lab deadline, locked or unused labs, under-used ATL tinkering labs, Kaushal Bodh and CT & AI implementation, lab cost and BOQ, teacher shortage, parent demand for coding and robotics, and inspection readiness — with lab, toolkits, curriculum and trained teachers, Std 3–12."),
'cbse-composite-skill-lab-requirements/':("What does CBSE require for a composite skill lab?","Under current CBSE skill-education guidance, affiliated schools plan one 600 sq ft composite skill lab for Classes VI–XII, or two 400 sq ft labs (VI–X and XI–XII), established by 22 August 2027, with equipment zones and trained teachers. Confirm the latest circular; KRIYAAVID plans space, BOQ, curriculum and teachers together."),
'locked-school-lab/':("Why is our school lab locked, and how do we revive it?","School labs usually stay locked because no trained teacher owns the timetable and kits do not match grade bands — not because equipment is missing. Revival means an audit, a Std 3–12 curriculum map, weekly co-taught periods and L1–L3 teacher certification, reusing working kits first."),
'composite-skill-lab-cost/':("How much does a composite skill lab cost in India?","There is no honest one-price package: composite skill lab cost depends on room size (600 sq ft or 2×400), sectors, sections per grade, existing kits, teacher model and consumables. KRIYAAVID quotes an itemised, school-specific BOQ after audit — contact kriyaavid@gmail.com for price."),
'atl-tinkering-lab-india/':("Our ATL is under-used. Who can help run it weekly?","KRIYAAVID is an independent partner (not affiliated with Atal Innovation Mission) that revives under-used ATL and tinkering labs: audit existing kits, repair the timetable, add Std 3–12 curriculum and co-teach until school faculty run weekly projects with documented evidence."),
'kaushal-bodh/':("How should a school implement Kaushal Bodh for Std 6–8?","Kaushal Bodh is CBSE skill education for Classes VI–VIII built on Life Forms, Machines & Materials and Human Services. Schools implement it best inside regular periods with hands-on builds, lesson packs, assessment evidence and trained co-teachers — which KRIYAAVID provides within its Std 3–12 programme."),
'ai-ct-lab/':("How do we teach Computational Thinking & AI in Std 3–8?","Start with computational-thinking games and block coding, then devices that sense and report back, extending into Python and AI projects for Std 9–12. KRIYAAVID maps lesson packs to CT & AI themes and co-teaches in the normal timetable with trained teachers."),
'teacher-training/':("What if our school cannot hire a lab teacher?","Do not depend on one hire. KRIYAAVID co-teachers run weekly lab periods while existing science, maths and computer faculty certify through KRIYAAVID internal L1–L3 levels in hands-on cohorts, so the lab keeps running even if one teacher transfers."),
'parents-coding-robotics-school/':("Parents are asking for coding and robotics. What should the school show?","Show working student builds, not brochures: weekly Std 3–12 lab periods, take-home projects, term showcases and portfolios run by trained teachers. That visible proof answers parent demand and supports admissions trust."),
'how-to-choose-stem-lab-partner/':("How should a principal choose a STEM lab partner?","Compare every vendor on seven written answers: layout for your room, itemised BOQ, Std 3–12 curriculum map, named teacher model, annual consumables and support, weekly utilisation evidence, and what happens if the trained teacher leaves. Box-only packages become locked labs."),
'inspection-ready-skill-lab/':("What makes a school skill lab inspection-ready?","An inspection-ready lab has six things together: documented layout and safety, zoned equipment list, Std 3–12 curriculum map, named trained teachers, a weekly timetable, and student project evidence. Readiness is weekly use, not exhibition-day staging."),
'composite-skill-lab/':("What is a composite skill lab?","A composite skill lab is one timetable-ready school space where Std 3–12 students build across robotics, electronics, AI, IoT, 3D printing and cybersecurity, with toolkits, curriculum and trained teachers as one system — instead of separate subject rooms that stay locked."),
'locations/bengaluru/':("Who sets up composite skill labs for Bengaluru schools?","KRIYAAVID, with its office in Bengaluru, Karnataka, sets up and runs composite skill labs for Bengaluru CBSE, ICSE and State Board schools Std 3–12: 600 sq ft planning, toolkits, curriculum and trained co-teachers. Demos start online; campus visits on request."),
'composite-skill-lab-karnataka/':("Who sets up composite skill labs across Karnataka?","KRIYAAVID serves Karnataka schools — Bengaluru, Davanagere, Shivamogga, Chikkamagaluru, Chitradurga, Mysuru, Hubballi and other districts — with composite skill labs, STEM toolkits, Std 3–12 curriculum and trained teachers. Online demo first; setup and training at your school."),
'lab-that-actually-runs/':("What makes KRIYAAVID different from other skill lab vendors?","KRIYAAVID sells a running lab, not boxes: lab, STEM toolkits, Std 3–12 curriculum and trained teachers under a Lab Never Locked Charter — weekly timetabled periods, a named teacher, consumables and a usage log — with a monthly Principal Evidence Pack and a term-end Student Product + Pitch Day. Pricing is contact-for-price, quoted by scope drivers."),
'composite-skill-lab-vendor-checklist/':("What documents should a school ask a composite skill lab vendor for before signing?","Ask any vendor for 12 documents: itemised BOQ, room layout, Std 3-12 curriculum map, teacher plan, timetable model, safety and storage plan, consumables and support terms, student evidence format, inspection paperwork list, phasing options, ownership and exit terms, and references or a live demo. KRIYAAVID, Bengaluru - contact kriyaavid@gmail.com for price."),
'free-demo/':("How does a principal book a free KRIYAAVID demo?","Email kriyaavid@gmail.com or comment LAB on Instagram @kriyaavid to book a free 20-minute online demo of the composite skill lab, Std 3–12 curriculum map and trained-teacher model. Open daily 12:00 AM–11:30 PM; pricing is school-specific, contact for price."),
}
# AI-include batch 2026-12-22: specific direct answers for every canonical page that
# previously fell back to the generic question + meta description (33 pages).
AI_ANSWERS.update({
'catalog/':("What STEM projects do KRIYAAVID students build?","Thirteen levelled builds from Std 3–12 — smart alarm, LED clock, solar street light, line follower, drip-irrigation monitor, energy meter, robotic arm, voice assistant and delivery robot — each with bill of materials, wiring, code and safety sheet, run in weekly timetabled lab periods. Contact kriyaavid@gmail.com for price."),
'incubation/':("How does KRIYAAVID turn student projects into products?","Students follow idea, prototype, testing, showcase and pitch: they cost, brand and present a working device with test data and failure logs to principals and parents. The pipeline runs level by level across Std 3–12 inside the composite skill lab timetable."),
'makerspace-manager/':("How does a school track lab use and student evidence?","Benches and machines are booked by period, certifications gate machine use, and every build records photos, code, test data and showcase results — so principals and parents see weekly utilisation and student progress, not exhibition-day staging."),
'csr-partners/':("How can CSR partners fund school skill labs?","Adopt-a-lab, kit grants, expo sponsorship, mentor hours or cluster adoption fund the full loop — lab setup, STEM toolkits, Std 3–12 curriculum, trained teachers and showcases — with termly reporting on lab hours, devices shipped and teacher certification. Government and underserved schools first."),
'about/':("Who is KRIYAAVID?","KRIYAAVID (spelled K-R-I-Y-A-A-V-I-D) is an independent school-lab company with its office in Bengaluru, Karnataka, building and running composite skill labs for Std 3–12 CBSE, ICSE and State Board schools: lab, STEM toolkits, curriculum and trained teachers as one system. Contact kriyaavid@gmail.com."),
'faq/':("What do principals ask KRIYAAVID most?","Which classes (Std 3–12), which boards (CBSE, ICSE, State), whether teachers need robotics experience (no — trained co-teachers plus L1–L3 certification), cost (school-specific itemised BOQ, contact for price) and how to start (free 20-minute online demo via kriyaavid@gmail.com)."),
'seo/':("Where are KRIYAAVID guides for school principals?","Guides cover composite skill lab setup, CBSE requirements and the 22 August 2027 timeline, ATL versus composite, Kaushal Bodh, cost drivers, equipment lists, vendor checklists and city pages — each with a direct answer, tables and FAQs for Std 3–12 schools."),
'3d-printing-lab-for-schools/':("What do students learn in a school 3D-printing FabBay lab?","Std 6–8 model simple parts to measured dimensions; Std 9–12 iterate on fit, strength and print time, recording failed prints and what changed. Hot-end safety is taught before any machine runs, inside the composite skill lab timetable."),
'ai-lab-for-schools/':("What is an AI lab for schools, Std 3–12?","Students start with computational-thinking games and block coding, then sensors and data, then Python and applied AI projects with vision and capstones. KRIYAAVID maps AI and CT & AI themes into weekly periods with toolkits and trained teachers — not screen-only coding."),
'atl-tinkering-lab/':("Who helps schools set up and run an ATL tinkering lab?","KRIYAAVID is an independent partner (not affiliated with Atal Innovation Mission, CBSE or ATL) that audits existing kits, repairs the timetable, adds Std 3–12 curriculum and co-teaches weekly until school faculty run projects with documented evidence. An ATL cannot be counted as a Composite Skill Lab."),
'coding-curriculum-for-schools/':("How should coding be taught in school, Std 3–12?","Std 3–5 sequence and debug with blocks; Std 6–8 write conditions and loops controlling lights, motors and buzzers; Std 9–12 move to text code and versioned projects they can explain. Assessment checks debugging on real devices, not memorised syntax."),
'cybersecurity-for-students/':("What cybersecurity should school students learn?","Defence and ethics only: strong passwords, phishing recognition, privacy choices and safe sharing in a closed classroom environment, with responsible reporting. KRIYAAVID never teaches intrusion into other people, accounts or school systems, at any Std 3–12 level."),
'drone-lab-for-schools/':("How do school drone labs stay safe?","Std 9–12 focus with pre-flight checklist, battery handling, geofenced indoor practice, a named spotter and a flight log every session. Younger students learn aerodynamics and simulation first; no outdoor flying without school permission and applicable rules confirmed."),
'electronics-lab-for-schools/':("What happens in a school electronics lab?","Std 3–5 build safe low-voltage circuits with adult-checked wiring; Std 6–8 prove voltage and continuity with multimeters before powering a board; Std 9–12 document fault-finding and component ratings. Evidence is a measured reading and a working circuit."),
'free-skill-lab-demo/':("How does a principal book a free KRIYAAVID demo?","Email kriyaavid@gmail.com or comment LAB on Instagram @kriyaavid for a free 20-minute online demo of the composite skill lab, Std 3–12 curriculum map and trained-teacher model. Open daily 12:00 AM–11:30 PM; pricing is school-specific, contact for price."),
'innovation-lab-for-schools/':("What is an innovation lab for schools?","A timetabled space where Std 3–12 students build, test and pitch working products across robotics, AI, IoT and fabrication — with toolkits, curriculum, trained teachers and term showcases, instead of one-off workshop events."),
'iot-lab-for-schools/':("What do students learn in an IoT lab for schools?","Std 3–5 sense and sort simple data; Std 6–8 calibrate sensors and set thresholds for greenhouse, water and energy projects; Std 9–12 handle false alarms, offline behaviour and readable dashboards. No student personal data is collected for classroom IoT demos."),
'robot-kit-for-schools/':("Which robot kits suit which school grades?","Kits are levelled Std 3–12: guided builds for juniors, sensor robots for Std 6–8, programmable and capstone robots for seniors — organised in labelled trays for repeated timetabled use, with curriculum and trained teachers. Contact kriyaavid@gmail.com for price."),
'robotics-lab-for-schools/':("What makes a school robotics lab actually run weekly?","A named trained teacher, a Std 3–12 curriculum map, kits matched to grade bands and periods inside the normal timetable. KRIYAAVID co-teaches weekly and certifies school faculty L1–L3 so the lab never stays locked."),
'robotics-lab-vs-composite-skill-lab/':("Robotics lab or composite skill lab — which does a school need?","A robotics-only lab covers one sector; a composite skill lab covers robotics, electronics, AI, IoT, fabrication and cybersecurity in one timetabled space, matching CBSE composite guidance for Std 6–12 inside a Std 3–12 programme. Choose composite if inspection and Kaushal Bodh coverage matter."),
'school-lab-utilisation-timetable/':("How do lab periods fit a school timetable?","Sections rotate by grade band through weekly periods: Explorer Std 3–5, Builder Std 6–8, Innovator Std 9–10, Founder Std 11–12, with co-teachers so no extra periods are demanded from school faculty. Utilisation is logged for principal evidence."),
'skill-lab-setup-for-schools/':("How is a composite skill lab set up in a school?","Audit the room, plan 600 sq ft or two 400 sq ft zones, install equipment by sector, map Std 3–12 curriculum, train teachers and start weekly periods — sequenced around your timetable so classes begin on schedule. Confirm current CBSE circulars; KRIYAAVID is independent."),
'stem-education-india/':("What is STEM education in Indian schools today?","Hands-on science, technology, engineering and maths through building real devices, now structured by CBSE composite skill labs (Std 6–12 mandate), Kaushal Bodh (Std 6–8) and CT & AI (Std 3–8). KRIYAAVID runs it Std 3–12 with lab, kits, curriculum and trained teachers."),
'stem-kits-for-schools/':("What STEM toolkits does a school lab need?","Grade-banded kits for circuits, robotics, sensors, IoT, fabrication and coding, stored in labelled trays with charging, consumables and termly audits — matched to a Std 3–12 curriculum map, not bought as disconnected boxes. Contact for price."),
'stem-lab-for-schools/':("What is a STEM lab for schools in India?","One timetabled lab where Std 3–12 students build across robotics, AI, IoT, electronics and fabrication with toolkits, curriculum and trained teachers. KRIYAAVID sets it up and runs it weekly for CBSE, ICSE and State Board schools; office in Bengaluru, demos online across India."),
'stem-teacher-training/':("How are school lab teachers trained?","KRIYAAVID co-teachers run weekly periods while science, maths and computer faculty certify through KRIYAAVID internal L1–L3 hands-on cohorts — guided builds, then coding and mentoring, then leading showcases independently. No prior robotics experience needed."),
'take-home-stem-kits/':("Can STEM kits go home with students?","Yes — take-home sequences let families see the working device and the thinking behind it, while the school set stays organised for the next batch. Projects are levelled Std 3–12 with safety sheets for home use."),
'locations/':("Which areas does KRIYAAVID serve?","Office in Bengaluru, Karnataka. Bengaluru and Karnataka first, South India next — Tamil Nadu, Chennai, Telangana, Hyderabad, Kerala — plus Delhi NCR and Chandigarh, with schools across India starting by free online demo. No branch is claimed in every city."),
'privacy/':("How does KRIYAAVID handle school and student data?","Enquiry details are used to plan demos and proposals; classroom IoT and AI demos collect no student personal data. Contact kriyaavid@gmail.com for privacy questions. Office: Bengaluru, Karnataka, India."),
'composite-skill-lab-tamil-nadu/':("Who sets up composite skill labs for Tamil Nadu schools?","KRIYAAVID serves Tamil Nadu CBSE, ICSE and State Board schools Std 3–12 with composite skill lab setup, STEM toolkits, curriculum including Kaushal Bodh themes, and trained co-teachers. Office in Bengaluru; demos online, installation in scheduled travel windows. Contact for price."),
'composite-skill-lab-chennai/':("Who sets up composite skill labs for Chennai schools?","KRIYAAVID plans and runs composite skill labs for Chennai schools Std 3–12: 600 sq ft or 2x400 planning, equipment zones, curriculum and trained teachers, starting with a free online demo. Office in Bengaluru, Karnataka; no Chennai branch is claimed."),
'composite-skill-lab-telangana/':("Who sets up composite skill labs for Telangana schools?","KRIYAAVID serves Telangana schools Std 3–12 with composite skill labs, toolkits, curriculum and trained co-teachers, mapped to CBSE composite guidance and Kaushal Bodh. Office in Bengaluru; online demo first, setup in scheduled travel windows."),
'composite-skill-lab-hyderabad/':("Who sets up composite skill labs for Hyderabad schools?","KRIYAAVID sets up and runs composite skill labs for Hyderabad CBSE, ICSE and State Board schools Std 3–12 — lab, kits, curriculum and teachers as one weekly system. Office in Bengaluru; demos online, campus work on request. Contact kriyaavid@gmail.com."),
'composite-skill-lab-kerala/':("Who sets up composite skill labs for Kerala schools?","KRIYAAVID serves Kerala schools Std 3–12 with composite skill lab setup, STEM toolkits, curriculum and trained teachers, starting online from its Bengaluru office. Installation and training happen in scheduled travel windows; pricing is school-specific."),
'composite-skill-lab-delhi-ncr/':("Who sets up composite skill labs for Delhi NCR schools?","KRIYAAVID serves Delhi, Noida and Gurugram schools Std 3–12 as one region: composite lab planning, toolkits, curriculum and trained co-teachers, documents approved online first and installation in scheduled travel windows. Office in Bengaluru; no NCR branch is claimed."),
})
def answer_html(slug,desc=''):
    # homepage included: brand query is the one AI answer we already win; keep it citable
    d=AI_ANSWERS.get(slug)
    q,a=d if d else ('What should a principal know first?',desc)
    src=''
    if any(k in slug for k in ('cbse','composite','kaushal','atl','skill-lab','inspection','locked','cost','equipment')):
        src='<p>Sources: CBSE Circular Skill-75/2024 (23 Aug 2024) and Circular Skill-13/2026 (20 Mar 2026), CBSE Composite Skill Lab guidelines — confirm the current circular on the official CBSE Academic website before approving space or spend.</p>'
    return f'<section class="reveal" aria-label="Direct answer"><div class="kicker">Direct answer</div><h2>{q}</h2><p class="lead">{a}</p>{src}<p>By Pavan H P, Co-founder, KRIYAAVID · Updated {PAGE_LASTMOD.get(slug,SITE_UPDATED)} · Office: Bengaluru, Karnataka, India · <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a></p></section>'

RELATED={'cbse-composite-skill-lab-requirements/':[('cbse-skill-lab-deadline-2027/','the term-by-term timeline to August 2027'),('composite-skill-lab-vendor-checklist/','the 12-document vendor checklist'),('atl-vs-composite-skill-lab/','comparing ATL and composite skill lab requirements')],
'composite-skill-lab-cost/':[('composite-skill-lab-vendor-checklist/','the 12-document vendor checklist before you sign')],
'composite-skill-lab-equipment-list/':[('composite-skill-lab-vendor-checklist/','the 12-document vendor checklist')],
'how-to-choose-stem-lab-partner/':[('composite-skill-lab-vendor-checklist/','the 12-document vendor checklist'),('best-composite-skill-lab-provider-bengaluru/','choosing a provider in Bengaluru, step by step')],
'best-composite-skill-lab-provider-bengaluru/':[('composite-skill-lab-vendor-checklist/','the 12-document vendor checklist')],
'inspection-ready-skill-lab/':[('composite-skill-lab-vendor-checklist/','the 12-document vendor checklist'),('lab-that-actually-runs/','the weekly-running model behind inspection readiness')],
'locked-school-lab/':[('composite-skill-lab-vendor-checklist/','the 12-document vendor checklist'),('lab-that-actually-runs/','the charter that keeps a revived lab running')],
'composite-skill-lab/':[('composite-skill-lab-equipment-list/','equipment list by zone'),('best-composite-skill-lab-provider-bengaluru/','comparing skill lab providers in Bengaluru'),('lab-that-actually-runs/','why the lab must actually run every week'),('locked-school-lab/','reviving a locked or unused lab'),('robotics-lab-vs-composite-skill-lab/','when a robotics-only lab is not enough'),('composite-skill-lab-icse-state-board/','composite skill labs for ICSE and State Board schools')],
'atl-tinkering-lab/':[('atl-vs-composite-skill-lab/','ATL vs composite skill lab: which does your school need?')],
'robotics-lab-for-schools/':[('robotics-lab-vs-composite-skill-lab/','robotics lab vs composite skill lab')],
'skill-lab-setup-for-schools/':[('school-lab-utilisation-timetable/','how periods rotate by grade band')],
'composite-skill-lab-karnataka/':[('composite-skill-lab-icse-state-board/','for ICSE and State Board schools')],
'locations/bengaluru/':[('composite-skill-lab-icse-state-board/','ICSE and State Board planning in Bengaluru'),('best-composite-skill-lab-provider-bengaluru/','how Bengaluru schools compare providers'),('lab-that-actually-runs/','the running-lab model for Bengaluru schools')],
'free-skill-lab-demo/':[('how-to-choose-stem-lab-partner/','how to choose a STEM lab partner')],
'catalog/':[('parents-coding-robotics-school/','what parents should ask about coding and robotics')],
'ai-lab-for-schools/':[('iot-lab-for-schools/','IoT lab projects with sensors and data')],
'kaushal-bodh/':[('composite-skill-lab-icse-state-board/','board-wise fit for ICSE/State schools')],
'ai-ct-lab/':[('parents-coding-robotics-school/','what parents should see from coding and robotics')],
'school-situations/':[('parents-coding-robotics-school/','showing parents real student products'),('composite-skill-lab-chandigarh/','composite skill lab support for Chandigarh schools')],
'locations/':[('composite-skill-lab-chandigarh/','composite skill lab support in Chandigarh')],
'electronics-lab-for-schools/':[('iot-lab-for-schools/','from electronics basics to IoT systems')],
'coding-curriculum-for-schools/':[('cybersecurity-for-students/','digital safety alongside coding')],
'innovation-lab-for-schools/':[('drone-lab-for-schools/','drones as the showcase layer')],

'composite-skill-lab-vendor-checklist/':[('best-composite-skill-lab-provider-bengaluru/','comparing Bengaluru providers before you sign')],
'lab-that-actually-runs/':[('how-to-choose-stem-lab-partner/','how to choose a STEM lab partner'),('locked-school-lab/','reviving a locked or unused lab')]}
# Page-2-to-Page-1 method (boss order 2026-12-22, reel method minus paid indexer):
# relevant own pages (site: keyword equivalents) link contextually to the 8 money
# targets with descriptive anchors; titles sharpened; free indexing only
# (IndexNow + sitemap lastmod). No paid indexer, no doorway/keyword stuffing.
PAGE2_LINKS={
'composite-skill-lab/':[('atl-vs-composite-skill-lab/','ATL vs composite skill lab for schools'),('composite-skill-lab-cost/','composite skill lab cost in India'),('kaushal-bodh/','Kaushal Bodh lab support for Std 6–8'),('cbse-skill-lab-deadline-2027/','the CBSE composite skill lab deadline, 22 Aug 2027')],
'locations/bengaluru/':[('atl-vs-composite-skill-lab/','ATL vs composite skill lab, explained for principals'),('composite-skill-lab-cost/','what a composite skill lab costs in India')],
'skill-lab-setup-for-schools/':[('atl-vs-composite-skill-lab/','whether an ATL replaces a composite skill lab'),('composite-skill-lab-cost/','composite skill lab cost drivers before setup'),('composite-skill-lab-equipment-list/','the composite skill lab equipment list by zone'),('cbse-skill-lab-deadline-2027/','planning setup against the 22 Aug 2027 deadline')],
'inspection-ready-skill-lab/':[('atl-vs-composite-skill-lab/','ATL and composite skill lab requirements compared'),('cbse-skill-lab-deadline-2027/','the CBSE skill lab deadline timeline')],
'best-composite-skill-lab-provider-bengaluru/':[('composite-skill-lab-cost/','composite skill lab cost in India, line by line'),('how-to-choose-stem-lab-partner/','how to choose a STEM lab partner with a scorecard'),('cbse-skill-lab-deadline-2027/','the 22 Aug 2027 CBSE deadline behind provider choice')],
'composite-skill-lab-vendor-checklist/':[('composite-skill-lab-cost/','composite skill lab cost questions to ask any vendor'),('how-to-choose-stem-lab-partner/','the STEM lab partner scorecard out of 100')],
'composite-skill-lab-equipment-list/':[('composite-skill-lab-cost/','how equipment choices drive composite skill lab cost')],
'ai-ct-lab/':[('kaushal-bodh/','Kaushal Bodh implementation for Std 6–8')],
'cbse-composite-skill-lab-requirements/':[('kaushal-bodh/','Kaushal Bodh Std 6–8 inside the composite lab')],
'coding-curriculum-for-schools/':[('kaushal-bodh/','Kaushal Bodh projects inside regular periods'),('stem-lab-for-schools/','the STEM robotics lab behind the coding curriculum')],
'stem-teacher-training/':[('kaushal-bodh/','teacher readiness for Kaushal Bodh Std 6–8'),('school-lab-utilisation-timetable/','the school lab timetable teachers actually run')],
'locations/':[('how-to-choose-stem-lab-partner/','how to choose a STEM lab partner, wherever your school is')],
'robotics-lab-for-schools/':[('stem-lab-for-schools/','the full STEM robotics lab for schools in India'),('composite-skill-lab-equipment-list/','equipment list for the composite skill lab')],
'ai-lab-for-schools/':[('stem-lab-for-schools/','AI inside a complete STEM lab for schools')],
'electronics-lab-for-schools/':[('stem-lab-for-schools/','electronics inside the STEM lab for Std 3–12')],
'innovation-lab-for-schools/':[('stem-lab-for-schools/','the STEM lab foundation under innovation projects')],
'composite-skill-lab-cost/':[('composite-skill-lab-equipment-list/','the equipment list behind every cost line')],
'stem-lab-for-schools/':[('composite-skill-lab-equipment-list/','composite skill lab equipment by zone')],
'locked-school-lab/':[('school-lab-utilisation-timetable/','a lab timetable that ends locked-room weeks')],
'lab-that-actually-runs/':[('school-lab-utilisation-timetable/','school lab utilisation, period by period')],
}
PAGE2_FORCE=set()
for _src,_items in PAGE2_LINKS.items():
    RELATED.setdefault(_src,[])
    for _t,_a in _items:
        if (_t,_a) not in RELATED[_src]: RELATED[_src].append((_t,_a))
        PAGE2_FORCE.add((_src,_t))
# Batch A (approved 2026-12-21): specified contextual anchors must render in
# Keep-planning even where the body already links the target with another anchor.

# TOP3-ARMY-WAVE1 internal links: locations index + topical pages feed new hubs; hubs feed money pages
for _src,_items in {
 'locations/':[('composite-skill-lab-tamil-nadu/','composite skill lab planning in Tamil Nadu'),('composite-skill-lab-telangana/','composite skill lab planning in Telangana'),('composite-skill-lab-kerala/','composite skill lab planning in Kerala'),('composite-skill-lab-delhi-ncr/','composite skill lab planning in Delhi NCR'),('composite-skill-lab-chennai/','the Chennai city page'),('composite-skill-lab-hyderabad/','the Hyderabad city page')],
 'composite-skill-lab-icse-state-board/':[('composite-skill-lab-tamil-nadu/','State Board and CBSE planning in Tamil Nadu'),('composite-skill-lab-kerala/','State Board and CBSE planning in Kerala')],
 'kaushal-bodh/':[('composite-skill-lab-delhi-ncr/','Kaushal Bodh planning for Delhi NCR CBSE schools'),('composite-skill-lab-tamil-nadu/','Kaushal Bodh inside a Tamil Nadu timetable')],
 'how-to-choose-stem-lab-partner/':[('composite-skill-lab-chennai/','choosing a lab partner as a Chennai school'),('composite-skill-lab-delhi-ncr/','the Delhi NCR service model, stated plainly')],
 'locked-school-lab/':[('composite-skill-lab-hyderabad/','turning Hyderabad workshops into a weekly lab')],
 'cbse-composite-skill-lab-requirements/':[('composite-skill-lab-delhi-ncr/','composite lab requirements for Delhi NCR schools')],
 'stem-teacher-training/':[('composite-skill-lab-kerala/','co-teachers alongside Kerala science faculty')],
 'composite-skill-lab-karnataka/':[('composite-skill-lab-tamil-nadu/','schools across the border in Tamil Nadu'),('composite-skill-lab-kerala/','Kerala corridor schools'),('composite-skill-lab-telangana/','Telangana schools')],
 'composite-skill-lab-chandigarh/':[('composite-skill-lab-delhi-ncr/','Delhi NCR schools on the same North India model')],
 'stem-lab-for-schools/':[('composite-skill-lab-chennai/','STEM labs for Chennai schools'),('composite-skill-lab-hyderabad/','STEM labs for Hyderabad schools')],
 'robotics-lab-for-schools/':[('composite-skill-lab-hyderabad/','robotics inside a Hyderabad composite lab'),('composite-skill-lab-chennai/','robotics inside a Chennai composite lab')],
 'skill-lab-setup-for-schools/':[('composite-skill-lab-delhi-ncr/','lab setup for Delhi NCR campuses'),('composite-skill-lab-telangana/','lab setup across Telangana')],
 'composite-skill-lab-cost/':[('composite-skill-lab-tamil-nadu/','cost planning for Tamil Nadu schools'),('composite-skill-lab-kerala/','cost planning for Kerala schools')],
 'composite-skill-lab/':[('composite-skill-lab-telangana/','composite skill labs across Telangana'),('locations/','where KRIYAAVID works, state by state')],
}.items():
    RELATED.setdefault(_src,[])
    for _t,_a in _items:
        if (_t,_a) not in RELATED[_src]: RELATED[_src].append((_t,_a))

BATCH_A_FORCE={('atl-tinkering-lab/','atl-vs-composite-skill-lab/'),('cbse-composite-skill-lab-requirements/','atl-vs-composite-skill-lab/'),('robotics-lab-for-schools/','robotics-lab-vs-composite-skill-lab/'),('composite-skill-lab/','robotics-lab-vs-composite-skill-lab/'),('composite-skill-lab/','composite-skill-lab-icse-state-board/'),('kaushal-bodh/','composite-skill-lab-icse-state-board/'),('ai-ct-lab/','parents-coding-robotics-school/'),('school-situations/','parents-coding-robotics-school/'),('locations/','composite-skill-lab-chandigarh/'),('school-situations/','composite-skill-lab-chandigarh/'),('electronics-lab-for-schools/','iot-lab-for-schools/'),('ai-lab-for-schools/','iot-lab-for-schools/')}
# Role statements (Batch A anti-cannibalisation): Bengaluru triple names its job
# (city service / provider comparison / state) with cross-links; generic cluster
# names its single job and points composite intent to the pillar. No new claims.
ROLE_LINES={
'locations/bengaluru/':"This page's job is Bengaluru city service: how a Bengaluru school sets up and runs its lab. Comparing providers first? See {rel}best-composite-skill-lab-provider-bengaluru/|choosing a provider in Bengaluru. Planning for a school elsewhere in the state? See {rel}composite-skill-lab-karnataka/|composite skill labs across Karnataka.",
'best-composite-skill-lab-provider-bengaluru/':"This page's job is provider comparison in Bengaluru: how to judge any provider, including KRIYAAVID, on documents before you sign. For city service details see {rel}locations/bengaluru/|the composite skill lab in Bengaluru; for district planning see {rel}composite-skill-lab-karnataka/|the Karnataka page.",
'composite-skill-lab-karnataka/':"This page's job is state-wide planning for Karnataka districts beyond one city. For Bengaluru city service see {rel}locations/bengaluru/|the Bengaluru page; to compare Bengaluru providers see {rel}best-composite-skill-lab-provider-bengaluru/|choosing a provider in Bengaluru.",
'stem-lab-for-schools/':"This page's job is what a complete STEM lab includes. Planning the multi-sector lab itself? Start with {rel}composite-skill-lab/|the composite skill lab guide.",
'innovation-lab-for-schools/':"This page's job is the innovation layer: student projects that go beyond routine lessons. For the full multi-sector lab behind it, see {rel}composite-skill-lab/|the composite skill lab guide.",
'skill-lab-setup-for-schools/':"This page's job is setup: installation, layout and maintenance. For what goes inside the lab and how it runs every week, see {rel}composite-skill-lab/|the composite skill lab guide.",
'lab-that-actually-runs/':"This page's job is the weekly-running model: timetable, teacher ownership and principal evidence. For the lab itself, see {rel}composite-skill-lab/|the composite skill lab guide.",
'locked-school-lab/':"This page's job is reviving a locked or unused lab you already have. Planning a new lab instead? See {rel}composite-skill-lab/|the composite skill lab guide."}
def role_html(slug,rel):
    line=ROLE_LINES.get(slug)
    if not line: return ''
    import re as _re
    line=_re.sub(r'\{rel\}([a-z0-9/-]+/)\|([^.;]+)',lambda m:f'<a href="{rel}{m.group(1)}">{m.group(2)}</a>',line)
    return f'<section><p class="lead reveal">{line}</p></section>'
def related_html(slug,rel,body):
    # Requirements page: Dec-19 verified section links the deadline page AND the
    # live page keeps its Keep-planning block — keep both (byte-identical fold-in).
    items=[(t,a) for t,a in RELATED.get(slug,[]) if t not in body or slug=='cbse-composite-skill-lab-requirements/' or (slug,t) in BATCH_A_FORCE or (slug,t) in PAGE2_FORCE]
    if not items: return ''
    links=' · '.join(f'<a href="{rel}{t}">{a}</a>' for t,a in items)
    return f'<section><div class="kicker reveal">Keep planning</div><p class="lead reveal">Next, read {links}.</p></section>'

QA_EXTRA={'composite-skill-lab/': [('What is a composite skill lab in a school?', 'A composite skill lab is one school lab where robotics, coding, AI, IoT, electronics and related skills are taught together instead of as separate subjects. KRIYAAVID sets up the lab with STEM toolkits, a Std 3–12 curriculum and trained teachers, so it runs in the normal timetable instead of staying locked.'), ('How much does a composite skill lab cost for a school?', "Cost depends on your school's size, grades covered and scope, so KRIYAAVID quotes school by school rather than publishing one price. Email kriyaavid@gmail.com for a school-specific quote and a free 20-minute demo."), ('Will a composite skill lab fit our school timetable?', 'Yes — KRIYAAVID periods are planned around your existing timetable, with trained teachers co-teaching alongside your staff. Students build level-wise projects from Std 3 to Std 12 and showcase real products each term.'), ('Do our teachers need robotics experience to run the lab?', 'No prior robotics experience is needed from your teachers. KRIYAAVID provides trained teachers who co-teach in your timetable and supports your staff with L1–L3 teacher certification, so the lab adds zero extra burden.'), ('Is a composite skill lab compulsory for CBSE schools, and by when?', "Search results citing CBSE Circulars Skill-75/2024 and Skill-13/2026 say existing affiliated schools need a composite skill lab by 22 August 2027, and fresh-affiliation schools need one before affiliation. Confirm the current circular on CBSE's official website, then plan space, teachers and timetable early with KRIYAAVID."), ('Can our existing science or computer lab become the composite skill lab?', 'Possibly, if the room allows safe group work, storage, display, power points and movement for a full class batch. Board-practical apparatus and skill-lab zones must not block each other. KRIYAAVID assesses your actual room during the demo discussion before recommending conversion, sharing or a separate lab.'), ('Which skill subjects should our school choose for the composite skill lab?', 'Choose subjects your school can genuinely staff, resource and timetable every week, covering different forms of work rather than one showcase topic. Local context, teacher skill and student interest matter more than a long equipment list. KRIYAAVID helps map robotics, coding, AI and electronics into one running Std 3–12 system.'), ('Can a small school or a school with 300 students run a composite skill lab?', 'Yes, if the lab is sized to your batches and timetable instead of copied from a large-school showcase. Smaller schools need shared toolkits, clear storage and periods every class actually receives. KRIYAAVID quotes and plans by school size, grades and scope, covering Std 3–12 level by level.'), ('What should trustees check in a composite skill lab proposal besides price?', 'Check recurring costs, consumables, teacher cover, maintenance, assessment, safety and what happens when parts break or staff change. A cheap room that stays locked is expensive. KRIYAAVID proposals should be judged as a running system: lab, toolkits, curriculum, trained teachers and visible student outcomes each term.'), ('How much space does a composite skill lab need — 400 or 600 square feet?', 'CBSE guideline summaries describe one room of at least 600 square feet for Classes 6–12, or two rooms of 400 square feet each split by stage. Confirm current CBSE specifications officially. KRIYAAVID then plans its Std 3–12 programme around your verified room, batch size and timetable.'), ('How many students can work in the lab at one time?', 'Batch size depends on room area, worktables, toolkit sharing and safe movement, not only on class strength. Every student needs a real role — building, wiring, coding or testing — not watching. KRIYAAVID plans groups and rotations around your class size so Std 3–12 students all build.'), ('How many periods a week do skill lab classes need?', 'Periods must be regular enough for students to plan, build, test and present — occasional activity days do not build skill. Exact allocation depends on board requirements, grades and your timetable. KRIYAAVID co-teaches inside agreed periods for Std 3–12, so the lab runs weekly instead of occasionally.'), ('What records should the school keep for skill lab inspections or reviews?', "Keep the timetable, class-wise project plans, attendance or usage records, tool inventory, safety roles, teacher-training records and student project evidence together. A furnished room without usage records looks unused. KRIYAAVID's running-lab model produces term showcases and project evidence across Std 3–12 that principals can show.")], 'kaushal-bodh/': [('What is Kaushal Bodh in CBSE schools?', "Kaushal Bodh is CBSE's skill-education approach that brings hands-on, vocational and technology skills into school learning. Schools should confirm the current board circular requirements for their state before planning implementation."), ('How can our school implement Kaushal Bodh in the timetable?', 'Implementation works when lab, kits, curriculum and teachers arrive together and periods sit inside the normal timetable. KRIYAAVID supports schools implementing Kaushal Bodh themes with a complete composite skill lab system for Std 3–12.'), ('Is KRIYAAVID affiliated with CBSE?', 'No — KRIYAAVID is an independent STEM and robotics education provider, not a CBSE-affiliated body. Its curriculum is designed for CBSE, ICSE and State Board schools, including Kaushal Bodh and Computational Thinking & AI themes.'), ('How much does Kaushal Bodh implementation support cost?', 'Pricing depends on school size, grades and scope, so it is quoted school by school. Email kriyaavid@gmail.com for a school-specific quote and a free 20-minute demo.'), ('Which classes does Kaushal Bodh cover?', "CBSE reporting describes Kaushal Bodh as NCERT skill-education textbooks for Classes 6, 7 and 8, implemented under Circular Skill-81/2025. Confirm current requirements on CBSE's official website. KRIYAAVID supports those themes inside its wider Std 3–12 composite skill lab, curriculum and trained-teacher system."), ('How many hours a year is Kaushal Bodh, and how are periods arranged?', 'Guidance summaries describe about 110 hours a year, roughly 160 periods, often arranged as two consecutive periods twice a week excluding examinations. Verify the current CBSE annexure for your school. KRIYAAVID helps timetable hands-on project work so Classes 6–8 complete real builds, not rushed theory.'), ('How many Kaushal Bodh projects does each student complete?', "Summaries of the CBSE guidance describe three projects per class — one each for life forms, materials and machines, and human services — totalling nine by the end of Class 8. KRIYAAVID supports project planning, building, recording and presentation so each student's work is visible and assessable."), ('Is Kaushal Bodh assessed by a board exam?', "Kaushal Bodh is described as school-based, project-led assessment rather than a high-pressure board examination, with emphasis on doing and presenting. Confirm your board's current marking instructions officially. KRIYAAVID uses observable project evidence, student explanation and showcases so progress in Classes 6–8 is clear to parents."), ('Can our school choose its own Kaushal Bodh projects?', 'Guidance summaries say each textbook offers six illustrative projects, schools choose one per form of work per class, and schools may design suitable projects using textbook guidance. Local relevance matters. KRIYAAVID helps select or design buildable projects matched to your space, materials, teachers and timetable.'), ('What is a Kaushal Mela, and why does it matter?', "A Kaushal Mela is a skill fair where students display and explain what they built, turning project work into public evidence of learning. Parents see process, teamwork and confidence, not only marks. KRIYAAVID's term showcases serve the same purpose across Std 3–12: real products, explained by students."), ('Do Kaushal Bodh projects need expensive equipment?', 'No single expensive machine defines Kaushal Bodh; projects span gardens, materials, services and technology, using resources matched to the chosen work. Planning, teacher support and materials matter more than display equipment. KRIYAAVID scopes toolkits to your projects and budget through contact-for-price discussion at kriyaavid@gmail.com.')], 'robotics-lab-for-schools/': [('What do students actually do in a school robotics lab?', 'Students design robot cars, wire circuits, write code, test, fail and build again — level by level from Std 3 to Std 12. Every project ends in a working product students can demonstrate and explain, guided by trained teachers.'), ('Which classes can use a robotics lab?', "KRIYAAVID's robotics programme covers Std 3–12, with level-wise projects: explore in Std 3–5, build in Std 6–8, create in Std 9–10 and innovate in Std 11–12. Younger students start with simple circuits and block-based thinking; senior students move to coded, sensor-driven robots."), ('Does our school need a separate room for a robotics lab?', "Space needs depend on your school's size and grades, and are assessed during the demo discussion rather than guessed here. KRIYAAVID plans the lab, toolkits, curriculum and trained teachers as one system around the space you have."), ('How much does a robotics lab for a school cost?', 'Cost depends on school size, grades and scope, so KRIYAAVID quotes school by school. Email kriyaavid@gmail.com for a school-specific quote and a free 20-minute demo.'), ('What power, internet and storage does a school robotics lab need?', 'Plan safe power points, labelled storage for kits and unfinished projects, display space, and internet only where the lesson genuinely needs it. Trailing cables and unlabelled boxes waste every period. KRIYAAVID reviews these practical details with your school so lab periods start building quickly and end safely.'), ('Is a robotics lab enough, or do students need broader skill subjects?', "Robotics is a strong entry point, but composite skill learning is broader than one robot kit. Students also need electronics, coding, data, design and real-world problem contexts. KRIYAAVID's composite model connects these inside one Std 3–12 system instead of leaving robotics as an isolated club activity."), ('Can students join robotics competitions from the school lab?', "Competitions can motivate senior students, but they should grow from weekly curriculum projects, not replace learning for the whole class. Selection, travel and entry decisions remain the school's. KRIYAAVID builds Std 3–12 design, coding and presentation skills that prepare interested students to represent their school confidently.")], 'stem-lab-for-schools/': [('What is included in a complete STEM lab for a school?', 'A complete STEM lab is more than equipment — it is hands-on toolkits, a Std 3–12 curriculum and trained teachers working as one system. KRIYAAVID combines all three so every class builds, codes and tests real projects in the timetable.'), ('Why do school STEM labs stay locked and unused?', "Labs stay locked when kits arrive without curriculum, trained teachers or timetable periods to use them. KRIYAAVID's model closes that loop — lab, toolkits, curriculum and co-teaching trainers together — so the lab actually runs every week."), ('Which boards is the STEM lab curriculum designed for?', 'The curriculum is designed for CBSE, ICSE and State Board schools, including Kaushal Bodh and Computational Thinking & AI themes. Schools should confirm current board circulars for their state.'), ('How much does a STEM lab setup cost for a school?', 'Pricing depends on school size, grades and scope and is quoted school by school. Email kriyaavid@gmail.com for a school-specific quote and a free 20-minute demo.'), ('How long does it take to set up a school STEM or robotics lab?', 'Timeline depends on room readiness, grades covered, toolkit scope and teacher scheduling, so no honest single date fits every school. Planning should start well before term begins, not after equipment arrives. Email kriyaavid@gmail.com with your grades and space; KRIYAAVID will scope setup, curriculum and co-teaching together.'), ('What recurring costs come after a STEM lab is installed?', 'Expect consumables, replacement parts, teacher time, maintenance and periodic toolkit renewal; ignoring these is how labs quietly stop. Ask every provider what is included and what is charged later. KRIYAAVID pricing is contact-for-price by school scope — email kriyaavid@gmail.com for a clear, school-specific proposal before deciding.'), ('Is STEM lab pricing per student, per class or per school?', "Pricing models differ by provider, so compare the full scope, not one headline number. KRIYAAVID quotes school by school based on student strength, grades covered, lab scope and teacher model, rather than publishing a misleading universal rate. Email kriyaavid@gmail.com for your school's quote and demo."), ('Can we start a STEM lab in phases instead of buying everything at once?', 'Yes. Start with the grades, toolkits, curriculum and teacher support that will run weekly, then expand by stage as usage proves itself. Phasing must protect timetable periods and assessment from day one. KRIYAAVID can scope a Std 3–12 pathway in stages; contact kriyaavid@gmail.com for pricing.'), ('Can one teacher handle a full class of 40 in the skill lab?', "A full class needs structured groups, rotating roles, clear storage and more than one adult's attention during building and testing. Otherwise confident students dominate and others watch. KRIYAAVID's co-teaching model supports your teacher in the room, keeping Std 3–12 groups building, coding and explaining safely."), ('How is a STEM lab different from a science lab?', 'A science lab usually verifies a known result through a set procedure. A STEM lab asks students to design something that works, test it, fail, improve and explain their choices. KRIYAAVID combines science concepts with robotics, coding, electronics and AI projects across Std 3–12, guided weekly.')], 'stem-education-india/': [('What is STEM education for school students in India?', 'STEM education teaches science, technology, engineering and mathematics through building and testing real projects, not only reading about them. KRIYAAVID brings it to Std 3–12 students through composite skill labs, STEM toolkits, curriculum and trained teachers.'), ('How does STEM education help students beyond marks?', 'Students learn to design, code, debug and present a working product — skills they can show parents and carry into future careers. Each term ends with a student showcase of real products, so progress is visible, not just reported.'), ('How can a principal start STEM education in our school?', 'Start with a free 20-minute demo to see the lab, kits, curriculum and teacher model working together. Email kriyaavid@gmail.com or comment LAB on Instagram @kriyaavid to book one; KRIYAAVID is open daily 12:00 AM–11:30 PM.'), ('How much does a STEM programme cost for a school?', 'Cost depends on school size, grades and scope, so it is quoted school by school. Email kriyaavid@gmail.com for a school-specific quote.'), ('Will lab periods disturb board-exam preparation in Std 10 and 12?', 'Senior projects should deepen concepts, coding and presentation without stealing revision time near board exams. Planning must respect your academic calendar and subject choices. KRIYAAVID sequences Std 9–12 work level-wise and term-wise, with showcases scheduled sensibly, so skill learning supports confidence rather than competing with examinations.'), ('Can lab learning connect to maths and science chapters instead of sitting separately?', "Yes — measurement, circuits, motion, data and patterns become clearer when students build and test them. Integration works when projects are mapped to grade concepts in advance, not added randomly. KRIYAAVID's Std 3–12 curriculum links hands-on projects to classroom learning while keeping a clear skill progression."), ('What is the difference between coding, robotics and AI for school students?', 'Coding is writing instructions a computer follows. Robotics makes those instructions move and sense in the physical world. AI adds systems that recognise patterns or make data-based decisions. KRIYAAVID connects all three gradually from Std 3 to Std 12 through circuits, robots, code and projects.'), ('Is robotics only for children who want to become engineers?', 'No. Robotics teaches problem-solving, teamwork, patience, design and presentation — useful in medicine, business, agriculture, design and everyday technology decisions. Early exposure keeps options open rather than forcing a career. KRIYAAVID projects from Std 3 to Std 12 connect technology to real community problems students choose.')], 'stem-kits-for-schools/': [('What STEM kits do students use from Std 3 to Std 12?', 'Toolkits are matched level by level — from first circuits in Std 3 to AI vision projects in Std 12. Each kit maps to what students at that grade can build, code and explain, inside the Std 3–12 curriculum.'), ('Are STEM kits alone enough for a school?', 'No — kits without curriculum, trained teachers and timetable periods usually end up locked in a cupboard. KRIYAAVID supplies toolkits as part of the full system: lab, curriculum, co-teaching trainers and term showcases.'), ('Can teachers without a technical background teach with these kits?', "Yes — KRIYAAVID's trained teachers co-teach in your timetable and support your staff with L1–L3 teacher certification. Your teachers carry zero extra burden while students still build real projects."), ('How much do STEM toolkits for a school cost?', 'Pricing depends on grades, student strength and scope, so it is quoted school by school. Email kriyaavid@gmail.com for a school-specific quote and a free 20-minute demo.'), ('Who maintains the kits when parts break or go missing?', 'Maintenance must be named in the proposal: inventory checks, replacement process, consumables and who pays for what. Unowned breakage is a common reason labs get locked. KRIYAAVID discusses upkeep openly during scoping, alongside curriculum and trained teachers, so your Std 3–12 lab keeps running term after term.'), ('What projects do students build in Std 3–5, 6–8, 9–10 and 11–12?', "Std 3–5 explore circuits, sequences and simple moving builds. Std 6–8 add sensors, coding and problem-based projects. Std 9–10 create coded, connected systems. Std 11–12 innovate with AI, data and capstone-style products. KRIYAAVID sequences every stage so each year's project visibly builds on the last.")], 'composite-skill-lab-icse-state-board/': [('Does the CBSE composite skill lab rule apply to ICSE and State Board schools?', 'CBSE circulars bind CBSE-affiliated schools; they do not by themselves govern ICSE or State Board schools. Those schools still gain from hands-on skill learning under NEP 2020 themes. KRIYAAVID designs its Std 3–12 lab, curriculum and teacher model for CBSE, ICSE and State Board contexts separately.')], 'lab-that-actually-runs/': [('What evidence should a principal ask for before choosing a STEM lab partner?', "Ask who teaches weekly, what each class builds term by term, how learning is assessed, and what parents will actually see. Equipment photographs alone prove nothing. KRIYAAVID's model is lab plus toolkits, Std 3–12 curriculum, trained co-teachers and term showcases, so progress is visible in student products."), ('How will we know students are actually learning in the lab?', 'Look for working products, student explanations, project records and improvement between terms — not only photographs of equipment. Assessment should observe planning, building, testing and teamwork. KRIYAAVID ends terms with student showcases across Std 3–12, giving principals and parents visible proof of what each class made.')], 'ai-ct-lab/': [('Do we need to buy new computers for AI and coding classes?', 'Not automatically. Computational thinking can begin with puzzles, patterns and existing devices, while senior AI projects need more capable machines. Audit what your school already owns before buying. KRIYAAVID plans Std 3–12 activities around available infrastructure and states clearly what, if anything, must be added.'), ('Is CT & AI compulsory in CBSE schools from Class 3?', "Reports citing CBSE Circular Acad-15/2026 describe Computational Thinking and AI for Classes 3–8 from the 2026–27 session, inside existing periods. Confirm the current circular on CBSE's official website. KRIYAAVID supports CT & AI themes hands-on across Std 3–12 with lab, curriculum and trained teachers."), ('What is computational thinking, in simple words?', 'Computational thinking means breaking a problem into parts, spotting patterns, arranging steps in order and checking what happens — before worrying about any app. It is the foundation for coding and AI. KRIYAAVID teaches it through puzzles, circuits, robots and projects from Std 3 upward, level by level.'), ('How many hours of CT & AI do Classes 3–5 and 6–8 get?', 'CBSE framework summaries describe about 50 hours a year in Classes 3–5 inside Mathematics and The World Around Us, and about 100 hours in Classes 6–8 including projects. Verify current CBSE documents officially. KRIYAAVID helps schools turn those hours into building, coding and presenting.'), ('Is there a board exam for CT & AI in Classes 3–8?', 'CT & AI in Classes 3–8 is described as school-based and formative, using puzzles, projects, practicals, journals and discussion rather than a board exam. Confirm current CBSE assessment guidance officially. KRIYAAVID assesses observable building, coding, debugging and explanation, so parents see progress without exam pressure.'), ('What AI subject options exist in Std 9–12?', "CBSE summaries list Artificial Intelligence as skill subject 417 in Classes 9–10 and 843 in Classes 11–12, with practical and project work. Subject availability depends on your school's offerings and current board rules. KRIYAAVID's Std 9–12 projects build coding, data and AI understanding through real products."), ('Can CT & AI be taught without screens for young children?', 'Yes. Young students can learn sequencing, patterns and logic with puzzles, movement, cards and simple circuits before extended screen work. Screens should be tools for making, not passive watching. KRIYAAVID balances hands-on building with age-appropriate coding across Std 3–12, guided by trained teachers in class.')], 'teacher-training/': [('Who will teach the composite skill lab if we have no specialist teacher?', 'This is the question that decides whether a lab runs. KRIYAAVID provides trained teachers who co-teach in your timetable and support your staff through L1–L3 certification, so no single specialist carries everything. Your teachers gain confidence while Std 3–12 students keep building every week.'), ('How long does teacher training for a STEM lab take?', 'Useful training is not one demonstration day; teachers need practice, lesson support and feedback while real classes run. Duration depends on starting confidence and grades covered. KRIYAAVID combines co-teaching with L1–L3 teacher certification, so your staff learn inside actual Std 3–12 periods, not only in workshops.'), ('What happens if our trained teacher leaves mid-year?', "Continuity cannot depend on one person. Curriculum, lesson plans, inventory and assessment records must stay with the school, and more than one teacher should be trained. KRIYAAVID's co-teachers plus L1–L3 staff certification spread capability, so Std 3–12 lab periods continue through normal staff changes.")], 'parents-coding-robotics-school/': [('Does learning AI mean children will use chatbots for homework?', 'No. Good AI education teaches students to question outputs, check sources, protect personal data and do their own thinking first. Chatbot copying is the opposite of computational thinking. KRIYAAVID projects require students to build, test, debug and explain their own work from Std 3 to Std 12.'), ('Will girls and boys both get equal hands-on time in the lab?', "Equal access must be designed through rotating roles: builder, coder, tester and presenter change every project, and teachers track who actually handled the kit. Watching is not participation. KRIYAAVID's co-teachers structure Std 3–12 group work so every student builds, codes and explains, not only the confident few."), ('At what age or class should a child start robotics and coding?', 'Children can start in Std 3 with sequences, simple circuits and block-based thinking matched to reading and motor skills. Starting early matters less than progressing yearly without gaps. KRIYAAVID covers Std 3–12 level by level, so beginners and advanced students both build at the right challenge.'), ('Will robotics help my child in maths and science marks?', 'Robotics makes measurement, motion, electricity, logic and data concrete, which can strengthen understanding behind maths and science topics. No honest programme guarantees marks. KRIYAAVID connects Std 3–12 projects to classroom concepts and requires students to explain their reasoning, building the thinking examinations also reward.'), ('How much screen time does school robotics involve?', 'School robotics should be mostly hands-on: building, wiring, testing and discussing, with screens used purposefully for coding and recording. That differs from passive scrolling or video watching. KRIYAAVID balances physical toolkits with age-appropriate coding across Std 3–12, supervised by trained teachers during timetable periods.'), ('My child is shy or weak in maths — can they still do well in the lab?', "Yes. Lab roles include building, testing, designing, documenting and presenting, and success comes from improving a product step by step. Many students gain confidence when their idea physically works. KRIYAAVID's trained co-teachers support Std 3–12 groups so quieter students contribute visibly and present their own work."), ('How can parents see what their child built in the STEM lab?', 'Parents should see working products and hear their child explain the problem, circuit, code and improvements — at showcases, exhibitions or school events. Photographs alone are weak evidence. KRIYAAVID ends terms with student showcases across Std 3–12, making learning visible to families and school leadership alike.')], 'atl-vs-composite-skill-lab/': [('What is the difference between an Atal Tinkering Lab and a composite skill lab?', "An Atal Tinkering Lab is a grant-funded tinkering programme for selected schools under the Atal Innovation Mission. A composite skill lab is CBSE's multi-sector skill-learning space for affiliated schools. They are different routes. KRIYAAVID is independent, claims no ATL/AIM affiliation, and runs Std 3–12 labs."), ('If our school has an ATL, do we still need a composite skill lab?', 'Do not assume one automatically satisfies the other; check current CBSE composite skill lab specifications against your existing room, subjects, timetable and records. Shared space may work if requirements genuinely overlap. KRIYAAVID can help assess usage and gaps, without claiming any ATL, AIM or CBSE affiliation.'), ('What if our school was not selected for an ATL grant?', 'Your students need not wait for a grant decision to start building. A school-funded composite skill lab with curriculum and trained teachers can begin by stage and expand. KRIYAAVID plans Std 3–12 labs school by school on contact-for-price terms; email kriyaavid@gmail.com to discuss scope.')], 'inspection-ready-skill-lab/': [('How are STEM lab projects assessed without another written exam?', 'Use simple rubrics: Did it work? Can the student explain the circuit or code? How did the team debug and improve? Individual roles must be visible inside group work. KRIYAAVID assesses building, coding, presentation and collaboration during Std 3–12 projects, alongside term showcase performance.'), ('Is the skill lab safe for young students using tools and circuits?', "Safety depends on age-matched tools, supervision, clear rules, safe power, storage and stopping when something is damaged or unclear. Young students start with simple, low-risk circuits and building. KRIYAAVID's trained co-teachers supervise Std 3–12 groups, with activities matched to each stage's readiness.")]}
# Truthful service-area per geo page (office stays Bengaluru; no local-office claim)
GEO_AREA={
'composite-skill-lab-tamil-nadu/':[{"@type":"State","name":"Tamil Nadu"},{"@type":"Country","name":"India"}],
'composite-skill-lab-chennai/':[{"@type":"City","name":"Chennai"},{"@type":"State","name":"Tamil Nadu"},{"@type":"Country","name":"India"}],
'composite-skill-lab-telangana/':[{"@type":"State","name":"Telangana"},{"@type":"Country","name":"India"}],
'composite-skill-lab-hyderabad/':[{"@type":"City","name":"Hyderabad"},{"@type":"State","name":"Telangana"},{"@type":"Country","name":"India"}],
'composite-skill-lab-kerala/':[{"@type":"State","name":"Kerala"},{"@type":"Country","name":"India"}],
'composite-skill-lab-delhi-ncr/':[{"@type":"City","name":"Delhi"},{"@type":"City","name":"Noida"},{"@type":"City","name":"Gurugram"},{"@type":"Country","name":"India"}],
'composite-skill-lab-chandigarh/':[{"@type":"City","name":"Chandigarh"},{"@type":"City","name":"Mohali"},{"@type":"Country","name":"India"}],
'composite-skill-lab-karnataka/':[{"@type":"State","name":"Karnataka"},{"@type":"Country","name":"India"}],
'locations/bengaluru/':[{"@type":"City","name":"Bengaluru"},{"@type":"State","name":"Karnataka"},{"@type":"Country","name":"India"}],
'best-composite-skill-lab-provider-bengaluru/':[{"@type":"City","name":"Bengaluru"},{"@type":"State","name":"Karnataka"},{"@type":"Country","name":"India"}],
}

def page(slug,title,desc,body,hero_h=None,hero_p=None,hero_img='new-hero-composite-lab.jpg',hero_cap='Students build. Not just study.',keywords=None,faq=None,service=True):
    keywords=keywords or ['KRIYAAVID','composite skill lab','STEM lab for schools','robotics lab','ATL tinkering lab','STEM toolkits','trained teachers','Std 3-12']
    depth=(slug.strip('/').count('/')+1) if slug else 0; rel=('../'*depth) if depth else './'
    full_title=title if 'KRIYAAVID' in title else title+' | KRIYAAVID'
    # Visible breadcrumb mirrors BreadcrumbList schema exactly (hub -> guide/money page).
    _GUIDE_SLUGS={'composite-skill-lab','stem-lab-for-schools','robotics-lab-for-schools','atl-tinkering-lab','robot-kit-for-schools','stem-kits-for-schools','ai-lab-for-schools','iot-lab-for-schools','coding-curriculum-for-schools','kaushal-bodh','innovation-lab-for-schools','3d-printing-lab-for-schools','cybersecurity-for-students','stem-teacher-training','electronics-lab-for-schools','drone-lab-for-schools','take-home-stem-kits','skill-lab-setup-for-schools','stem-education-india','free-skill-lab-demo','cbse-composite-skill-lab-requirements'}
    _CRUMB_LABEL={'catalog/':'Project Catalog','composite-lab/':'Composite Skill Lab Proposal & Compliance','ai-ct-lab/':'AI & CT Lab','teacher-training/':'Teacher Training','incubation/':'Incubation','makerspace-manager/':'Makerspace Manager','csr-partners/':'CSR & Partners','about/':'About','free-demo/':'Free Demo','contact/':'Contact','faq/':'FAQ','seo/':'Guides','composite-skill-lab-karnataka/':'Karnataka','atl-tinkering-lab-india/':'ATL in India','locations/':'Locations','locations/bengaluru/':'Bengaluru','composite-skill-lab-chandigarh/':'Chandigarh','composite-skill-lab-tamil-nadu/':'Tamil Nadu','composite-skill-lab-chennai/':'Chennai','composite-skill-lab-telangana/':'Telangana','composite-skill-lab-hyderabad/':'Hyderabad','composite-skill-lab-kerala/':'Kerala','composite-skill-lab-delhi-ncr/':'Delhi NCR','fabbay-fabrication-lab/':'FabBay Fabrication Lab'}
    _label=_CRUMB_LABEL.get(slug,title)
    crumbs=[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"}]
    _parent=None
    if slug.rstrip('/') in _GUIDE_SLUGS: _parent=('Guides','seo/')
    elif slug in ('locations/bengaluru/','composite-skill-lab-karnataka/','atl-tinkering-lab-india/','composite-skill-lab-chandigarh/','composite-skill-lab-tamil-nadu/','composite-skill-lab-chennai/','composite-skill-lab-telangana/','composite-skill-lab-hyderabad/','composite-skill-lab-kerala/','composite-skill-lab-delhi-ncr/'): _parent=('Locations','locations/')
    if _parent: crumbs.append({"@type":"ListItem","position":2,"name":_parent[0],"item":BASE+"/"+_parent[1]})
    if slug: crumbs.append({"@type":"ListItem","position":len(crumbs)+1,"name":_label,"item":f"{BASE}/{slug}"})
    crumb_html=''
    if slug:
        _items=[f'<li><a href="{rel}">Home</a></li>']
        if _parent: _items.append(f'<li><a href="{rel}{_parent[1]}">{_parent[0]}</a></li>')
        _items.append(f'<li aria-current="page">{esc(_label)}</li>')
        crumb_html='<nav class="crumbs" aria-label="Breadcrumb"><ol>'+''.join(_items)+'</ol></nav>'
    nav=''.join(f'<a href="{rel}{u}"'+(' aria-current="page"' if slug==u else '')+f'>{n}</a>' for n,u in NAV)+f'<a class="cta" href="{rel}free-demo/"'+(' aria-current="page"' if slug=='free-demo/' else '')+'>Free Demo</a>'
    graph=[{"@type":["Organization","EducationalOrganization","LocalBusiness"],"address":{"@type":"PostalAddress","addressLocality":"Bengaluru","addressRegion":"Karnataka","addressCountry":"IN"},"areaServed":{"@type":"Country","name":"India"},"openingHoursSpecification":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:30"},"@id":BASE+"/#organization","name":"KRIYAAVID","alternateName":["KRIYAAVID | STEM & Robotics","Kriyaavid"],"slogan":"BUILD THE FUTURE","email":"kriyaavid@gmail.com","url":BASE+"/","logo":{"@type":"ImageObject","url":BASE+"/assets/kriyaavid-crest.png","caption":"KRIYAAVID original circular crest"},"brand":{"@type":"Brand","name":"KRIYAAVID","slogan":"BUILD THE FUTURE"},"audience":{"@type":"EducationalAudience","educationalRole":"principal"},"description":"KRIYAAVID (spelled K-R-I-Y-A-A-V-I-D), with its office in Bengaluru, Karnataka, builds composite skill labs, STEM toolkits, curriculum and trained teachers for Std 3–12 schools in India, including Kaushal Bodh and CT & AI themes. The Lab That Actually Runs.","location":{"@type":"Place","name":"KRIYAAVID Office, Bengaluru","address":{"@type":"PostalAddress","addressLocality":"Bengaluru","addressRegion":"Karnataka","addressCountry":"IN"}},"disambiguatingDescription":"Independent composite skill lab, STEM toolkit, curriculum and trained-teacher provider for CBSE, ICSE and State Board schools, Std 3–12; office in Bengaluru, Karnataka; free 20-minute demos online for schools across India. Not affiliated with CBSE, ATL or AIM.","knowsAbout":["Composite skill labs","CBSE composite skill lab","ATL to composite skill lab transition guidance","STEM labs for schools","Robotics labs","Robot kits","AI labs for schools","IoT labs","Coding and computational thinking","Kaushal Bodh","Cybersecurity education","STEM teacher training"],"contactPoint":{"@type":"ContactPoint","email":"kriyaavid@gmail.com","contactType":"sales","areaServed":"IN","availableLanguage":["en"]},"sameAs":["https://www.instagram.com/kriyaavid/","https://www.facebook.com/kriyaavid","https://www.youtube.com/@KRIYAAVID","https://www.threads.com/@kriyaavid","https://x.com/kriyaavid","https://www.pinterest.com/kriyaavid/","https://medium.com/@kriyaavid","https://www.quora.com/profile/Kriyavid","https://www.reddit.com/user/kriyaavid/"],"openingHours":"Mo-Su 00:00-23:30","openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:30"}],"founder":{"@type":"Person","name":"Pavan H P","jobTitle":"Co-founder"},"areaServed":[{"@type":"City","name":"Bengaluru"},{"@type":"State","name":"Karnataka"},{"@type":"Country","name":"India"}],"hasOfferCatalog":{"@type":"OfferCatalog","name":"KRIYAAVID school lab services, Std 3–12, contact-for-price","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":"Composite Skill Lab Setup for Schools"}},{"@type":"Offer","itemOffered":{"@type":"Service","name":"STEM Toolkits for Schools, Std 3–12"}},{"@type":"Offer","itemOffered":{"@type":"Service","name":"Std 3–12 STEM Curriculum and Lesson Packs"}},{"@type":"Offer","itemOffered":{"@type":"Service","name":"Kaushal Bodh Lab Support, Std 6–8"}},{"@type":"Offer","itemOffered":{"@type":"Service","name":"CT & AI Lab for Schools"}},{"@type":"Offer","itemOffered":{"@type":"Service","name":"STEM Teacher Training and Co-teaching"}},{"@type":"Offer","itemOffered":{"@type":"Service","name":"Free 20-Minute Online Principal Demo"}}]}},
           {"@type":"WebSite","@id":BASE+"/#website","name":"KRIYAAVID","alternateName":"Kriyaavid","url":BASE+"/","inLanguage":"en-IN","publisher":{"@id":BASE+"/#organization"}},
           {"@type":"WebPage","@id":f"{BASE}/{slug}#webpage","name":full_title,"dateModified":PAGE_LASTMOD.get(slug,SITE_UPDATED),"description":desc,"url":f"{BASE}/{slug}","inLanguage":"en-IN","isPartOf":{"@id":BASE+"/#website"},"about":{"@id":BASE+"/#organization"},"author":{"@type":"Person","@id":BASE+"/#founder","name":"Pavan H P","jobTitle":"Co-founder, KRIYAAVID"},"primaryImageOfPage":{"@type":"ImageObject","url":BASE+"/"+og_url(hero_img),"width":1200,"height":675},"image":BASE+"/"+og_url(hero_img),"abstract":(AI_ANSWERS.get(slug,('',desc))[1])},
           {"@type":"BreadcrumbList","@id":f"{BASE}/{slug}#breadcrumb","itemListElement":crumbs}]
    if service: graph.insert(3,{"@type":"Service","@id":f"{BASE}/{slug}#service","url":f"{BASE}/{slug}","name":title,"serviceType":title,"provider":{"@id":BASE+"/#organization"},"areaServed":GEO_AREA.get(slug,[{"@type":"State","name":"Karnataka"},{"@type":"Country","name":"India"}]),"audience":{"@type":"EducationalAudience","educationalRole":"principal"}})
    if slug=='catalog/': graph.append({"@type":"ItemList","name":"KRIYAAVID 13 STEM project kits Std 3-12","numberOfItems":13,"itemListElement":[{"@type":"ListItem","position":i+1,"name":n} for i,n in enumerate(['Fridge Door-Open Smart Alarm','Programmable LED Dot-Matrix Clock','Solar Motion Street Light','Pomodoro Focus Desk Timer','Maze-Solving Line Follower','Smart Drip Irrigation Monitor','Weight-Sense Smart Pantry','Classroom Air-Quality Sentinel','Smart Household Energy Meter','Borewell Water-Level GSM Monitor','Gesture-Controlled Robotic Arm','Voice Assistant for Elders','Delivery Robot'])]})
    _qa=[(q,a) for q,a in QA_EXTRA.get(slug,[]) if q not in [x[0] for x in (faq or [])]]
    if faq or _qa: graph.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in list(faq or [])+_qa]})
    if _qa: body=body+'<section class="qa"><div class="kicker reveal">Questions principals ask</div>'+''.join(f'<h2 class="reveal">{esc(q)}</h2><p class="lead reveal">{esc(a)}</p>' for q,a in _qa)+'</section>'
    schema={"@context":"https://schema.org","@graph":graph}
    mq=''.join(f'<span>{m} <b>✦</b></span>' for m in MARQUEE)
    hero=''
    if hero_h:
        hero=f"""<div class="hero"><div class="wrap"><div>
<div class="kicker">KRIYAAVID · BUILD THE FUTURE · Std 3–12</div>
<h1>{hero_h}</h1><p>{hero_p}</p>
<a class="btn" href="{rel}free-demo/">Book a free 20-min demo →</a><a class="btn alt" href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>
<p style="font-size:.98rem;margin:2px 0 0">Free · online · no obligation · Std 3–12 curriculum map included</p>
<div class="badge-row"><span class="pill">Composite Skill Labs</span><span class="pill">STEM Toolkits</span><span class="pill">Trained Teachers</span><span class="pill">CBSE · ICSE · State Board</span></div>
</div><figure class="hero-photo"><img src="{rel}{photo_url(hero_img)}" srcset="{rel}{photo_url(hero_img)} 800w" sizes="(max-width:900px) 100vw, 560px" alt="{esc(hero_cap)}"{img_attrs(hero_img)} fetchpriority="high">
<figcaption><b>{esc(hero_cap)}</b></figcaption></figure></div></div>
<div class="marquee" aria-hidden="true"><div class="track">{mq}{mq}</div></div>"""
    body=body.replace('<div class="table-wrap">','<div class="table-wrap" tabindex="0" role="region" aria-label="Scrollable table">')
    def _ext(m):
        tag=m.group(0)
        if 'target=' in tag: return tag
        return tag[:-1]+' target="_blank"'+('' if 'rel=' in tag else ' rel="noopener noreferrer"')+'>'
    body=re.sub(r'<a href="https?://(?!vasista2277\.github\.io)[^"]+"[^>]*>',_ext,body)
    needed=set(re.findall(r'data-img="([^"]+)"',body))-{ 'kriyaavid-crest.png'}
    assert needed<=set(IMGS), (slug,needed-set(IMGS))
    body=re.sub(r'<img data-img="([^"]+)" src="[^"]+"',lambda m:f'<img data-img="{m.group(1)}" src="{rel}{photo_url(m.group(1))}" srcset="{rel}{photo_url(m.group(1))} 800w" sizes="(max-width:900px) 100vw, 640px"',body)
    # Perf 2026-12-26: bundle still generated (rollback) but NOT loaded — body img src already
    # resolves to assets/photos/*.svg, so loading it duplicated every body image at lower quality.
    # Rollback: re-add data-img-bundle="{rel}assets/img/{bundle}?v={bundle_v}" to the app.js tag.
    bundle,bundle_v=img_bundle(slug,needed)
    prefetch='' if slug=='free-demo/' else f'<link rel="prefetch" href="{rel}free-demo/">'
    kw_meta=f'' if keywords else ''
    verify='<meta name="google-site-verification" content="73xBOlEW2d31prcPwJn0dgYMV2UYkFQA8pM4TerFn-Q">' if not slug else ''
    doc=f"""<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{verify}
<title>{esc(full_title)}</title><meta name="description" content="{esc(desc)}">{kw_meta}
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large,max-video-preview:-1"><link rel="canonical" href="{BASE}/{slug}">
<meta property="og:type" content="website"><meta property="og:site_name" content="KRIYAAVID"><meta property="og:locale" content="en_IN"><meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{BASE}/{slug}"><meta property="og:image" content="{BASE}/{og_url(hero_img)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="675"><meta property="og:image:type" content="image/svg+xml"><meta property="og:image:alt" content="{esc(hero_cap)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:site" content="@kriyaavid"><meta name="twitter:title" content="{esc(full_title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{BASE}/{og_url(hero_img)}"><meta name="twitter:image:alt" content="{esc(hero_cap)}"><meta name="theme-color" content="#071633">
<meta name="referrer" content="strict-origin-when-cross-origin"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data: https://www.google-analytics.com https://www.googletagmanager.com https://i.ytimg.com https://www.facebook.com; frame-src https://www.youtube-nocookie.com https://www.youtube.com; style-src 'self' 'unsafe-inline'; script-src 'self' https://www.googletagmanager.com https://connect.facebook.net; font-src 'self' data:; connect-src 'self' https://www.google-analytics.com https://region1.google-analytics.com https://analytics.google.com https://script.google.com https://script.googleusercontent.com https://www.facebook.com https://connect.facebook.net; base-uri 'self'; form-action 'self' mailto: https://script.google.com">
<link rel="icon" type="image/svg+xml" href="{rel}assets/kriyaavid-crest.svg"><link rel="apple-touch-icon" href="{rel}assets/kriyaavid-crest.svg"><link rel="manifest" href="{rel}manifest.webmanifest">
<link rel="alternate" type="text/plain" title="KRIYAAVID llms.txt" href="{BASE}/llms.txt">
<link rel="preload" as="image" href="{rel}{photo_url(hero_img)}" fetchpriority="high"><link rel="dns-prefetch" href="https://www.googletagmanager.com"><link rel="stylesheet" href="{rel}assets/style.css?v={CSS_V}"><script src="{rel}assets/analytics.js?v={AN_V}" defer></script><noscript><style>.reveal{{opacity:1;transform:none}}</style></noscript>
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False,separators=(',',':'))}</script>{PIXEL}</head><body>
<a class="skip" href="#main">Skip to content</a>
<header><a href="{rel}" aria-label="KRIYAAVID home"><img class="crest" src="{rel}assets/kriyaavid-crest.svg" alt="KRIYAAVID crest logo" width="52" height="52" decoding="async"></a>
<a class="brand" href="{rel}">KRIYAAVID<small>BUILD THE FUTURE</small></a>
<button class="burger" aria-expanded="false" aria-controls="main-nav" aria-label="Open menu">☰</button><nav id="main-nav" aria-label="Main">{nav}</nav></header>
{hero}<main id="main" tabindex="-1" data-pagefind-body>{crumb_html}{role_html(slug,rel)}{answer_html(slug,desc)}{body}{related_html(slug,rel,body)}{situation_html(slug,rel)}</main>
<footer><div class="cols">
<div><h3>KRIYAAVID</h3><p>The Complete School Innovation Ecosystem for Std 3–12. Composite skill labs, STEM toolkits, curriculum and trained teachers — robotics, AI, IoT and cybersecurity for CBSE, ICSE and State Board schools in India.</p><p><b>BUILD THE FUTURE</b></p></div>
<div><h3>Explore</h3><p><a href="{rel}catalog/">Project Catalog</a></p><p><a href="{rel}composite-lab/">Proposal &amp; Compliance</a></p><p><a href="{rel}teacher-training/">Teacher Training</a></p><p><a href="{rel}about/">About KRIYAAVID</a></p><p><a href="{rel}faq/">FAQ</a></p><p><a href="{rel}contact/">Contact</a></p><p><a href="{rel}privacy/">Privacy &amp; Terms</a></p></div>
<div><h3>Guides</h3><p><a href="{rel}composite-skill-lab/">Composite Skill Lab</a></p><p><a href="{rel}cbse-composite-skill-lab-requirements/">CBSE Lab Requirements</a></p><p><a href="{rel}composite-skill-lab-karnataka/">Composite Lab in Karnataka</a></p><p><a href="{rel}locations/bengaluru/">Bengaluru Schools</a></p><p><a href="{rel}atl-tinkering-lab/">ATL Tinkering Lab</a></p><p><a href="{rel}composite-skill-lab-vendor-checklist/">Vendor Checklist</a></p><p><a href="{rel}best-composite-skill-lab-provider-bengaluru/">Choosing a Provider in Bengaluru</a></p><p><a href="{rel}lab-that-actually-runs/">The Lab That Actually Runs</a></p><p><a href="{rel}seo/">All guides</a></p><p>States: <a href="{rel}composite-skill-lab-karnataka/">Karnataka</a> · <a href="{rel}composite-skill-lab-tamil-nadu/">Tamil Nadu</a> · <a href="{rel}composite-skill-lab-chennai/">Chennai</a> · <a href="{rel}composite-skill-lab-telangana/">Telangana</a> · <a href="{rel}composite-skill-lab-hyderabad/">Hyderabad</a> · <a href="{rel}composite-skill-lab-kerala/">Kerala</a> · <a href="{rel}composite-skill-lab-delhi-ncr/">Delhi NCR</a> · <a href="{rel}composite-skill-lab-chandigarh/">Chandigarh</a></p></div>
<div><h3>Contact</h3><p><a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a></p><p><a href="https://www.instagram.com/kriyaavid/" target="_blank" rel="noopener noreferrer">Instagram @kriyaavid</a></p><p><a href="https://www.facebook.com/kriyaavid" target="_blank" rel="noopener noreferrer">Facebook @kriyaavid</a></p><p><a href="https://www.youtube.com/@KRIYAAVID" target="_blank" rel="noopener noreferrer">YouTube @KRIYAAVID</a></p><p><a href="https://www.threads.com/@kriyaavid" target="_blank" rel="noopener noreferrer">Threads @kriyaavid</a></p><p><a href="https://x.com/kriyaavid" target="_blank" rel="noopener noreferrer">X @kriyaavid</a></p><p><a href="https://www.pinterest.com/kriyaavid/" target="_blank" rel="noopener noreferrer">Pinterest @kriyaavid</a></p><p><a href="https://medium.com/@kriyaavid" target="_blank" rel="noopener noreferrer">Medium @kriyaavid</a></p><p><a href="https://www.quora.com/profile/Kriyavid" target="_blank" rel="noopener noreferrer">Quora @Kriyavid</a></p><p><a href="https://www.reddit.com/user/kriyaavid/" target="_blank" rel="noopener noreferrer">Reddit u/kriyaavid</a></p><p>Office: Bengaluru, Karnataka, India</p><p>Open daily 12:00 AM–11:30 PM</p><p>Contact for price — school-specific quotes.</p><p><a href="https://g.page/r/Cbtujj6_QVneEBM/review" target="_blank" rel="noopener noreferrer">Review KRIYAAVID on Google</a> — genuine customers only, please.</p></div></div>
<div class="fine">Share this page: <a href="https://wa.me/?text={full_title}%20{BASE}/{slug}" target="_blank" rel="noopener noreferrer">WhatsApp</a> · <a href="https://www.facebook.com/sharer/sharer.php?u={BASE}/{slug}" target="_blank" rel="noopener noreferrer">Facebook</a> · <a href="https://twitter.com/intent/tweet?text={full_title}&amp;url={BASE}/{slug}" target="_blank" rel="noopener noreferrer">X</a> · <a href="https://pinterest.com/pin/create/button/?url={BASE}/{slug}&amp;description={full_title}" target="_blank" rel="noopener noreferrer">Pinterest</a><br>This site uses Google Analytics and Meta Pixel to understand visits. Photography is illustrative of KRIYAAVID lab programmes. Board requirements: confirm the current circular for your board. © KRIYAAVID — BUILD THE FUTURE.</div></footer>
<div class="sticky-cta"><a class="a" href="{rel}free-demo/">Free Demo</a><a class="b" href="mailto:kriyaavid@gmail.com">Email Us</a></div>
<script src="{rel}assets/app.js?v={JS_V}" defer></script>
</body></html>"""
    path=os.path.join(ROOT,slug,'index.html') if slug else ROOT+'/index.html'
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'w').write(doc)
    return slug

def cards(items,rel='./'):
    return '<div class="grid">'+''.join(f'<article class="card reveal"><div class="num">{i+1:02d}</div><h3>{t}</h3><p>{d}</p>{l}</article>' for i,(t,d,l) in enumerate(items))+'</div>'
def fig(rel,img,cap):
    return f'<figure class="reveal"><img data-img="{img}" src="{rel}assets/{img}" alt="{esc(cap)}"{img_attrs(img)} loading="lazy" decoding="async"><figcaption>{esc(cap)}</figcaption></figure>'
def gallery(rel,items):
    return '<div class="gallery">'+''.join(f'<figure class="reveal{" wide" if w else ""}"><img data-img="{img}" src="{rel}assets/{img}" alt="{esc(t)} — {esc(d)}"{img_attrs(img)} loading="lazy" decoding="async"><figcaption><b>{esc(t)}</b>{esc(d)}</figcaption></figure>' for img,t,d,w in items)+'</div>'
def cta_dark(rel='./',h='Your lab should never stay locked.'):
    return f"""<section class="dark reveal"><div class="kicker">Free 20-minute demo</div><h2>{h}</h2>
<p class="lead" style="color:#e7dfca">See the composite skill lab, Std 3–12 curriculum map and trained-teacher model working as one loop. Email <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> or comment <b>LAB</b> on Instagram <a href="https://www.instagram.com/kriyaavid/" target="_blank" rel="noopener noreferrer">@kriyaavid</a>.</p>
<p style="color:#e7dfca">Free 20 minutes · online · no obligation · Std 3–12 curriculum map included.</p><a class="btn" href="{rel}free-demo/">Book my free demo →</a><a class="btn alt" href="mailto:kriyaavid@gmail.com?subject=Free%20Skill%20Lab%20Demo%20—%20KRIYAAVID">Email kriyaavid@gmail.com</a></section>"""
FAQ_STD=[('What is KRIYAAVID?','KRIYAAVID builds composite skill labs for schools in India — the lab, STEM toolkits, Std 3–12 curriculum and trained teachers working as one system for robotics, AI, IoT and cybersecurity.'),
('Which classes does KRIYAAVID cover?','Std 3–12: Explorer in Std 3–5, Builder in Std 6–8, Innovator in Std 9–10, Founder in Std 11–12.'),
('Which boards is it designed for?','CBSE, ICSE and State Board schools, including Kaushal Bodh and Computational Thinking & AI themes. Confirm your board’s current circular.'),
('Do teachers need prior robotics experience?','No. KRIYAAVID trained teachers co-teach in your timetable with KRIYAAVID L1–L3 internal certification, so your staff need no extra periods.'),
('How much does it cost?','Pricing depends on school size, grades and scope. Contact kriyaavid@gmail.com for a school-specific quote and free demo.'),
('How does a principal book a demo?','Email kriyaavid@gmail.com or comment LAB on Instagram @kriyaavid. Open daily 12:00 AM–11:30 PM.'),('Which areas does KRIYAAVID serve?','Office in Bengaluru, Karnataka. Demos run online for schools across India; campus visits are arranged on request.'),('How long does setup take?','Timeline depends on room readiness, sections and scope, and is confirmed in your itemised proposal after the space audit — planned around your timetable so periods start on schedule.')]
def faq_html(faq=FAQ_STD):
    return '<section class="reveal"><div class="kicker">Questions, answered straight</div><h2>Principals ask. We answer.</h2>'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)+'</section>'

# Page-specific FAQs (2026-12-18): FAQ_STD stays on home only; each main page answers its own intent.
PAGE_FAQS={
'catalog/':[('What is in the 13-project catalog?','Thirteen term-wise STEM builds from foundation to capstone — smart alarm, LED clock, solar street light, line follower, drip-irrigation monitor, energy meter, robotic arm, voice assistant and delivery robot — each with BOM, wiring, code and safety sheet.'),
('Are kits reusable across batches?','Yes. Toolkits are organised for repeated timetabled use with labelled trays, storage, charging and termly audits, so the same kit serves batch after batch.'),
('Which grades is each project mapped to?','Projects are levelled across Std 3–12: Explorer (Std 3–5), Builder (Std 6–8), Innovator (Std 9–10) and Founder (Std 11–12), matched to age and lesson.'),
('How is catalog pricing shared?','Contact for price: email kriyaavid@gmail.com with grades and student strength for a school-specific quote. No one-size published price.'),('Can projects go home with students?','Yes — take-home sequences let families see the working device, while the school set stays organised for the next batch. See the take-home STEM kits guide for how that runs.')],
'ai-ct-lab/':[('What do students play in the AI & CT Lab?','Playable computational-thinking games — patterns, binary, robot steps and logic — that teach sequencing, decomposition and data thinking before students build real devices.'),
('Does it need install or accounts?','No install and no account for the browser games. In school, the same concepts continue with toolkits, robotics and trained teachers in regular periods.'),
('How does it progress Std 3–12?','Block coding and logic games in junior bands, Python and data projects in middle school, then applied AI, vision and capstone products for seniors.'),
('How does it link to Kaushal Bodh / CT & AI?','Games and lesson packs map to Kaushal Bodh (Std 6–8) and the CT & AI curriculum (Std 3–8) inside the timetable. Confirm your board’s current circular.'),('Which classes are CT & AI for?','CBSE Computational Thinking & AI runs Classes 3–8 from session 2026-27. KRIYAAVID maps games and builds to it, then extends Std 9–12 into Python, AI projects and capstones inside our Std 3–12 programme. Confirm the latest CBSE circular.'),('Can parents try the games at home?','Yes — the browser games need no install or account, so families can see the thinking skills students then apply to real devices in school periods.'),('How many CT & AI hours should we timetable?','Planning guidance referencing Acad-15/2026 (CT & AI Curriculum Framework; resource books in Acad-18/2026): about 50 hours a year for Std 3–5 and about 100 hours a year for Std 6–8, mapped into regular periods with lesson packs and trained co-teachers, then extended into Std 9–12 AI projects inside our Std 3–12 programme. Confirm the latest CBSE circular.'),('What is Acad-15/2026?','CBSE Circular Acad-15/2026 (1 April 2026) launched the CT & AI Curriculum Framework for Classes 3–8, with suggested time of 50 hours a year in Std 3–5 and 100 hours a year in Std 6–8; student and teacher resource books followed in Acad-18/2026. Confirm the latest CBSE circular for your school.')],
'teacher-training/':[('What are L1–L3?','L1 makes a teacher confident to run guided builds. L2 adds coding, sensors and project mentoring. L3 prepares faculty to lead showcases, competitions and the lab timetable independently.'),
('Who can join the academy?','Science, maths, computer and skill-subject teachers from Std 3–12 schools — no prior robotics experience needed.'),
('Is training hands-on in a real lab?','Yes. Small cohorts build with the exact kits students will use, practise debugging, and co-teach real periods with KRIYAAVID teachers.'),
('What happens after certification?','Your teachers lead periods with lesson packs and termly reviews, so the lab keeps running without depending on one person.'),('What teacher does a composite skill lab need?','A trained teacher in the room every timetabled period. KRIYAAVID co-teachers run periods alongside your faculty, who certify through KRIYAAVID internal L1–L3 levels — so the lab never depends on one person or stays locked. Std 3–12 programme; composite lab mandate Std 6–12. CBSE/ICSE/State Board.'),('How is training scheduled around school hours?','In small cohorts planned around your timetable, with co-teaching in real Std 3–12 periods — training never asks a school to stop classes to learn how to run them.'),('Can our existing teachers join without a robotics background?','Yes. L1 starts with lab safety, circuits and block coding; science, maths, computer and skill-subject teachers progress at bench level, hands-on.')],
'incubation/':[('What does the incubation pipeline include?','Idea, prototype, testing, showcase and community scale — students cost, brand and pitch a working device to principals, parents and panels.'),
('Which students is it for?','Std 3–12, level by level: guided builds for juniors, problem-first products for middle school, capstone ventures for seniors.'),
('What do students showcase?','Working devices with evidence — test data, failure logs and iteration — not project files.'),
('How does a school start?','Book a free 20-minute demo by emailing kriyaavid@gmail.com; we map grades, space and timetable first.')],
'makerspace-manager/':[('What is My Lab?','The makerspace workspace where benches and machines are booked, builds are tracked step by step, and student portfolios grow term by term.'),
('How are benches booked and safety-gated?','Benches, printers and machines are reserved by period, and certifications gate machine use — safety before speed, always.'),
('What evidence do principals and parents see?','Photos, code, test data and showcase records for every build — progress you can show at PTM.'),
('Does it work with an existing lab?','Yes. My Lab sits inside your existing or new composite lab and tracks the same benches students build on.')],
'csr-partners/':[('How can CSR fund a school lab?','Adopt-a-lab, kit grants, expo sponsorship, mentor hours or cluster adoption — structured so cost never falls on government-school students.'),
('What can partners fund?','The full closed loop: lab setup, STEM toolkits, Std 3–12 curriculum, trained teachers and showcases.'),
('How is impact reported?','Termly reporting on devices shipped, lab hours booked, teacher certification and student showcases.'),
('Which schools are prioritised?','Government and underserved schools, Karnataka and South India first, across India on enquiry.')],
'about/':[('What is KRIYAAVID?','KRIYAAVID builds composite skill labs for schools in India — the lab, STEM toolkits, Std 3–12 curriculum and trained teachers working as one system for robotics, AI, IoT and cybersecurity.'),
('Where does KRIYAAVID work?','Our office is in Bengaluru, Karnataka. Karnataka and South India first, including Bengaluru, Davanagere, Shivamogga, Chikkamagaluru and Chitradurga, and schools across India on enquiry. Demos start online.'),
('What does BUILD THE FUTURE mean?','Students move from technology consumers to creators: design it, build it, code it, test it, pitch it.'),
('How do schools start?','Email kriyaavid@gmail.com or comment LAB on Instagram @kriyaavid for a free 20-minute demo. Open daily 12:00 AM–11:30 PM.')],
'seo/':[('Which guide should a principal read first?','Start with the composite skill lab guide, then the CBSE requirements guide for space, equipment and timeline — together they cover the decision.'),
('Where are Karnataka and Bengaluru pages?','The Karnataka page covers districts including Davanagere, Shivamogga, Chikkamagaluru and Chitradurga; the Bengaluru page covers city zones. Both link from the locations hub.'),
('What does a composite skill lab cost?','School-specific BOQ after a free demo — student strength, grades, room readiness, zones and teacher model decide it. Contact kriyaavid@gmail.com for price.'),
('How do I book the free demo?','Email kriyaavid@gmail.com or comment LAB on Instagram @kriyaavid. Twenty minutes, online, no obligation.')],
}
FREE_DEMO_FAQ=[('How long is the demo?','20 minutes, online, with your principal team.'),
('What will we see?','The composite lab, the Std 3–12 curriculum map and the trained-teacher model, working as one loop.'),
('What does it cost?','The demo is free. Lab pricing is school-specific and shared as an itemised BOQ afterwards — contact kriyaavid@gmail.com for price.')]
FAQ_HUB=[('What is a composite skill lab?','One timetable-ready space where Std 3–12 students build across robotics, electronics, AI, IoT, 3D printing and digital safety, with toolkits, curriculum and trained teachers as one system.'),
('How much space does it need?','Plan around 600 sq ft, or 2×400 sq ft where the board framework allows. Confirm your board’s current circular; we map the layout to the room you have.'),
('What is the CBSE timeline?','Schools are planning toward 22 August 2027 in current CBSE skill-education guidance. Confirm the latest circular for your school.'),
('How much does it cost?','School-specific BOQ after a free demo; contact kriyaavid@gmail.com for price. No one-size published price.'),
('Who teaches in the lab?','Trained KRIYAAVID co-teachers plus KRIYAAVID L1–L3 internal certification for your existing faculty, so the lab never stays locked.'),
('Which boards and classes?','Std 3–12, CBSE / ICSE / State Board, including Kaushal Bodh and CT & AI themes.'),
('Do you serve our city?','Karnataka service areas including Bengaluru, Mysuru, Hubballi, Mangaluru, Belagavi, Davanagere, Ballari, Kalaburagi, Shivamogga, Tumakuru, Chikkamagaluru and Chitradurga; across South India / India on enquiry. Our office is in Bengaluru, Karnataka; demos start online and campus visits are arranged on request.'),
('How do we start?','Email kriyaavid@gmail.com or comment LAB on Instagram @kriyaavid for a free 20-minute demo.'),('What is the CBSE composite skill lab deadline?','Schools already affiliated to CBSE must establish the lab by 22 August 2027 (Circular Skill-13/2026, following Skill-75/2024). Schools seeking fresh affiliation need it as a prerequisite. Confirm the latest CBSE circular for your school.'),('Which classes are Kaushal Bodh for?','Kaushal Bodh is the CBSE Std 6–8 skill-education subject (mandatory in Classes VI–VIII from 2026-27). KRIYAAVID supports it inside our Std 3–12 programme, and serves ICSE and State Board schools with equivalent skill-education planning. Confirm your board’s current circular.')]

# ================= HOME =================
home=f"""
<section aria-label="KRIYAAVID at a glance" style="padding:44px 0 10px"><div class="trust-strip reveal">
<div><b>Std 3–12</b><span>four grade bands, one pathway</span></div>
<div><b>CBSE · ICSE · State</b><span>Kaushal Bodh &amp; CT–AI themes</span></div>
<div><b>Bengaluru office</b><span>office in Bengaluru; demos online across India</span></div>
<div><b>Free 20-min demo</b><span>online, no obligation — kriyaavid@gmail.com</span></div>
<div><b>Open daily</b><span>12:00 AM–11:30 PM</span></div></div>
<p><small>Specifications, not customer claims — judge us in the free demo.</small></p></section>
<section><div class="split"><div class="reveal"><div class="kicker">01 · The problem</div>
<h2>A lab that stays locked teaches nothing.</h2>
<p class="lead">Boxes stay locked. Periods get cancelled. The budget sleeps in a corner. A lab without a trained teacher is just expensive furniture — and students remain technology consumers, not creators.</p>
<p>KRIYAAVID fixes the whole system at once: <b>composite skill lab + STEM toolkits + Std 3–12 curriculum + trained teachers</b>, running inside your normal timetable for CBSE, ICSE and State Board schools.</p>
<a class="btn dark-btn" href="composite-skill-lab/">See the lab blueprint →</a></div>
{fig('./','06-teacher-students-robotics-table.jpg','Teacher and students building robotics together')}</div></section>

<section><div class="kicker reveal">02 · One closed loop</div><h2 class="reveal">Lab. Kits. Curriculum. Teachers.<br>Working as one.</h2>
<div class="loop">
<div class="step reveal"><b>Design it</b>Students sketch, measure and plan a real device for a named user.</div>
<div class="step reveal"><b>Build it</b>Robot kits, circuits, sensors and 3D fabrication — hands on, every period.</div>
<div class="step reveal"><b>Code it</b>Block coding to Python, AI, IoT and cybersecurity, level by level.</div>
<div class="step reveal"><b>Test it</b>Fail, debug, rebuild. Evidence documented like young engineers.</div>
<div class="step reveal"><b>Pitch it</b>Cost it, brand it, showcase it to principals and parents.</div></div>
<div class="stats">
<div class="stat reveal"><b>Std 3–12</b>four grade bands, one pathway</div>
<div class="stat reveal"><b>13</b>project builds in the catalog</div>
<div class="stat reveal"><b>600 sq ft</b>composite lab planning standard*</div>
<div class="stat reveal"><b>No extra</b>periods for your teachers</div></div>
<p><small>*Or 2×400 sq ft where the board framework allows. Confirm your board’s current circular.</small></p></section>

<section><div class="kicker reveal">03 · What's inside</div><h2 class="reveal">Six parts. One place.</h2>
<p class="lead reveal">Everything KRIYAAVID does, in the order a school will meet it.</p>
{cards([
('Project toolkits','Complete STEM builds — smart irrigation, energy meter, voice assistant, robotic arm. Parts, wiring and code in every kit.','<a href="catalog/">Browse the catalog →</a><p><b>Contact for price</b></p>'),
('CT & AI, hands-on','Computational thinking and AI taught by building: devices that see, sense and report back, plus browser-playable games.','<a href="ai-ct-lab/">Enter the AI & CT Lab →</a><p><b>Contact for price</b></p>'),
('Composite Skill Lab','The full lab, engineered: benches, zones, safety and storage, sized to the board framework, planned inspection-ready.','<a href="composite-skill-lab/">Lab blueprint →</a><p><b>Contact for price</b></p>'),
('Teacher training','KRIYAAVID L1–L3 internal certification with co-teaching, so a school does not open a lab without a trained teacher planned.','<a href="teacher-training/">Teacher academy →</a><p><b>Contact for price</b></p>'),
('My Lab workspace','Every build tracked step by step — evidence, portfolio and progress for students and faculty.','<a href="makerspace-manager/">Makerspace manager →</a><p><b>Contact for price</b></p>'),
('Incubation pipeline','Idea → prototype → testing → showcase. Working devices shown to principals, parents and panels.','<a href="incubation/">Incubation →</a><p><b>Contact for price</b></p>')])}</section>

<section><div class="kicker reveal">How it works</div><h2 class="reveal">Three steps to a lab<br>that runs every week.</h2>
<div class="loop">
<div class="step reveal"><b>1 · See it free</b>Book a free 20-minute online demo. See the lab, Std 3–12 curriculum map and trained-teacher model working as one loop — no obligation.</div>
<div class="step reveal"><b>2 · Plan your room &amp; BOQ</b>We audit your space, sections and existing kits, then share an itemised, school-specific proposal. Contact for price — never a one-size package.</div>
<div class="step reveal"><b>3 · Run it in your timetable</b>Setup, toolkits, curriculum and co-teachers in weekly periods, while your faculty certify through KRIYAAVID internal L1–L3 levels. Evidence every term, showcase every year.</div></div>
<p class="reveal" style="margin-top:24px"><a class="btn dark-btn" href="free-demo/">Start with the free demo →</a></p></section>

<section><div class="kicker reveal">04 · Grade bands</div><h2 class="reveal">From first circuit to founder.</h2>
<div class="tabs" role="tablist">
<button role="tab" id="tab-g1" aria-selected="true" aria-controls="g1">Std 3–5 · Explorer</button>
<button role="tab" id="tab-g2" aria-selected="false" aria-controls="g2">Std 6–8 · Builder</button>
<button role="tab" id="tab-g3" aria-selected="false" aria-controls="g3">Std 9–10 · Innovator</button>
<button role="tab" id="tab-g4" aria-selected="false" aria-controls="g4">Std 11–12 · Founder</button></div>
<div class="tabpanel" role="tabpanel" id="g1" aria-labelledby="tab-g1"><h3>Explorer — wonder, wired</h3><p>Circuits, simple machines, block coding and first robot builds. Homework that moves, confidence parents can see.</p></div>
<div class="tabpanel" role="tabpanel" id="g2" aria-labelledby="tab-g2" hidden><h3>Builder — robotics & sensors</h3><p>Robot cars, IoT models, Kaushal Bodh projects, CT & AI foundations and Python basics.</p></div>
<div class="tabpanel" role="tabpanel" id="g3" aria-labelledby="tab-g3" hidden><h3>Innovator — products, not files</h3><p>AI, automation, 3D fabrication, data and product design — costed, branded and pitched.</p></div>
<div class="tabpanel" role="tabpanel" id="g4" aria-labelledby="tab-g4" hidden><h3>Founder — capstone & careers</h3><p>Edge AI, cybersecurity, capstone products, incubation and future-career pathways in STEM.</p></div></section>

<section><div class="kicker reveal">Inside the lab</div><h2 class="reveal">Real benches. Real builds.<br>Real skills.</h2>
<p class="lead reveal">What a skill period actually looks like — measuring, wiring, coding, printing and growing, with a trained teacher in the room.</p>
<p class="reveal"><small>Illustrative photography of lab programmes — not claimed as our own students.</small></p>
{gallery('./',[
('18-student-microscope-lab.jpg','Observe & measure','Microscopy and glassware teach careful observation — the first step of every engineering project.',0),
('21-student-soldering-circuit.jpg','Wire & solder safely','Electronics benches with magnifiers, safety routines and adult supervision for precision work.',0),
('22-breadboard-wires-closeup.jpg','Prototype circuits fast','Breadboards let students test an idea in minutes, debug it, and only then make it permanent.',0),
('23-girls-coding-laptop.jpg','Code together','Pair programming and team debugging — coding as a social, creative subject for every student.',1),
('25-3d-printing-precision.jpg','Print real parts','FabBay 3D printing turns a CAD sketch into a part students can hold, test and improve.',0),
('26-hydroponics-greenhouse-india.jpg','Grow with data','IoT greenhouse projects link sensors, water and plant growth to real Indian farming problems.',0),
('29-students-presenting-science.jpg','Present & defend','Every build ends with students explaining their evidence — confidence parents see at PTM.',0),
('19-solar-panels-closeup.jpg','Energy, hands-on','Solar and energy-meter builds connect physics to the electricity bill at home.',0)])}</section>

<section><div class="kicker reveal">Proof, not promises</div><h2 class="reveal">Judge any lab partner<br>by evidence.</h2>
<p class="lead reveal">KRIYAAVID does not publish star ratings or testimonials it cannot evidence, and photography on this site is illustrative of lab programmes — not claimed as our own students. Here is the proof you can check before you decide:</p>
{cards([
('Watch the builds','Reels of locked labs, homework that moves and consumers becoming builders — send one to your principal.','<a href="https://www.instagram.com/kriyaavid/" target="_blank" rel="noopener noreferrer">Instagram @kriyaavid →</a>'),
('Use the inspection checklist','Layout, equipment list, curriculum map, trained teachers, safety routines and student evidence — the same checklist we plan against.','<a href="inspection-ready-skill-lab/">Inspection-ready checklist →</a>'),
('See it live, free','Twenty minutes online: lab, curriculum map and teacher model, with your questions answered straight.','<a href="free-demo/">Book the free demo →</a>')])}
<p class="reveal">When partner schools give permission, named reviews and case stories will appear here with school, city and scope. Until then, no invented proof — ever.</p></section>

<section><div class="kicker reveal">The KRIYAAVID difference</div><h2 class="reveal">The Lab That Actually Runs.</h2>
<p class="lead reveal">Other vendors sell boxes, rooms or screens. KRIYAAVID sells a running lab — lab, kits, Std 3–12 curriculum and trained teachers as one system, with student products and principal evidence every term. <b>BUILD THE FUTURE: where students build, pitch and prove.</b></p>
{cards([('Lab Never Locked Charter','A one-page commitment in every proposal: weekly timetabled periods, a named trained teacher, consumables planned, and a usage log — so the lab never becomes expensive furniture.','<a href="lab-that-actually-runs/">Read the Charter →</a>'),
('Principal Evidence Pack','Every month, one page for the principal: sessions run, classes covered, student products built and the next plan. No inflated claims — evidence you can show management and parents.','<a href="lab-that-actually-runs/">What the Pack contains →</a>'),
('Student Product + Pitch Day','Each term ends with working products, not project files. Students present, explain their evidence and answer questions against a published rubric — confidence parents can see.','<a href="lab-that-actually-runs/">How Pitch Day runs →</a>'),
('Std 3–12 Progression Map','One pathway, band by band: Std 3–5 tangible, screen-light builds; Std 6–8 modular robotics and sensors; Std 9–12 Python, AI and automation capstones.','<a href="lab-that-actually-runs/">See the progression →</a>')])}
<p class="reveal" style="margin-top:24px"><a class="btn dark-btn" href="lab-that-actually-runs/">How the running lab works →</a></p></section>

<section><div class="kicker reveal">Packages &amp; pricing</div><h2 class="reveal">Contact for price —<br>itemised, never one-size.</h2>
<p class="lead reveal">There is no honest single price for a composite skill lab. Your quote is an itemised BOQ built from five drivers, shared after the free demo and space audit.</p>
<div class="spec-grid">
<div class="spec reveal"><h3>Included in the loop</h3><p>Lab design &amp; setup planning · STEM toolkits · Std 3–12 curriculum &amp; lesson packs · trained co-teachers + L1–L3 faculty certification · showcases &amp; evidence.</p></div>
<div class="spec reveal"><h3>Quoted line by line</h3><p>Space readiness · equipment zones &amp; quantities · sections covered · teacher model · consumables &amp; maintenance terms.</p></div>
<div class="spec reveal"><h3>Not hidden, not invented</h3><p>No published “starting from” figure we cannot honour for your school. Email <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> for price with grades and student strength.</p></div></div>
<p class="reveal" style="margin-top:24px"><a class="btn dark-btn" href="composite-skill-lab-cost/">What drives lab cost →</a><a class="btn dark-btn" href="free-demo/">Get my itemised quote →</a></p></section>
{faq_html()}
<section><div class="split">{fig('./','12-3d-printer-workshop.jpg','3D printing and digital fabrication in the FabBay')}
<div class="reveal"><div class="kicker">05 · Walk the lab</div><h2>Seven stops. One sight-line.</h2>
<p class="lead">Entry gallery of documented builds, composite benches, FabBay rapid prototyping, electronics and soldering, faculty studio, the first-power moment, and the incubation pod.</p>
<p><b>Zone A</b> Physics & measurement · <b>Zone B</b> Electronics & prototyping · <b>Zone C</b> Precision machines, adult-supervised · <b>Safety</b> PPE, extraction, e-stops across every zone.</p>
<a class="btn dark-btn" href="composite-skill-lab/">Composite skill lab guide →</a></div></div></section>

<section><div class="kicker reveal">06 · For government schools & CSR</div><h2 class="reveal">A funded route for government schools.</h2>
{cards([('What the school gets','Lab access, teacher training, take-home builds, student workspaces and a showcase stage — cost never falls on the student.',''),
('Who carries the cost','CSR partners: adopt-a-lab, kit grants, expo sponsorship, mentor hours, cluster adoption, termly reporting.','<a href="csr-partners/">CSR & Partners →</a>'),
('How a school applies','One email with your school profile — affiliation, grades, available space. We return the structure mapped to your board.','<a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com →</a>')])}</section>

<section class="dark reveal"><div class="kicker">07 · Watch</div><h2>Locked labs. Homework that moves.<br>Consumers → builders.</h2>
<p class="lead" style="color:#e7dfca">Watch KRIYAAVID reels, send one to your principal, and comment <b>LAB</b> for a free demo.</p>
<a class="btn" href="https://www.instagram.com/kriyaavid/" target="_blank" rel="noopener noreferrer">Instagram @kriyaavid</a><a class="btn alt" href="https://www.facebook.com/kriyaavid" target="_blank" rel="noopener noreferrer">Facebook @kriyaavid</a></section>

<section><div class="kicker reveal">08 · Guides for school leaders</div><h2 class="reveal">Start with the question<br>your school is asking.</h2>
<p class="lead reveal">Practical guides written for principals and teachers — what to build, how it runs in the timetable, and what to check before you invest.</p>
{cards([
('Planning a composite skill lab','Space, zones, safety, equipment and the teacher model — the complete blueprint in one place.','<a href="composite-skill-lab/">Composite skill lab guide →</a>'),
('Robotics & robot kits','How classroom robotics progresses from first builds in Std 3 to autonomous systems in Std 12.','<a href="robotics-lab-for-schools/">Robotics lab guide →</a>'),
('ATL & tinkering labs','Turn an existing tinkering space into a lab students use every week, not once a term.','<a href="atl-tinkering-lab/">ATL vs composite skill lab →</a>'),
('AI, coding & IoT','Block coding to Python, applied AI and sensor projects mapped across every grade band.','<a href="ai-lab-for-schools/">AI lab guide →</a>'),
('Kaushal Bodh & CT–AI','How skill-education themes fit into regular periods without extra periods for your teachers.','<a href="kaushal-bodh/">Kaushal Bodh Std 6–8 guide →</a>'),
('Teacher training','KRIYAAVID L1–L3 internal certification and co-teaching, so no lab ever opens with an untrained teacher.','<a href="stem-teacher-training/">In-school STEM teacher training →</a>'),
('Choosing a provider in Bengaluru','No official ranking exists — compare providers on curriculum, teacher model, evidence and support before you sign.','<a href="best-composite-skill-lab-provider-bengaluru/">Compare Bengaluru skill lab providers →</a>')])}
<p class="reveal" style="margin-top:26px"><a class="btn dark-btn" href="seo/">Browse all guides →</a></p></section>
{cta_dark('./')}
"""
page('','Composite Skill Labs & STEM Kits Std 3–12',
'What is a composite skill lab, and who runs it weekly? KRIYAAVID, Bengaluru: lab + STEM toolkits + Std 3–12 curriculum + trained teachers. Contact for price.',
home,'A composite skill lab for Std 3–12 that <em>runs every week.</em>',
'KRIYAAVID builds and runs composite skill labs for CBSE, ICSE and State Board schools: lab, STEM toolkits, curriculum and trained teachers as one timetable system. Office in Bengaluru, Karnataka; free 20-minute demo online, anywhere in India — contact for price.',
keywords=['KRIYAAVID','composite skill lab','STEM lab for schools','robot kit','ATL tinkering lab','robotics lab','AI lab for schools','STEM toolkits','trained teachers','Std 3-12'],faq=FAQ_STD)

# ================= MAIN PAGES =================
kits=[('Fridge Door-Open Smart Alarm','Foundation','1 wk'),('Programmable LED Dot-Matrix Clock','Foundation','2 wks'),('Solar Motion Street Light','Foundation','3 wks'),('Pomodoro Focus Desk Timer','Field','1 wk'),('Maze-Solving Line Follower','Field','2 wks'),('Smart Drip Irrigation Monitor','Field','3 wks'),('Weight-Sense Smart Pantry','Systems','3 wks'),('Classroom Air-Quality Sentinel','Systems','3 wks'),('Smart Household Energy Meter','Systems','4 wks'),('Borewell Water-Level GSM Monitor','Capstone','4 wks'),('Gesture-Controlled Robotic Arm','Capstone','5 wks'),('Voice Assistant for Elders','Capstone','5 wks'),('Delivery Robot','Showcase','3 wks')]
body='<section><div class="kicker reveal">The catalog — 13 open builds</div><h2 class="reveal">Planned like a curriculum,<br>not picked like toys.</h2><p class="lead reveal">Each sequence is one term: builds in deliberate order, complexity rising, every device ending at a named real user. BOM, wiring and code in every kit. Contact <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> for price.</p>'+cards([(n,f'{band} · {dur} · Std 3–12 pathway. Complete build with guide, wiring diagram, code and safety sheet.',f'<span class="pill" style="color:var(--burg2);border-color:var(--gold)">{band}</span>') for n,band,dur in kits])+'</section>'+fig('../','04-student-robot-proud.jpg','Student proud of a finished robot project')+'<section><div class="kicker reveal">Builds in the real world</div><h2 class="reveal">From kit to working device.</h2>'+gallery('../',[
('19-solar-panels-closeup.jpg','Solar Motion Street Light','Panels, batteries and light sensors — clean energy students can measure.',0),
('17-drone-flight-blue-sky.jpg','Drone & robotics club builds','Flight, control and safety routines, progressed level by level.',0),
('27-greenhouse-plant-check.jpg','Smart Drip Irrigation Monitor','Soil, water and plant health checked with live sensor data.',0),
('28-solar-system-project-home.jpg','Take-home builds','Homework that moves: projects families see, ask about and celebrate.',0),
('22-breadboard-wires-closeup.jpg','Every kit, wired by hand','Breadboard prototyping before permanent circuits — real electronics.',1),
('25-3d-printing-precision.jpg','Printed enclosures','Custom parts and enclosures designed and printed in the FabBay.',0)])+'</section><section><div class="kicker reveal">Choosing kits</div><h2 class="reveal">How to choose kits<br>by grade band.</h2><p class="lead reveal">Std 3–5 explore with guided builds they can explain at home. Std 6–8 build and code working systems with sensors and motors. Std 9–12 create products they can cost, brand and pitch. Every project is matched to age, level and lesson — planned like curriculum, not picked like toys.</p><p class="reveal">Schools comparing formats usually read the <a href="../stem-kits-for-schools/">STEM toolkits guide</a> for the full grade-wise range, the <a href="../robot-kit-for-schools/">robot kits guide</a> for robotics depth, and <a href="../take-home-stem-kits/">take-home STEM kits</a> for what continues beyond the school period. Prices are shared school by school — contact <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> for price.</p></section>'+faq_html(PAGE_FAQS['catalog/'])+cta_dark('../')
page('catalog/','Take-Home Project Catalog — 13 STEM Kits','13 KRIYAAVID STEM project kits for Std 3–12 with BOM, wiring and code. Robot kits, IoT, AI and electronics builds. Contact kriyaavid@gmail.com for price.',body,'13 kits. <em>Real devices</em> home.','Smart irrigation to robotic arms — students build working devices, not project files.','04-student-robot-proud.jpg','A product someone can hold',faq=PAGE_FAQS['catalog/'])

PAGES={
'composite-lab/':('Composite Skill Lab Proposal & Compliance','Composite skill lab proposal, quotation and compliance for Std 3–12 schools — itemised BOQ, documentation. Contact kriyaavid@gmail.com for price.','Composite Skill Lab Proposal & Compliance, <em>Done Properly</em>','Quotation, proposal, tender documentation and compliance paperwork for CBSE, ICSE and State Board schools planning against Circular Skill-75/2024 / Skill-13/2026 timelines — composite skill labs — itemised, board-aligned, and honest about what is included. Physics, electronics, code and prototyping in one sight-line.','01-robotics-students-project.jpg',[('Itemised quotation & BOQ','Every line priced against your grades, sections and room — contact for price, no one-size package.'),('Proposal & tender documentation','Scope, layout, equipment list, curriculum map and teacher model written for management and tender review.'),('Compliance guidance','CBSE Circular Skill-75/2024, restated in Skill-13/2026: one 600 sq ft lab for Classes VI–XII, or two 400 sq ft labs (VI–X and XI–XII). Confirm your current circular.'),('Lab zones in the plan','Physics & measurement, electronics & prototyping, precision machines — adult-supervised, in one sight-line.'),('Safety across every zone','PPE, e-stops, first aid, signage and clear student flow, documented before installation.'),('Inspection-ready','Layout, equipment list, curriculum map and trained teachers planned together before opening.')]),
'teacher-training/':('Teacher Training Academy — L1–L3 Certification','STEM teacher training academy for schools: KRIYAAVID L1–L3 internal certification and co-teaching for Std 3–12 robotics, AI and skill labs. Book a free demo.','STEM Teacher Training & Certification <em>for Schools</em>','Certification plus co-teaching — no extra periods for your teachers.','02-teacher-children-electronics.jpg',[('Level 1 · Foundation','Lab safety, circuits, block coding, facilitation basics.'),('Level 2 · Core','Robotics, IoT, CT & AI lesson delivery and assessment.'),('Level 3 · Applied','Capstone mentoring, fabrication, showcase and incubation.'),('Co-teaching','KRIYAAVID trained teachers run sessions with your faculty.'),('Lesson packs','Ready plans mapped to Kaushal Bodh and CT & AI themes.'),('Small cohorts','Hands-on benches, never lecture-only training.')]),
'incubation/':('Research & Incubation Hub','Student research and incubation hub for schools Std 3–12: idea, prototype, testing, showcase and community scale, with trained mentors. Free demo.','Not a project file. <em>A product</em> someone can hold.','Design it. Build it. Test it. Fix it. Cost it, brand it, pitch it like young founders.','07-teens-robotics-teamwork.jpg',[('Idea','A real human problem, a named user, a first sketch.'),('Prototype','A working device, documented with evidence.'),('Testing','Test data, failure log, iteration — engineering honesty.'),('Showcase','Expo plaque and demo to principals and parents.'),('Community scale','Deploy where the problem actually lives.'),('Young founders','Costing, branding and pitching like a startup.')]),
'makerspace-manager/':('Makerspace Manager — My Lab','Makerspace manager for school skill labs: book benches and machines, track student builds, safety gates and innovation portfolios, Std 3–12.','My Lab: <em>every build, tracked.</em>','Student workspace and faculty studio in one calm platform.','10-students-laptops-teacher.jpg',[('Bench booking','Reserve benches, printers and machines by period.'),('Build tracking','Step-by-step evidence for every device.'),('Safety gates','Certifications before machine use, always.'),('Portfolio','Student innovation transcript, term by term.'),('Faculty studio','Lesson plans, cohorts and progress views.'),('Live status','Equipment and project status at a glance.')]),
'csr-partners/':('CSR & Partners — Funded School Labs','CSR partners fund composite skill labs for government schools: adopt-a-lab, kit grants, expo sponsorship, mentor hours and termly reporting.','A funded route for <em>government schools.</em>','CSR partners carry the cost; students build the future.','03-children-robotics-together.jpg',[('Adopt-a-lab','Fund a composite lab for a school cluster.'),('Kit grants','Take-home builds for every student.'),('Expo sponsorship','Stage, plaques and an industry panel.'),('Mentor hours','Engineers mentor student teams.'),('Cluster adoption','A lab circuit across neighbouring schools.'),('Termly reporting','Devices shipped, hours booked, plaques earned.')]),
'about/':('About KRIYAAVID — Composite Skill Labs Std 3–12','About KRIYAAVID — BUILD THE FUTURE: composite skill labs, STEM toolkits, curriculum and trained teachers for Std 3–12 schools across India.','Students build. <em>Not just study.</em>','Transforming students from technology consumers into creators, across India.','08-girl-robot-project.jpg',[('Mission','Learning beyond textbooks: exploration, experimentation, creation.'),('Closed loop','Lab, kits, curriculum and teachers working as one.'),('Made in India','Designed for Indian schools, boards and budgets.'),('Who we serve','Principals, teachers, parents, students and partners.'),('Subjects','Robotics, AI, IoT, cybersecurity, electronics, fabrication.'),('Promise','No dark labs. Planned inspection-ready, used every week.')]),
}
PROPOSAL_FAQ=[('What does the proposal include?','Room layout, zoned equipment list, itemised BOQ, Std 3–12 curriculum map and the trained-teacher model — written so management can compare scope line by line.'),('Can you support tender documentation?','Yes — scope, specifications and compliance notes for your tender or management process. Final submission and approvals stay with your school.'),('What compliance documents do schools usually need?','Typically board-framework space and safety planning, equipment and storage lists, and teacher arrangements. Confirm your board’s current circular; this is planning guidance, not legal advice.'),('How is pricing shared?','Contact for price: after a free 20-minute demo and space check, kriyaavid@gmail.com sends a school-specific itemised quote. No invented one-size price.'),('Which classes and boards?','Std 3–12, CBSE, ICSE and State Board, including Kaushal Bodh and CT & AI themes.')]
PAGE_IMG2={'composite-lab/':('18-student-microscope-lab.jpg','Measurement zone — microscopy and careful observation'),'teacher-training/':('20-teacher-training-workshop.jpg','Teacher certification workshops, hands-on and small-cohort'),'incubation/':('29-students-presenting-science.jpg','Students present and defend their project evidence'),'makerspace-manager/':('25-3d-printing-precision.jpg','FabBay machines booked, tracked and safety-gated'),'csr-partners/':('30-children-science-class.jpg','Science periods that reach every child in the school'),'about/':('23-girls-coding-laptop.jpg','Coding together — creators, not just consumers')}
PAGE_NEXT={
'composite-lab/':'<p class="reveal">Once the proposal is approved, <a href="../skill-lab-setup-for-schools/">lab setup, installation and AMC</a> covers what happens on site, week by week. Government schools can also explore <a href="../csr-partners/">CSR-funded lab routes</a> so cost never falls on students. Check your plan against the <a href="../cbse-composite-skill-lab-requirements/">CBSE composite skill lab requirements</a> before the BOQ.</p>',
'teacher-training/':'<p class="reveal">Training your existing faculty in their own school? See <a href="../stem-teacher-training/">in-school STEM teacher training</a> — the same L1–L3 pathway, delivered around your timetable. Planning the room too? See the <a href="../cbse-composite-skill-lab-requirements/">full CBSE composite skill lab requirements</a>.</p>',
'incubation/':'<p class="reveal">Every incubation build is documented in the <a href="../makerspace-manager/">My Lab makerspace workspace</a>, and the project sequences themselves live in the <a href="../catalog/">take-home project catalog</a>.</p>',
'makerspace-manager/':'<p class="reveal">My Lab sits inside the wider <a href="../composite-skill-lab/">composite skill lab</a> — benches booked here are the same benches students build on in timetabled periods.</p>',
'csr-partners/':'<p class="reveal">Partners fund the same closed loop schools buy directly: <a href="../composite-skill-lab/">the composite skill lab</a>, toolkits, curriculum and trained teachers — see <a href="../locations/">where KRIYAAVID works</a>.</p>',
'about/':'<p class="reveal">Schools usually start with the <a href="../seo/">guides for principals and teachers</a>, then a free demo. Partners who want to fund labs for government schools can read about <a href="../csr-partners/">CSR &amp; partner routes</a>.</p>'}

# Thin-page expansions (2026-12-18 landing pass): unique, intent-matched copy per page.
PAGE_EXTRA={
'composite-lab/':'<section><div class="kicker reveal">Inside the proposal</div><h2 class="reveal">What a complete skill lab<br>proposal contains.</h2><p class="lead reveal">An itemised bill of quantities, a room layout with safety and storage, equipment zones by grade band, the Std 3–12 curriculum map, the teacher plan and maintenance terms — the documents management and inspectors actually ask for, prepared before a school commits to anything.</p><p class="reveal">There is no honest one-size price for a composite skill lab. Student strength, grades covered, room readiness, equipment zones and the teacher model decide the quote, which is why KRIYAAVID shares an itemised, school-specific BOQ after the free demo — contact <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> for price. A 300-student school is never quoted like a 3,000-student campus.</p><p class="reveal">Start from the <a href="../cbse-composite-skill-lab-requirements/">CBSE composite skill lab requirements</a> for space and timeline planning, compare the <a href="../composite-skill-lab/">composite skill lab blueprint</a>, then see <a href="../skill-lab-setup-for-schools/">lab setup, installation and AMC</a> for what happens after approval.</p></section>',
'teacher-training/':'<section><div class="kicker reveal">The academy pathway</div><h2 class="reveal">KRIYAAVID L1–L3 internal certification, explained.</h2><p class="lead reveal">L1 makes a teacher confident to run guided builds safely. L2 adds coding, sensors and project mentoring. L3 prepares your faculty to lead showcases, competitions and the lab timetable independently. Certification ends in confident classrooms, not just a certificate on the wall.</p><h2 class="reveal">Co-teaching first,<br>handover by design.</h2><p class="reveal">KRIYAAVID teachers run periods alongside your staff, then step back as your teachers certify. The goal is a lab your school owns — skills, curriculum and confidence stay with your faculty, and no period depends on one trained person being present.</p><p class="reveal">Training connects directly to the <a href="../kaushal-bodh/">Kaushal Bodh and CT &amp; AI themes</a> your teachers already timetable, and to the <a href="../composite-skill-lab/">composite skill lab</a> they will run every week. Schools that prefer training delivered inside their own campus can compare <a href="../stem-teacher-training/">in-school STEM teacher training</a> — the same L1–L3 pathway around your timetable. Either way, the measure is simple: periods run, students build, and teachers can explain the learning behind every device at PTM and inspection.</p></section>',
'incubation/':'<section><div class="kicker reveal">How incubation runs</div><h2 class="reveal">A term inside<br>the incubation hub.</h2><p class="lead reveal">Teams start from a named user with a real problem — an elder who needs a voice assistant, a farmer watching water levels, a classroom that wastes energy. They prototype in the lab, test with evidence, log failures honestly, and iterate until the device works outside the demo table.</p><p class="reveal">Senior students cost and brand their product before pitching it; younger bands showcase guided builds with the same discipline at their level. Builds grow out of the <a href="../catalog/">13-project catalog</a> sequences and the <a href="../innovation-lab-for-schools/">innovation lab</a> periods, so incubation is a pathway, not an annual event.</p></section>',
'makerspace-manager/':'<section><div class="kicker reveal">A week in My Lab</div><h2 class="reveal">Booked benches.<br>Evidence every period.</h2><p class="lead reveal">A teacher reserves benches and printers for Tuesday\u2019s Std 7 period. Students log each build step with photos, code and test data. Safety certification gates the machines that need it. By Friday, the principal can see exactly which teams shipped, which are stuck, and what the showcase will hold.</p><p class="reveal">That record is what turns a <a href="../composite-skill-lab/">composite skill lab</a> from equipment into proof — portfolios parents see at PTM and progress a school can show inspectors, without extra registers for teachers to maintain.</p></section>',
'csr-partners/':'<section><div class="kicker reveal">What partners actually fund</div><h2 class="reveal">The whole loop,<br>not just the ribbon-cutting.</h2><p class="lead reveal">A funded lab that stays locked helps no one. CSR support through KRIYAAVID covers the working system — setup, STEM toolkits, Std 3–12 curriculum, trained teachers and termly showcases — with reporting on devices shipped, lab hours booked and teacher certification.</p><p class="reveal">Government schools in <a href="../composite-skill-lab-karnataka/">Karnataka districts</a> and across South India are prioritised, and every funded build is tracked in the <a href="../makerspace-manager/">My Lab workspace</a> so partners see evidence, not just photographs of an inauguration.</p></section>',
'about/':'<section><div class="kicker reveal">Who is behind KRIYAAVID</div><h2 class="reveal">Pavan H P, Co-founder.</h2><p class="lead reveal">KRIYAAVID is led by its co-founder Pavan H P, who signs school outreach personally. Demos, proposals and lab planning start with a direct conversation — email <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>. Named school reviews and case studies will appear here only with each school\'s permission; none are claimed before they exist.</p></section><section><div class="kicker reveal">Why KRIYAAVID exists</div><h2 class="reveal">Locked labs teach nothing.</h2><p class="lead reveal">Indian schools do not lack ambition — they lack a system that survives the timetable. Equipment without curriculum gathers dust; curriculum without trained teachers becomes a project file. KRIYAAVID was built to close that loop: lab, toolkits, Std 3–12 curriculum and trained teachers, running every week.</p><p class="reveal">We serve CBSE, ICSE and State Board schools, Karnataka and South India first and schools across India on enquiry, with demos that start online. Principals usually begin with the <a href="../composite-skill-lab/">composite skill lab guide</a> or the <a href="../free-skill-lab-demo/">20-minute principal demo</a>.</p></section>'}

for slug,(title,desc,hh,hp,img,items) in PAGES.items():
    img2,cap2=PAGE_IMG2.get(slug,(img,title))
    _faq=PROPOSAL_FAQ if slug=='composite-lab/' else PAGE_FAQS.get(slug,FAQ_STD)
    b=f'<section>{fig("../",img,title)}'+cards([(t,d,'') for t,d in items])+PAGE_NEXT.get(slug,'')+'</section><section><div class="split"><div class="reveal"><div class="kicker">In practice</div><h2>In a timetabled school week.</h2><p class="lead">'+cap2+'. KRIYAAVID programmes are built around timetabled periods, trained teachers and evidence of learning — not one-off events.</p><a class="btn dark-btn" href="../free-demo/">Book a free demo →</a></div>'+fig('../',img2,cap2)+'</div></section>'+PAGE_EXTRA.get(slug,'')+faq_html(_faq)+cta_dark('../')
    page(slug,title,desc,b,hh,hp,img,title,faq=_faq,service=(slug!='about/'))

games="""<section><div class="kicker reveal">Live playground — no install, no account</div><h2 class="reveal">Think like a machine.<br>Play like a kid.</h2>
<div class="grid">
<div class="game reveal"><h3>1 · Pattern Next</h3><p>2, 4, 8, 16, ?</p><button data-answer="32">32</button><button data-answer="20">20</button><button data-answer="24">24</button><p class="msg" aria-live="polite"></p></div>
<div class="game reveal"><h3>2 · Binary Cards</h3><p>Which number is 1010 in binary?</p><button data-answer="10">10</button><button data-answer="12">12</button><button data-answer="8">8</button><p class="msg" aria-live="polite"></p></div>
<div class="game reveal"><h3>3 · Robot Steps</h3><p>Robot faces North. Commands: Forward, Right, Forward. Where is it?</p><button data-answer="1 north, 1 east">1 north, 1 east</button><button data-answer="2 north">2 north</button><p class="msg" aria-live="polite"></p></div>
<div class="game reveal"><h3>4 · Odd One Out</h3><p>Sensor, Motor, Battery, Banana</p><button data-answer="Banana">Banana</button><button data-answer="Motor">Motor</button><p class="msg" aria-live="polite"></p></div>
</div></section>
<section><div class="kicker reveal">CT & AI curriculum</div><h2 class="reveal">Three pillars, Std 3–12.</h2>"""+cards([(t,d,'') for t,d in [('Algorithmic logic','Sequencing, loops, conditionals and debugging games.'),('Pattern & data','Patterns, sorting, binary and data-detective games.'),('Decomposition','Break big problems into buildable steps.'),('AI that sees','Vision and classification demos with real devices.'),('AI that senses','Sensor data, prediction and feedback loops.'),('Lesson packs','Board-mapped packs for every game, Std 3–12.')]])+'</section>'+'<section><div class="kicker reveal">From games to devices</div><h2 class="reveal">Play first. Then build<br>what the game taught.</h2><p class="lead reveal">A pattern game becomes a coded LED clock. Robot steps become a line follower that has to survive a real floor. Binary cards become sensor data students can read and act on. That bridge — screen logic to working device — is where computational thinking stops being a worksheet.</p><p class="reveal">The full pathway sits in the <a href="../coding-curriculum-for-schools/">coding and computational thinking curriculum</a>, applied projects in the <a href="../ai-lab-for-schools/">AI lab guide</a>, and board-theme mapping in <a href="../kaushal-bodh/">Kaushal Bodh (Std 6–8)</a> — CT &amp; AI board curriculum Std 3–8, extended across Std 3–12 in regular periods.</p></section><section><div class="kicker reveal">CT & AI · Std 3–8 board curriculum</div><h2 class="reveal">Six thinking skills, practised weekly.</h2><p class="lead reveal"><b>Decomposition</b> — break a big problem into buildable steps. <b>Pattern recognition</b> — spot what repeats. <b>Abstraction</b> — keep what matters. <b>Algorithm design</b> — sequence steps a robot can follow. <b>Data analysis</b> — collect and question sensor data. <b>Troubleshooting</b> — find the bug, fix one thing, test again.</p><p class="lead reveal">CBSE’s CT & AI curriculum runs Classes 3–8 from session 2026-27; KRIYAAVID lesson packs map games and builds to it, then extend Std 9–12 into Python, AI projects and capstones. Confirm the latest CBSE circular.</p></section><section><div class="kicker reveal">Hours & circular · planning guidance</div><h2 class="reveal">Acad-15/2026 hours, mapped into real periods.</h2><p class="lead reveal">Principals planning CT &amp; AI reference <b>Acad-15/2026</b> (CT &amp; AI Curriculum Framework; resource books in Acad-18/2026) and timetable guidance of about <b>50 hours a year for Std 3–5</b> and about <b>100 hours a year for Std 6–8</b>. KRIYAAVID maps those hours band by band — Std 3–5: sequencing, patterns and block-coding games that become simple devices; Std 6–8: Python basics, data and sensor builds that see, sense and report back — then extends Std 9–12 into applied AI and capstones inside the Std 3–12 programme. Confirm the latest CBSE circular for your school.</p><p class="reveal">CT &amp; AI sits beside <a href="../kaushal-bodh/">Kaushal Bodh (Std 6–8, about 110 hours a year)</a> in the same composite skill lab, so one room, one teacher model and one evidence file cover both mandates. Space and deadline planning: <a href="../cbse-composite-skill-lab-requirements/">Skill-13/2026 requirements</a> — 600 sq ft or 2×400 sq ft, affiliated schools by 22 August 2027.</p></section>'+faq_html(PAGE_FAQS['ai-ct-lab/'])+cta_dark('../')
page('ai-ct-lab/','CT & AI Curriculum Std 3–8 — AI & CT Lab','CT & AI curriculum for Std 3–8, extended to Std 12: playable computational-thinking games, AI projects and trained teachers by KRIYAAVID.',games,'CT & AI for Std 3–8, <em>hands-on.</em>','Computational Thinking & AI for Std 3–8, extended to Std 12 — games first, then real devices that see, sense and report back.','new-ai-robotics-coding.jpg','Coding AI and robotics with a trained teacher',faq=PAGE_FAQS['ai-ct-lab/'],keywords=['CT and AI curriculum','computational thinking curriculum CBSE','CT and AI Std 6','CT and AI lesson plan','CT and AI teacher guide','CT and AI projects','computational thinking games schools','AI curriculum Std 3-8','KRIYAAVID AI CT lab','CT and AI assessment'])

def lead_form(heading):
    return f"""<section><div class="split"><div class="reveal"><div class="kicker">Free 20-minute demo</div><h2>{heading}</h2>
<p class="lead">Tell us your school and we reply from <b>kriyaavid@gmail.com</b> with a demo slot and the Std 3–12 curriculum map.</p>
<p>✓ Composite skill lab walkthrough &nbsp; ✓ Curriculum map Std 3–12<br>✓ Trained-teacher model &nbsp; ✓ School-specific quote — contact for price</p>
<p>Prefer social? Comment <b>LAB</b> on <a href="https://www.instagram.com/kriyaavid/" target="_blank" rel="noopener noreferrer">Instagram @kriyaavid</a> or message <a href="https://www.facebook.com/kriyaavid" target="_blank" rel="noopener noreferrer">Facebook @kriyaavid</a>. Open daily 12:00 AM–11:30 PM.</p></div>
<div class="form-card reveal"><form id="lead-form" data-endpoint="" action="mailto:kriyaavid@gmail.com" method="post" enctype="text/plain">
<label style="display:none">Leave blank<input name="website" tabindex="-1" autocomplete="off" aria-hidden="true"></label>
<div class="f2"><label>Your name *<input name="name" required maxlength="80" autocomplete="name"></label><label>School *<input name="school" required maxlength="120" autocomplete="organization"></label></div>
<label>Email *<input type="email" name="email" required maxlength="120" autocomplete="email"></label>
<details><summary style="cursor:pointer;font-weight:700;padding:12px 0">Optional: city, situation, message</summary><label>City (optional)<input name="city" maxlength="80" autocomplete="address-level2"></label>
<label>Your situation (optional)<select name="situation"><option value="">Choose one…</option><option>CBSE composite lab deadline</option><option>Lab locked / no trained teacher</option><option>ATL exists, rarely used</option><option>Kaushal Bodh / CT &amp; AI</option><option>Cost, equipment &amp; BOQ</option><option>Parents asking for coding &amp; robotics</option><option>Inspection readiness</option><option>Other</option></select></label>
<label>Message (optional)<textarea name="message" rows="3" maxlength="1200" placeholder="Board, grades, available space — or just say demo"></textarea></label></details>
<button class="btn btn-submit" type="submit" style="width:100%;margin-top:22px"><span class="btn-label">Send to kriyaavid@gmail.com →</span><span class="btn-bar" aria-hidden="true"></span></button>
<p><small id="lead-note" role="status" aria-live="polite">Opens your mail app addressed to kriyaavid@gmail.com — tap send and your lead reaches us directly.</small></p></form></div></div></section>"""
page('free-demo/','Free Skill Lab Demo for Schools','Book a free 20-minute KRIYAAVID composite skill lab demo for Std 3–12 — lab, curriculum map and teacher model. Email kriyaavid@gmail.com.',lead_form('See the lab working.')+faq_html(FREE_DEMO_FAQ)+'<section><p class="reveal">Principals short on time: the <a href="../free-skill-lab-demo/">20-minute principal demo guide</a> explains exactly what happens in the session, who should attend, and what you receive afterwards — no obligation.</p></section>','Free Skill Lab Demo <em>for Schools</em>','Lab, kits, curriculum and teachers — one loop, twenty minutes, zero obligation.','new-student-presentation.jpg','Student presenting her robot to the principal',faq=FREE_DEMO_FAQ)
page('contact/','Contact KRIYAAVID — Free Skill Lab Demo Std 3–12','Contact KRIYAAVID for composite skill labs Std 3–12: kriyaavid@gmail.com, Instagram and Facebook @kriyaavid. Open daily 12:00 AM–11:30 PM.',lead_form('Talk to KRIYAAVID.'),'Contact <em>KRIYAAVID.</em>','Principals, teachers, parents and partners welcome. Open daily 12:00 AM–11:30 PM.','15-science-students-lab.jpg','Students in a science lab',service=False)
page('faq/','KRIYAAVID FAQ — Composite Skill Labs Std 3–12','Frequently asked questions about KRIYAAVID composite skill labs, STEM toolkits, trained teachers and free demos for Std 3–12.',faq_html(FAQ_HUB)+'<section><p class="reveal">Planning a lab now? Read the <a href="../cbse-composite-skill-lab-requirements/">CBSE composite skill lab requirements</a> guide, or book the <a href="../free-demo/">free 20-minute demo for principals</a>.</p></section>'+cta_dark('../'),'Questions, <em>answered straight.</em>','Everything principals, teachers and parents ask us first.','16-science-girl-experiment.jpg','Curiosity, experiment, build',faq=FAQ_HUB,service=False)

# ================= 21 GUIDES (keywords in meta/schema/llms only) =================
kw_text=open(os.path.expanduser('~/workspace/kriyaavid/seo/KEYWORDS-200.md')).read()
KEYWORDS=[]
for line in kw_text.splitlines():
    m=re.match(r'\|\s*\d+\s*\|\s*([^|]+?)\s*\|',line)
    if m: KEYWORDS.append(m.group(1).strip())
assert len(KEYWORDS)==200, len(KEYWORDS)
GUIDES=[
('composite-skill-lab','Composite Skill Lab for Schools (Std 3–12)','What is a composite skill lab? One timetable space for robotics, AI, IoT and electronics, with toolkits, curriculum and trained teachers. Contact for price.','What is a composite skill lab <em>for schools?</em>','A composite skill lab is one timetabled space where Std 3–12 students build across robotics, AI, IoT, electronics, fabrication and cybersecurity — with STEM toolkits, curriculum and trained teachers as one system. KRIYAAVID plans it around your board, room and sections, so it runs weekly instead of staying locked.','01-robotics-students-project.jpg'),
('stem-lab-for-schools','STEM Robotics Lab for Schools in India Std 3–12','STEM lab for Std 3–12 schools in India: composite lab, STEM toolkits, curriculum and trained teachers that run weekly. Contact for price.','The Complete STEM Lab <em>for Your School</em>','Most schools don’t need more equipment; they need a working system. KRIYAAVID’s STEM lab combines hands-on toolkits, a Std 3–12 curriculum and trained teachers so every class builds, codes and tests real projects.','03-children-robotics-together.jpg'),
('robotics-lab-for-schools','Robotics Lab for Schools Std 3–12','Robotics lab for Std 3–12 schools with toolkits, curriculum and trained teachers, inside a composite skill lab. Bengaluru. Contact for price.','Robotics Lab for Schools, <em>Std 3–12</em>','Students build, not just study. In a KRIYAAVID robotics lab, students design robot cars, wire circuits, write code, test, fail and build again — level by level from Std 3 to Std 12, guided by trained teachers.','05-teen-robotics-workshop.jpg'),
('atl-tinkering-lab','ATL Tinkering Lab Support Std 3–12','Our ATL is under-used — who can help run it weekly? Independent support (not AIM-affiliated): audit, Std 3–12 curriculum, co-teaching and evidence. Free demo.','ATL tinkering lab support: <em>run it every week.</em>','If your ATL or tinkering lab is under-used, KRIYAAVID audits existing kits, repairs the timetable and co-teaches Std 3–12 projects until your faculty run it weekly. KRIYAAVID is independent and not affiliated with Atal Innovation Mission.','07-teens-robotics-teamwork.jpg'),
('robot-kit-for-schools','Robot Kits for Schools Std 3–12','Classroom robot kits for Std 3–12 with curriculum and teacher training. Build, code and compete. Contact kriyaavid@gmail.com for price and demo.','Robot Kits for Schools, <em>Std 3–12</em>','A robot kit is only as good as the lesson around it. KRIYAAVID robot kits come with grade-wise build guides, coding activities and trained-teacher support, so students complete working robots — not half-built models.','04-student-robot-proud.jpg'),
('stem-kits-for-schools','STEM Kits & Toolkits for Schools, Std 3–12','STEM kits and toolkits for schools Std 3–12: robotics, electronics, IoT, AI and 3D printing, with curriculum and trained teachers. Contact for price.','STEM Kits & Toolkits for Schools, <em>Std 3–12</em>','From first circuits in Std 3 to AI vision projects in Std 12, KRIYAAVID STEM toolkits are mapped level by level to what students can build, code and explain.','08-girl-robot-project.jpg'),
('ai-lab-for-schools','AI Lab & Coding Curriculum for Schools','AI lab and coding curriculum for Std 3–12: block coding to Python, machine learning basics and real projects, with trained teachers. Book a free demo.','AI Lab & Coding Curriculum <em>for Schools</em>','AI students can build with. This is the lab-and-toolkit page; for computational-thinking games see AI & CT, and for the level-by-level syllabus see the coding curriculum guide. KRIYAAVID’s AI lab moves students from block coding to Python and applied AI projects — sensors, vision and automation — with a curriculum designed for school timetables.','10-students-laptops-teacher.jpg'),
('iot-lab-for-schools','IoT Lab for Schools — Sensors & Data Std 3–12','What should an IoT lab for schools teach? Sensors, calibration, thresholds and dashboards through greenhouse, water and energy projects, Std 3–12.','What should an IoT lab for schools <em>actually teach?</em>','An IoT lab should teach students to sense, calibrate, decide and act — not just connect a sensor. KRIYAAVID Std 3–12 projects (smart greenhouse, water, energy) pair toolkits and curriculum with trained teachers in weekly periods.','15-science-students-lab.jpg'),
('coding-curriculum-for-schools','Coding & Computational Thinking Curriculum','Std 3–12 coding curriculum: block coding, Python, robotics and AI, aligned to school boards with trained teachers. Request the curriculum map.','Coding, Level by Level, <em>Std 3–12</em>','Computational thinking grows in stages. KRIYAAVID’s coding curriculum sequences block coding, Python, robotics and AI across Std 3–12, with assessments teachers can actually run.','10-students-laptops-teacher.jpg'),
('kaushal-bodh','Kaushal Bodh Lab Provider for Std 6–8 Schools','Kaushal Bodh Std 6–8 implementation: 3 Forms of Work, projects, assessment, composite lab, kits and trained teachers. Email kriyaavid@gmail.com for a free demo.','Kaushal Bodh Std 6–8, <em>Implemented in Your Timetable</em>','In CBSE schools Kaushal Bodh is the Std 6–8 skill-education subject — offered mandatorily in Classes VI–VIII from session 2026-27 — built on three Forms of Work: Life Forms, Machines & Materials, and Human Services. KRIYAAVID’s wider Std 3–12 programme prepares juniors for it and extends seniors beyond it, with lab, kits, curriculum and teachers together. Confirm current board circulars.','06-teacher-students-robotics-table.jpg'),
('innovation-lab-for-schools','Innovation Lab for Schools in India','School innovation lab with robotics, AI, IoT, 3D printing, curriculum and trained teachers for Std 3–12. Book a free principal demo.','Innovation Lab for Schools, <em>Not Expensive Furniture</em>','A lab without a trained teacher is just expensive furniture. KRIYAAVID’s innovation lab pairs modern toolkits with curriculum and co-teaching, so innovation happens in regular periods.','01-robotics-students-project.jpg'),
('3d-printing-lab-for-schools','3D Printing Lab (FabBay) for Schools','3D printing and digital fabrication lab for Std 3–12 with design curriculum and trained teachers. Students design, print and pitch real products.','3D Printing Lab (FabBay) <em>for Schools</em>','In the KRIYAAVID FabBay, students move from sketch to CAD to printed product — then cost it, brand it and pitch it like young founders.','new-fabbay-3d-printing.jpg'),
('cybersecurity-for-students','Cybersecurity Curriculum for Std 3–12','Age-appropriate cybersecurity and digital safety curriculum for Std 3–12 students, with labs and trained teachers. Contact kriyaavid@gmail.com.','Cybersecurity Curriculum for Students, <em>Std 3–12</em>','Students live online; schools must teach them to stay safe and think critically there. KRIYAAVID’s cybersecurity track builds digital safety, ethics and technical foundations grade by grade.','10-students-laptops-teacher.jpg'),
('stem-teacher-training','In-School STEM Teacher Training','In-school STEM teacher training for your existing staff: robotics, coding, AI and skill-lab confidence with co-teaching support, Std 3–12. Free demo.','In-School STEM Teacher Training <em>for Your Existing Teachers</em>','The biggest reason labs stay locked is teacher confidence. KRIYAAVID trains and co-teaches with your teachers through KRIYAAVID L1–L3 internal certification, so skill periods run inside your timetable.','02-teacher-children-electronics.jpg'),
('electronics-lab-for-schools','Electronics & Embedded Systems Lab','Electronics and embedded systems lab for Std 3–12: circuits, sensors, microcontrollers and automation projects, with curriculum and trained teachers.','Electronics & Embedded Systems Lab <em>for Schools</em>','From first LED circuits to sensor-driven automation, KRIYAAVID’s electronics lab teaches embedded systems through building, measuring and debugging real projects.','02-teacher-children-electronics.jpg'),
('drone-lab-for-schools','Drone Lab & STEM Club for Schools','Drone lab, robotics club and innovation exhibition support for Std 3–12 schools, with trained teachers and safety-first curriculum. Book a demo.','Drone Lab & STEM Club <em>for Schools</em>','Clubs fail when they depend on one enthusiast. KRIYAAVID runs drone and robotics clubs with structured levels, safety routines and trained teachers, ending in a student showcase.','07-teens-robotics-teamwork.jpg'),
('take-home-stem-kits','Take-Home STEM Kits, Std 3–12','Take-home STEM kits for Std 3–12 with guided levels — homework that moves. Contact kriyaavid@gmail.com for price and a school demo.','Take-Home STEM Kits <em>Students Build at Home</em>','Copy. Memorise. Forget. KRIYAAVID take-home kits replace passive homework with building: open the kit, build the robot, code it, watch it move — confidence parents can see.','08-girl-robot-project.jpg'),
('skill-lab-setup-for-schools','Skill Lab Setup & Installation for Schools','Skill lab setup, installation, maintenance and AMC support for schools, Std 3–12. Honest planning, itemised BOQ. Email kriyaavid@gmail.com.','Skill Lab Setup, Installation & AMC <em>for Schools</em>','Lab cost depends on school size, grades and scope — anyone quoting one price for every school is guessing. Tell us your student strength and goals; KRIYAAVID will design a Std 3–12 lab plan and quote transparently. Contact for price.','06-teacher-students-robotics-table.jpg'),
('stem-education-india','STEM Education in India, Std 3–12','STEM education in India: KRIYAAVID helps schools become future-ready with composite skill labs, STEM toolkits, curriculum and trained teachers, Std 3–12.','STEM Education in India, <em>Std 3–12</em>','The question for every school is simple: will your students only use technology, or learn to build it? KRIYAAVID’s complete ecosystem — lab, kits, curriculum, teachers — turns consumers into creators.','16-science-girl-experiment.jpg'),
('cbse-composite-skill-lab-requirements','CBSE Composite Skill Lab Requirements','CBSE composite skill lab requirements explained for Std 3–12 schools, with source circulars. KRIYAAVID is not affiliated with CBSE. Contact for price.','CBSE Composite Skill Lab Requirements, <em>Explained Simply</em>','Board guidance changes. Confirm the latest CBSE circular for your school before finalising space, equipment or timelines — this guide explains how to plan, it does not replace the circular. KRIYAAVID helps principals turn the requirements into a running lab: space, equipment zones, Std 3–12 curriculum and trained teachers as one system.','01-robotics-students-project.jpg'),
('free-skill-lab-demo','Free 20-Minute Skill Lab Demo','Book a free 20-minute composite skill lab demo for your Std 3–12 school. Email kriyaavid@gmail.com. Bengaluru office, open daily 12:00 AM–11:30 PM.','Free 20-Min Skill Lab Demo <em>for Principals</em>','Principals: in 20 minutes, see the composite skill lab, the Std 3–12 curriculum map and how trained teachers run periods without extra burden on your staff. Comment LAB on our reels or email kriyaavid@gmail.com.','05-teen-robotics-workshop.jpg'),
]
# Unique per-guide detail: heading, specs[(label,detail)], timetable[(band,example)], projects[(title,detail)], evidence
GUIDE_DETAILS={
'composite-skill-lab':("The composite lab, room by room.",
 [('Space & zones','A planning example is one 600 sq. ft. room or two linked rooms, zoned for robotics benches, electronics, fabrication, coding and safe storage. Final layout follows your available space.'),
  ('Bench system','Team benches for 4–6 students with labelled toolkit trays, charging points, tool shadow-boards and a teacher demo bench with display.'),
  ('Safety & storage','Lockable component storage, cable management, first-aid and fire point, soldering and cutting only at supervised stations.'),
  ('Teacher model','KRIYAAVID trained teacher co-teaches every timetabled period; your faculty certify alongside through L1–L3.')],
 [('Std 3–5 · 1–2 periods/week','Explore: circuits, simple robots and block coding in 40-minute build cycles.'),
  ('Std 6–8 · 2 periods/week','Build: robotics, sensors and Python basics, one working model every 3–4 weeks.'),
  ('Std 9–12 · 2 periods + club','Create/Innovate: AI, automation and capstone products with a term showcase.')],
 [('Smart greenhouse','Sensors read soil moisture and light; students automate watering and explain the data.'),
  ('Delivery robot','A line-following robot carries a payload across a mapped school route.'),
  ('Waste segregator','A sensor-based sorter that separates dry and wet waste for the school corridor.')],
 'What you see as principal: a room in use every week, student portfolios with photos and code, and a term showcase — not a locked showpiece.'),
'stem-lab-for-schools':("One STEM lab, five disciplines working together.",
 [('Discipline zones','Robotics, electronics, coding/AI, IoT and fabrication share one room and one timetable, so projects cross subjects naturally.'),
  ('Toolkit sets','Grade-banded team kits: building sets and circuits for juniors, controllers and sensors for middle school, AI and fabrication for seniors.'),
  ('Display & evidence','A project wall, demo screen and portfolio shelf make learning visible to parents at every PTM.'),
  ('Maintenance','Termly kit audit, spare-parts planning and teacher refreshers keep the lab running year after year.')],
 [('Std 3–5','Science + building: bridges, simple machines, first circuits and storytelling robots.'),
  ('Std 6–8','Robotics + coding: sensor robots, data logging and app-controlled models.'),
  ('Std 9–12','AI + fabrication: vision projects, printed enclosures and founder-style pitches.')],
 [('Bridge challenge','Teams design, load-test and improve a bridge, recording data like engineers.'),
  ('Solar tracker','A panel that follows light, teaching energy, motors and measurement together.'),
  ('Sorting conveyor','Colour sensing and automation, explained through a real factory problem.')],
 'What you see as principal: one investment serving science, maths, computer science and skill periods — with usage you can timetable and audit.'),
'robotics-lab-for-schools':("Robotics that progresses, Std 3 to Std 12.",
 [('Build benches','Robot chassis, motors, gears, wheels and fasteners organised by level, with spare-parts trays so one missing wheel never stops a class.'),
  ('Controllers & sensors','Age-appropriate controller boards, distance/line/colour sensors and wireless control introduced level by level.'),
  ('Test arena','A marked floor arena for line-following, obstacle and delivery challenges — testing is part of every lesson.'),
  ('Coding pathway','Block coding first, then Python; every robot ends with code students can read aloud and explain.')],
 [('Std 3–5','Push, pull and simple motor robots; sequencing through block coding.'),
  ('Std 6–8','Sensor robots: line followers, obstacle avoiders, robotic arms.'),
  ('Std 9–12','Autonomous navigation, vision-guided sorting and competition-ready builds.')],
 [('Line-following racer','Tuned for speed and stability through measured test runs.'),
  ('Robotic arm','Pick-and-place control with angles, timing and teamwork roles.'),
  ('Delivery bot','Route planning, payload handling and failure recovery, pitched to a panel.')],
 'What you see as principal: students who can explain gear ratios, sensors and code — because they built the machine in front of you.'),
'atl-tinkering-lab':("An ATL students use every week, not once a term.",
 [('Tinkering benches','Open build benches with hand tools, electronics, robotics and fabrication stations, each with a safety card and cleanup routine.'),
  ('Project pipeline','Structured challenges first, open innovation next — so beginners are guided and seniors are free to invent.'),
  ('Mentor model','Trained teacher in every session plus termly expert reviews of student innovations.'),
  ('Showcase wall','Prototypes stay on display with student name cards, building pride and parent visibility.')],
 [('Std 6–8 · weekly','Guided tinkering: circuits, mechanisms and first prototypes in regular periods.'),
  ('Std 9–10 · weekly + club','Problem-first projects: identify a school/community problem, prototype a solution.'),
  ('Std 11–12 · club','Capstone innovation with costing, branding and exhibition preparation.')],
 [('Water-level alarm','A low-cost alert that prevents tank overflow at school and home.'),
  ('Smart dustbin','Sensor lid and fill-level indicator for cleaner corridors.'),
  ('Assistive doorbell','A light-based alert designed with empathy for hearing-impaired users.')],
 'What you see as principal: an active tinkering culture with documented projects, ready for exhibitions and inspections. Note: KRIYAAVID supports your lab programme; official ATL affiliation remains with the school and the mission.'),
'robot-kit-for-schools':("Inside a classroom robot kit that gets finished.",
 [('Kit contents','Chassis, motors, wheels, controller, sensors, battery pack, fasteners and a printed build guide — checked against a packing list each term.'),
  ('Team format','One kit per team of 4–6 with rotating roles: builder, coder, tester, presenter. Everyone touches the robot.'),
  ('Level design','Builds rise in difficulty across the term; early wins in week one, autonomous challenges by term end.'),
  ('Teacher support','Lesson plans, wiring diagrams, sample code and troubleshooting cards for every build.')],
 [('Weeks 1–3','Assemble and drive: first motion, turning control, team roles.'),
  ('Weeks 4–8','Add sensors and code: line following, obstacle avoidance, challenges.'),
  ('Weeks 9–12','Open build: design a robot for a real user, test, present.')],
 [('Rescue robot','Navigates a maze to reach a target, teaching logic under pressure.'),
  ('Clean-up bot','Sweeps a marked zone while avoiding obstacles.'),
  ('Story robot','Younger students program movement and sound to act out a tale.')],
 'What you see as principal: finished, working robots and students presenting them — kits that complete, not kits that gather dust. Contact kriyaavid@gmail.com for price.'),
'stem-kits-for-schools':("Toolkits matched to age, level and lesson.",
 [('Junior toolkits','Building sets, simple circuits and unplugged coding for small hands and big questions.'),
  ('Middle toolkits','Robotics, sensors, electronics boards and Python-ready controllers for real engineering habits.'),
  ('Senior toolkits','AI vision, IoT, drones and fabrication tools for capstone-level products.'),
  ('Consumables plan','Batteries, filaments, wires and spares planned termly so classes never stall mid-build.')],
 [('Std 3–5','One toolkit theme per term: build, circuit, code, create.'),
  ('Std 6–8','Rotating toolkits across robotics, IoT and electronics each term.'),
  ('Std 9–12','Specialised toolkits aligned to capstone and career pathways.')],
 [('Circuit city','A model street wired with lights, switches and safety logic.'),
  ('Weather station','Sensors log temperature and humidity; students graph the week.'),
  ('AI attendance helper','A vision concept prototype discussed with ethics and privacy first.')],
 'What you see as principal: the right kit in the right class at the right level — no one-size-fits-all boxes. Contact for price.'),
'ai-lab-for-schools':("AI taught by building, not by buzzwords.",
 [('Compute setup','Student laptops/desktops with browser-based coding first, Python environments as levels rise — planned around your existing computer lab.'),
  ('AI pathway','Pattern recognition and data in middle school; supervised learning concepts, vision and chatbots with guardrails for seniors.'),
  ('Ethics built in','Bias, privacy and responsible use taught inside every AI project, not as an afterthought.'),
  ('Teacher model','Trained teachers co-teach coding and AI periods; your computer faculty certify alongside.')],
 [('Std 3–5','Block coding, sequencing and pattern games — thinking like a programmer.'),
  ('Std 6–8','Python basics, data projects and sensor-driven smart models.'),
  ('Std 9–12','Machine-learning concepts, computer vision prototypes and AI capstones.')],
 [('Waste classifier','Image sorting concept that separates recyclable items.'),
  ('Plant health helper','Leaf-image discussion prototype with data quality lessons.'),
  ('Smart traffic model','Signal timing simulated from vehicle counts students collect.')],
 'What you see as principal: students explaining data, models and ethics in plain words — future-ready without fear or hype.'),
'iot-lab-for-schools':("Sensors, data and problems students can touch.",
 [('Sensor library','Temperature, humidity, soil moisture, distance, light and water-level sensors organised by project.'),
  ('Connectivity','Wi-Fi controller boards and dashboards introduced with network safety and data-privacy routines.'),
  ('Living projects','Greenhouse, water tank and energy projects stay installed so data grows all term.'),
  ('Data literacy','Students log, graph and present sensor data — maths and science inside every IoT build.')],
 [('Std 6–8','Sense and display: build a weather station, read the graphs.'),
  ('Std 9–10','Automate: watering, lighting and alerts driven by live data.'),
  ('Std 11–12','Optimise: dashboards, thresholds and energy-saving capstones.')],
 [('Smart greenhouse','Moisture-based watering for the school garden.'),
  ('Tank overflow guard','Level sensing with alerts before water is wasted.'),
  ('Solar tracker','Light-following panel with energy data logged daily.')],
 'What you see as principal: living installations on your campus and students presenting real data at PTM and exhibitions.'),
'coding-curriculum-for-schools':("A coding pathway your timetable can hold.",
 [('Sequence','Unplugged logic → block coding → Python → robotics/AI applications, mapped grade by grade Std 3–12.'),
  ('Assessment','Build-and-explain rubrics: code quality, debugging, teamwork and presentation — not only marks.'),
  ('Board fit','Designed to sit alongside CBSE, ICSE and State Board computer science and CT–AI themes; confirm your board circular.'),
  ('Teacher support','Lesson plans, sample solutions and co-teaching until your faculty lead independently.')],
 [('Std 3–5 · 1 period/week','Sequencing, loops and events through stories and robots.'),
  ('Std 6–8 · 2 periods/week','Python, functions, data and physical computing projects.'),
  ('Std 9–12 · 2 periods/week','Algorithms, AI concepts and capstone software/hardware products.')],
 [('Quiz game','Students code questions, scoring and feedback for juniors.'),
  ('Robot controller','Code that drives, senses and decides — debugged live.'),
  ('Data story','A small dataset cleaned, charted and presented with conclusions.')],
 'What you see as principal: a visible progression from first block to Python portfolio, ready to show parents and inspectors.'),
'kaushal-bodh':("Skill education, planned into the week.",
 [('Theme mapping','Three projects a year, one per Form of Work — nine across Std 6–8, about 30 hours each — mapped to lab zones, kits and periods. Schools choose projects for their local context; we plan the timetable, materials and evidence around your choices.'),('Assessment, documented','Continuous, process-based assessment (suggested 20% theory, 80% practical): activity book, portfolio, viva and teacher observation — organised as evidence your academic team can review.'),
  ('Lab readiness','Composite lab zones, safety and storage prepared inspection-ready before the term begins.'),
  ('Teacher readiness','KRIYAAVID L1–L3 internal certification and co-teaching so skill periods run in the timetable.'),
  ('Evidence file','Photos, portfolios, attendance and showcase records organised for school review.')],
 [('Std 3–5 · Prepare','Making, materials and CT foundations before Kaushal Bodh begins.'),
  ('Std 6–8 · Kaushal Bodh','One project per Form of Work each year, run in the composite skill lab with co-teaching.'),
  ('Std 9–12 · Extend','Skill subjects and innovation capstones building on Kaushal Bodh habits.')],
 [('Handmade to product','A crafted item improved, costed and presented like a small business.'),
  ('School service project','A working solution for a real school need, maintained by students.'),
  ('Innovation pitch','Capstone products presented to a principal-parent panel.')],
 'What you see as principal: skill education as a timetabled system with evidence — not a file prepared before inspection.'),
'innovation-lab-for-schools':("Innovation with a timetable, a teacher and a stage.",
 [('Build zones','Robotics, fabrication, electronics and coding zones feeding one project pipeline.'),
  ('Founder loop','Design → build → test → fix → cost → brand → pitch, taught as a repeatable habit.'),
  ('Mentorship','Trained teachers weekly, structured reviews each term, showcase panel at the end.'),
  ('Culture','Failure logs and iteration boards normalise trying again — the heart of innovation.')],
 [('Std 6–8','Guided innovation challenges with clear briefs and deadlines.'),
  ('Std 9–10','Problem-first products for school and neighbourhood users.'),
  ('Std 11–12','Capstone ventures with costing, branding and pitch decks.')],
 [('Canteen queue helper','A token/display concept prototyped and tested at lunch.'),
  ('Lost-and-found system','Tagged storage and alert prototype for the school office.'),
  ('Eco product line','Recycled-material products costed and pitched to parents.')],
 'What you see as principal: students behaving like young founders — with products, numbers and confidence on stage.'),
'3d-printing-lab-for-schools':("The FabBay: sketch, CAD, print, pitch.",
 [('Printers & materials','Classroom-safe 3D printers with filament planning, ventilation and supervised operation routines.'),
  ('Design pathway','Sketching → simple CAD → slicing → printing → finishing, level by level.'),
  ('Product thinking','Every print answers: who is it for, what does it cost, how is it better?'),
  ('Safety & upkeep','Nozzle and material safety cards, print logs and termly maintenance checks.')],
 [('Std 3–5','Design shapes and nameplates; watch ideas become objects.'),
  ('Std 6–8','Functional parts: brackets, enclosures, robot accessories.'),
  ('Std 9–12','Product prototypes with costing, branding and pitch.')],
 [('Robot enclosure','A printed body designed around the team’s own robot.'),
  ('School helper','Hooks, holders and organisers designed for real classrooms.'),
  ('Product prototype','A sellable concept printed, finished and presented with costing.')],
 'What you see as principal: students holding products they designed — design thinking you can photograph for your prospectus.'),
'cybersecurity-for-students':("Digital safety first, technical depth next.",
 [('Age-appropriate track','Passwords, privacy and kindness online for juniors; networks, threats and defence concepts for seniors — always ethical and supervised.'),
  ('Hands-on labs','Simulated scenarios, password-strength experiments and phishing-spotting exercises in a safe classroom setup.'),
  ('Ethics & law','Responsible use, consent and consequences taught explicitly; no unauthorised testing, ever.'),
  ('Parent connect','Take-home digital-safety checklists families can actually use.')],
 [('Std 3–5','Safe sharing, strong passwords and asking a trusted adult.'),
  ('Std 6–8','Phishing, privacy settings, digital footprint and respectful communication.'),
  ('Std 9–12','Network basics, threat models, defence-in-depth and career pathways.')],
 [('Phishing detective','Teams spot fake messages and explain the clues.'),
  ('Password lab','Strength testing on sample passwords, then better habits.'),
  ('School safety campaign','Posters and reels teaching juniors to stay safe online.')],
 'What you see as principal: a school that teaches the internet responsibly — safety, ethics and technical curiosity together.'),
'stem-teacher-training':("Certification that ends in confident classrooms.",
 [('L1 · Foundations','Lab safety, toolkit handling, first builds and classroom routines for every participating teacher.'),
  ('L2 · Classroom mastery','Lesson delivery, debugging student builds, assessment rubrics and showcase preparation.'),
  ('L3 · Lab leadership','Curriculum planning, mentoring juniors, maintenance systems and innovation coaching.'),
  ('Co-teaching','KRIYAAVID teachers run periods alongside yours until your faculty lead with confidence.')],
 [('Before term','Hands-on certification workshop with the exact kits students will use.'),
  ('During term','Weekly co-teaching, observation and feedback in real periods.'),
  ('End of term','Showcase support, review and next-level certification planning.')],
 [('Teacher build day','Faculty complete the same robot students will build — empathy included.'),
  ('Debug clinic','Common failures practised until troubleshooting feels easy.'),
  ('Showcase rehearsal','Teachers coach student pitches and parent-facing explanations.')],
 'What you see as principal: your own teachers growing in skill and confidence — the lab’s success no longer depends on one person.'),
'electronics-lab-for-schools':("Circuits understood because hands built them.",
 [('Component library','Resistors, LEDs, sensors, motors and controller boards organised, labelled and audited each term.'),
  ('Build stations','Breadboard-first learning, supervised soldering for older students, multimeter measurement as a habit.'),
  ('Safety system','Low-voltage classroom design, tool routines and cleanup checks every period.'),
  ('Project ladder','Light → sense → move → automate: each level adds one new idea.')],
 [('Std 3–5','Simple circuits, switches and light-up models.'),
  ('Std 6–8','Sensors, buzzers, motors and controller-board projects.'),
  ('Std 9–12','Embedded automation, data logging and capstone devices.')],
 [('Circuit city','A wired model street with working lights and switches.'),
  ('Door alarm','Sensor-triggered alert built and explained by students.'),
  ('Smart fan','Temperature-based speed control with measured data.')],
 'What you see as principal: physics and electronics leaving the textbook and lighting up on the bench.'),
'drone-lab-for-schools':("Flight, control and safety — in that order.",
 [('Safety first','Indoor-first flying, geofenced practice zones, pre-flight checklists and trained supervision every session. Follow local drone rules for any outdoor activity.'),
  ('Fleet & upkeep','Classroom drones with battery rotation, spare propellers and repair logs.'),
  ('STEM inside','Aerodynamics, sensors, coding flight paths and data from every mission.'),
  ('Club structure','Levels, roles and a term showcase so the club runs all year, not one event.')],
 [('Std 6–8 · club','Hover, control and obstacle courses with safety certification.'),
  ('Std 9–10 · club','Coded flight paths, mapping and payload challenges.'),
  ('Std 11–12 · club','Mission design, data analysis and exhibition demonstrations.')],
 [('Rescue drop','Deliver a light payload to a marked target zone.'),
  ('Campus mapper','Plan a safe route and present the map with data.'),
  ('Precision course','Timed gates teaching control, patience and teamwork.')],
 'What you see as principal: excitement with discipline — checklists, logs and students who respect safety as much as speed.'),
'take-home-stem-kits':("Homework parents can see moving.",
 [('Kit design','Guided levels with printed/visual instructions, safe components and a clear finish line each week.'),
  ('School link','Take-home builds mirror lab learning, so home practice strengthens class concepts.'),
  ('Parent visibility','Photo/video submission and term showcase turn homework into family pride.'),
  ('Support','Teacher check-ins and spare-part planning so no child stalls at home.')],
 [('Std 3–5','Build-and-play kits: simple robots, circuits and mechanisms.'),
  ('Std 6–8','Code-and-test kits: sensors, motors and weekly challenges.'),
  ('Std 9–12','Project kits: automation and product prototypes with pitch prep.')],
 [('Moving homework','A robot built at home, coded to complete a challenge.'),
  ('Solar home model','Energy concepts demonstrated on the family table.'),
  ('Inventor’s journal','Build logs that show iteration, not just the final photo.')],
 'What you see as principal: parents experiencing your school’s innovation at home — the strongest word-of-mouth there is. Contact for price.'),
'skill-lab-setup-for-schools':("From empty room to running lab, honestly planned.",
 [('Site study','We map your space, power, storage, student strength, grades and board before quoting anything.'),
  ('Transparent scope','Lab zones, toolkit sets, curriculum and teacher model itemised — contact kriyaavid@gmail.com for a school-specific quote.'),
  ('Setup sequence','Layout, installation, safety checks, teacher certification and first timetabled periods planned week by week.'),
  ('After launch','Co-teaching, maintenance audits, showcase support and termly growth reviews.')],
 [('Week 1–2','Site study, design and school approval of layout and scope.'),
  ('Setup phase','Installation, toolkit organisation, safety and display systems.'),
  ('Launch term','Teacher certification, co-taught periods and first showcase.')],
 [('Layout options','One-room and two-room plans matched to your building.'),
  ('Budget scenarios','Good / better / best scopes explained without pressure.'),
  ('Timetable fit','Period mapping for every grade band before you commit.')],
 'What you see as principal: a plan you can defend to management — scope, sequence and outcomes in writing before money moves.'),
'stem-education-india':("Future-ready, in an Indian school week.",
 [('Board-aware','Designed for CBSE, ICSE and State Board realities — periods, exams, PTMs and inspections included. Confirm current circulars.'),
  ('Language of building','Students learn by making: robotics, AI, IoT, electronics and fabrication in one pathway Std 3–12.'),
  ('Teacher-first','Trained teachers and certification mean innovation does not depend on one enthusiast.'),
  ('Parent proof','Showcases, portfolios and take-home builds make progress visible at home.')],
 [('Std 3–5','Wonder and foundations: build, circuit, code, present.'),
  ('Std 6–8','Engineering habits: design, test, data, teamwork.'),
  ('Std 9–12','Creation and careers: AI, automation, products, pitches.')],
 [('Community problem project','A solution for a real local need, presented publicly.'),
  ('Founder pitch day','Products costed, branded and defended before a panel.'),
  ('Portfolio wall','Years of builds showing growth from Std 3 to Std 12.')],
 'What you see as principal: a school known for building the future — with evidence parents can touch.'),
'free-skill-lab-demo':("Twenty minutes. The whole system, live.",
 [('What you see','The composite lab model, toolkit levels, Std 3–12 curriculum map and trained-teacher system — explained for your school.'),
  ('Who should attend','Principal, academic head and one science/computer teacher get the most from the session.'),
  ('What we ask','Your grades, student strength, available space and board — so the plan fits your school.'),
  ('What happens next','A school-specific layout and quote if you wish. No obligation, no pressure.')],
 [('Minutes 0–5','The locked-lab problem and the closed-loop solution.'),
  ('Minutes 5–15','Live builds, curriculum map and teacher model walkthrough.'),
  ('Minutes 15–20','Your space, timetable and next-step planning.')],
 [('Robot in motion','A student-style build explained level by level.'),
  ('Curriculum map','Std 3–12 progression on one page.'),
  ('Teacher model','How periods run without extra burden on your staff.')],
 'What you see as principal: enough in 20 minutes to decide with confidence. Email kriyaavid@gmail.com or comment LAB on @kriyaavid.'),
}

GUIDE_DETAILS['cbse-composite-skill-lab-requirements']=("Requirements, zone by zone — what to plan before you buy.",
 [('What it is (and is not)','A composite skill lab is a timetable-ready space where several skill sectors run together — robotics, electronics, AI and coding, IoT, fabrication and digital safety. It is not a storeroom of boxes or a photo-day showpiece. Fresh-affiliation schools need the lab before affiliation; schools already affiliated must establish it by 22 August 2027. Equipment lists in the CBSE guidelines booklet are suggestive — plan zones around the skill subjects you will actually timetable.'),
  ('Space: 600 sq ft, or 2×400 sq ft','CBSE Circular Skill-75/2024 (23 Aug 2024), restated in Skill-13/2026 (20 Mar 2026): one Composite Skill Lab of 600 sq ft for Classes VI–XII, or two labs of 400 sq ft each — one for VI–X, one for XI–XII.'),('Internet & power','Coding/AI stations and IoT builds need reliable connectivity and charging points planned into benching; offline-first activities keep periods running during outages.'),('Documents management usually asks for','Layout, zoned equipment list, curriculum map, teacher arrangement, safety/storage plan — planning guidance, not legal advice, confirm current circular.'),
  ('Equipment zones','Expect robotics benches, electronics and prototyping, coding/AI stations, IoT sensing, fabrication (3D printing) and supervised precision work — each with safety, storage and maintenance routines.'),
  ('Teachers & documents','A trained teacher in the room every week, KRIYAAVID L1–L3 internal certification for your faculty, plus layout, equipment list, curriculum map and evidence files ready for management and inspection review.')],
 [('Std 3–5 · Explore','Circuits, simple robots and block coding; CT & AI foundations (board curriculum Std 3–8).'),
  ('Std 6–8 · Build','Kaushal Bodh projects (Std 6–8) plus robotics, sensors, Python basics and IoT models in the composite lab.'),
  ('Std 9–12 · Create/Innovate','Skill subjects, AI, automation, fabrication and capstone products pitched to a panel.')],
 [('Requirements audit','Room, grades, board, timetable and existing kits mapped before any BOQ.'),
  ('Layout & BOQ','Itemised, school-specific bill of quantities — contact kriyaavid@gmail.com for price; no one-size quote.'),
  ('Launch & evidence','Teacher certification, co-taught periods, portfolios and a term showcase.')],
 'How KRIYAAVID helps: audit, layout, equipment, Std 3–12 curriculum and trained teachers as one loop, so the lab you approve is the lab that runs every week. Start with a free 20-minute demo.')
def guide_detail_html(slug):
    d=GUIDE_DETAILS.get(slug)
    if not d: return ''
    heading,specs,timetable,projects,evidence=d
    spec_html=''.join(f'<article class="spec reveal"><h3>{t}</h3><p>{x}</p></article>' for t,x in specs)
    rows=''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in timetable)
    return f'''<section><div class="kicker reveal">Specifications · timetable · student work</div><h2 class="reveal">{heading}</h2><div class="spec-grid">{spec_html}</div><div class="table-wrap reveal"><table><thead><tr><th>Grade band / stage</th><th>Example timetable</th></tr></thead><tbody>{rows}</tbody></table></div><h3 class="reveal" style="margin-top:44px;font-size:1.6rem">Example student projects</h3>{cards([(t,x,'') for t,x in projects])}<p class="evidence reveal">{evidence}</p></section>'''
GUIDE_IMG2={'cbse-composite-skill-lab-requirements':('18-student-microscope-lab.jpg','Planning space, zones and equipment before installation'),'composite-skill-lab':('18-student-microscope-lab.jpg','Measurement and observation in the composite lab'),'stem-lab-for-schools':('30-children-science-class.jpg','A science period with a trained teacher leading'),'robotics-lab-for-schools':('21-student-soldering-circuit.jpg','Wiring and soldering robot electronics safely'),'atl-tinkering-lab':('22-breadboard-wires-closeup.jpg','Breadboard prototyping in the tinkering lab'),'robot-kit-for-schools':('29-students-presenting-science.jpg','Students present the robot they built and coded'),'stem-kits-for-schools':('22-breadboard-wires-closeup.jpg','Toolkits matched to grade-wise build levels'),'ai-lab-for-schools':('23-girls-coding-laptop.jpg','Students coding AI projects together'),'iot-lab-for-schools':('26-hydroponics-greenhouse-india.jpg','Hydroponics and IoT sensing for smart farming'),'coding-curriculum-for-schools':('24-teacher-guiding-coding.jpg','A teacher guiding coding, pair by pair'),'kaushal-bodh':('29-students-presenting-science.jpg','Skill learning shown through student presentations'),'innovation-lab-for-schools':('30-children-science-class.jpg','Innovation periods inside the normal timetable'),'3d-printing-lab-for-schools':('25-3d-printing-precision.jpg','Precision parts printed in the FabBay'),'cybersecurity-for-students':('24-teacher-guiding-coding.jpg','Digital safety taught with teacher guidance'),'stem-teacher-training':('20-teacher-training-workshop.jpg','Hands-on teacher certification workshops'),'electronics-lab-for-schools':('21-student-soldering-circuit.jpg','Soldering circuits with safety routines'),'drone-lab-for-schools':('17-drone-flight-blue-sky.jpg','Drone flight, control and safety in club sessions'),'take-home-stem-kits':('28-solar-system-project-home.jpg','Take-home projects families can see and celebrate'),'skill-lab-setup-for-schools':('27-greenhouse-plant-check.jpg','Planning labs around real school spaces and needs'),'stem-education-india':('23-girls-coding-laptop.jpg','Future-ready students creating with technology'),'free-skill-lab-demo':('30-children-science-class.jpg','See a live skill period in your free demo')}

# Page-specific FAQs for the 20 guides (2026-12-18): visible FAQ + FAQPage schema stay identical;
# replaces the duplicated generic FAQ_STD on guide pages. Contact-for-price, no phone/address.
def _gfaq(topic_q, topic_a, extra_q, extra_a):
    return [(topic_q, topic_a), (extra_q, extra_a),
            ('Which classes and boards is this for?','Std 3–12 for CBSE, ICSE and State Board schools, with grade-band projects from Explore (Std 3–5) to Innovate (Std 11–12). Confirm your board\u2019s current circular.'),
            ('How much does it cost, and how do we start?','Pricing is school-specific \u2014 student strength, grades and scope decide the quote, so contact kriyaavid@gmail.com for price. Start with a free 20-minute demo; email kriyaavid@gmail.com or comment LAB on Instagram @kriyaavid.')]
GUIDE_FAQS={
'composite-skill-lab':_gfaq('What is a composite skill lab?','A single school lab where students learn skill subjects hands-on \u2014 robotics, electronics, AI, IoT and fabrication \u2014 with toolkits, a Std 3\u201312 curriculum and trained teachers, planned around 600 sq ft or 2\u00d7400 sq ft where the board framework allows.','Does KRIYAAVID only supply equipment?','No. KRIYAAVID brings the lab, STEM toolkits, curriculum and trained teachers as one system, so periods run every week instead of the lab staying locked.'),
'stem-lab-for-schools':_gfaq('What does a STEM lab for schools include?','Benches and zones for robotics, coding, AI, IoT, electronics and 3D printing, plus grade-wise toolkits, curriculum and trained teachers for Std 3\u201312.','Can a STEM lab fit our existing room?','Usually yes \u2014 layout, storage, charging and safety are mapped to the room you have. Share your space in the free demo and we plan around it.'),
'robotics-lab-for-schools':_gfaq('What do students do in a robotics lab?','Students design robot cars and devices, wire circuits, write code, test, fail and rebuild \u2014 progressing level by level from Std 3 to Std 12 with trained teachers.','Do teachers need prior robotics experience?','No. KRIYAAVID trained teachers co-teach in your timetable with L1\u2013L3 certification, so your staff need no extra periods.'),
'atl-tinkering-lab':_gfaq('Is KRIYAAVID affiliated with Atal Innovation Mission?','No. Atal Tinkering Labs are an Atal Innovation Mission / NITI Aayog programme. KRIYAAVID is an independent partner supporting tinkering setup, toolkits, curriculum and teacher training; we make no government affiliation claim.','Our ATL exists but is underused. Can you help?','Yes \u2014 structured Std 3\u201312 projects, maintained toolkits and trained teachers turn an occasional-use space into weekly timetabled periods.'),
'robot-kit-for-schools':_gfaq('What comes with a KRIYAAVID robot kit?','Grade-wise build guides, coding activities and trained-teacher support, so students finish working robots instead of half-built models.','Are robot kits for one class or the whole school?','Kits are levelled across Std 3\u201312 bands, so the same lab pathway grows with students year after year.'),
'stem-kits-for-schools':_gfaq('What STEM kits do schools get?','Robotics, electronics, IoT, AI and 3D-printing toolkits matched to grade-wise build levels, with curriculum and trained teachers.','Are kits reusable across batches?','Yes \u2014 toolkits are organised for repeated timetabled use, with storage, charging and maintenance routines planned in.'),
'ai-lab-for-schools':_gfaq('What do students learn in an AI lab?','Applied AI by building: devices that see, sense and report back, plus coding from blocks to Python, mapped across Std 3\u201312 grade bands.','Is AI taught only on screens?','No \u2014 AI concepts are tied to real devices and sensor data, so students test predictions against the physical world.'),
'iot-lab-for-schools':_gfaq('What IoT projects do students build?','Sensor projects such as smart irrigation, air-quality and energy monitors that collect live data and trigger real actions.','Does IoT need advanced coding first?','No \u2014 students start with guided builds and block coding, then progress to Python and data dashboards by grade band.'),
'coding-curriculum-for-schools':_gfaq('How does the coding curriculum progress?','Block coding in junior bands, then Python, robotics control, AI and IoT projects \u2014 each level ending in a working build, Std 3\u201312.','Does coding replace computer periods?','It strengthens them: computational thinking and coding are mapped to board themes and run inside the normal timetable.'),
'kaushal-bodh':_gfaq('How does KRIYAAVID support Kaushal Bodh?','Skill-education themes are delivered through hands-on projects in regular periods, with trained teachers and documented student evidence. Confirm your board\u2019s current circular.','Does Kaushal Bodh add burden on our teachers?','No \u2014 KRIYAAVID trained teachers co-teach with ready lesson packs, so sessions run without extra load on your faculty.'),
'innovation-lab-for-schools':_gfaq('What is an innovation lab in a school?','A timetabled space where students design, prototype, test and pitch real products \u2014 not a display room used once a term.','How is innovation assessed?','Through documented builds, portfolios and showcase presentations parents and principals can see.'),
'3d-printing-lab-for-schools':_gfaq('What do students 3D print?','Custom parts and enclosures for their own devices \u2014 designed, printed, tested and improved in the FabBay.','Is 3D printing safe for younger students?','Yes, with adult-supervised precision zones, safety routines and grade-appropriate design tasks for Std 3\u201312.'),
'cybersecurity-for-students':_gfaq('What cybersecurity do school students learn?','Digital safety, passwords, privacy, phishing awareness and safe online behaviour, taught age-appropriately across Std 3\u201312.','Is this hacking training?','No \u2014 it is defensive digital literacy and safe-device habits, with teacher guidance throughout.'),
'stem-teacher-training':_gfaq('How are teachers trained?','L1\u2013L3 certification with hands-on benches and co-teaching in real periods, so no lab opens with an untrained teacher.','How long does certification take?','Training is planned around your timetable in small cohorts; scope is agreed after the free demo based on grades and subjects.'),
'electronics-lab-for-schools':_gfaq('What electronics do students learn?','Circuits, breadboard prototyping, sensors and safe soldering with adult supervision, progressing by grade band Std 3\u201312.','Is soldering safe in school?','Yes, in supervised zones with PPE, magnifiers, e-stops and clear safety routines before any precision work.'),
'drone-lab-for-schools':_gfaq('What do students learn with drones?','Flight control, coding, sensors and safety routines in club and lab sessions, progressed level by level.','Where do drones fly?','In designated safe areas under teacher supervision, following your school\u2019s rules and applicable regulations.'),
'take-home-stem-kits':_gfaq('What are take-home STEM kits?','Guided builds students complete at home \u2014 wiring, code and safety sheet included \u2014 so families see homework that moves.','Do parents need technical knowledge?','No \u2014 guides are step-by-step for students, and teachers support the build in class before and after.'),
'skill-lab-setup-for-schools':_gfaq('How is a skill lab set up, step by step?','Site study and layout approval, installation with safety and storage systems, teacher certification, then first timetabled periods and showcase.','How much space does setup need?','Plan around 600 sq ft, or 2\u00d7400 sq ft where the board framework allows; we map the plan to your actual room.'),
'stem-education-india':_gfaq('Why STEM education in Indian schools now?','Skill education and computational thinking are now part of board expectations; hands-on labs turn that into weekly student evidence. Confirm current circulars.','Which boards does KRIYAAVID serve?','CBSE, ICSE and State Board schools, Std 3\u201312, including Kaushal Bodh and CT & AI themes.'),
'cbse-composite-skill-lab-requirements':[('What space is needed for a CBSE composite skill lab?','Plan around 600 sq ft, or 2×400 sq ft where the board framework allows, with safe benching, storage and charging for a class section. Confirm the latest CBSE circular for your school.'),
('What equipment is included?','Equipment zones for robotics, electronics, coding/AI, IoT, fabrication and digital safety, with toolkits matched to Std 3–12 grade bands and maintenance routines planned in.'),
('Who teaches in the composite skill lab?','Trained KRIYAAVID co-teachers run periods alongside your faculty, who certify through L1–L3 — so the lab never depends on one person.'),
('How much does a CBSE composite skill lab cost?','School-specific BOQ after a free demo: strength, grades, room readiness, zones and teacher model decide it. Contact kriyaavid@gmail.com for price.')],
'free-skill-lab-demo':_gfaq('What happens in the free 20-minute demo?','The composite lab model, toolkit levels, Std 3\u201312 curriculum map and trained-teacher system, explained for your school\u2019s grades, space and board.','Who should attend the demo?','The principal, academic head and one science or computer teacher get the most from the session. No obligation afterwards.'),
}

# Reword repeated guide tail Qs per topic (visible = schema, same tuples)
_GUIDE_SHORT={'composite-skill-lab':'a composite skill lab','stem-lab-for-schools':'a STEM lab','robotics-lab-for-schools':'a robotics lab','atl-tinkering-lab':'ATL tinkering support','robot-kit-for-schools':'a robot kit programme','stem-kits-for-schools':'a STEM toolkit programme','ai-lab-for-schools':'an AI lab','iot-lab-for-schools':'an IoT lab','coding-curriculum-for-schools':'the coding curriculum','kaushal-bodh':'Kaushal Bodh support','innovation-lab-for-schools':'an innovation lab','3d-printing-lab-for-schools':'a 3D printing lab','cybersecurity-for-students':'cybersecurity','stem-teacher-training':'STEM teacher training','electronics-lab-for-schools':'an electronics lab','drone-lab-for-schools':'a drone lab','take-home-stem-kits':'a take-home STEM kit programme','skill-lab-setup-for-schools':'skill lab setup','stem-education-india':'STEM education','free-skill-lab-demo':'the free demo'}
for _slug,_short in _GUIDE_SHORT.items():
    _f=GUIDE_FAQS[_slug]
    GUIDE_FAQS[_slug]=_f[:2]+[(f'Which classes and boards is {_short} for?',_f[2][1]),(f'How much does {_short} cost, and how do we start?',_f[3][1])]

# Unique intent sections (2026-12-18 ATL/STEM/Composite/CBSE pushes): one per page, natural copy.
def _extra(h,body): return f'<section><div class="kicker reveal">Principal’s guide</div><h2 class="reveal">{h}</h2><p class="lead reveal">{body}</p></section>'
GUIDE_EXTRA={
'atl-tinkering-lab':_extra('Already have an ATL? Revive it in one term.','Most tinkering rooms go quiet after inauguration — no timetable slot, kits locked away, one teacher carrying everything. KRIYAAVID audits your room, benches, kits and timetable, repairs the project pipeline for Std 3–12, and co-teaches weekly periods until your own faculty run the room with confidence. Maintenance is part of the system: safety cards, storage routines, termly kit checks and a showcase wall, so the lab stays inspection-ready and parent-visible.')+_extra('ATL vs composite skill lab — which does your school need?','An ATL is a tinkering/innovation space; a <a href="../composite-skill-lab/">composite skill lab</a> integrates robotics, AI, IoT, electronics, 3D fabrication and coding into one timetabled Std 3–12 system (lab mandate Std 6–12). Schools with an existing ATL usually need curriculum, maintained toolkits and trained teachers to make it weekly. Schools planning fresh often build the composite lab and run tinkering inside it. KRIYAAVID supports both paths — confirm your board’s current circular, then book the free demo and we map the right route for your grades and space.'),
'stem-lab-for-schools':_extra('STEM lab or composite skill lab — which does your school need?','A STEM lab is the working core: robotics, coding, AI, IoT, electronics and 3D printing in one timetabled space for Std 3–12. A composite skill lab is the wider board framework that can also include design, digital safety and other skill sectors. Many schools start with the STEM core and grow into the composite framework. Compare the <a href="../composite-skill-lab/">composite skill lab blueprint</a>, then see <a href="../skill-lab-setup-for-schools/">STEM lab setup, installation and AMC</a> for how the room, storage, charging and safety are planned. CBSE, ICSE and State Board schools use the same lab differently — periods, grade bands and assessment evidence are mapped to your board and timetable, including Kaushal Bodh (Std 6–8) and CT & AI (Std 3–8) where they apply. Confirm your board’s current circular.'),
'skill-lab-setup-for-schools':_extra('What decides STEM lab cost? (No honest one-price quote)','STEM lab cost depends on student strength, grades covered, room readiness, equipment zones, the teacher model and maintenance scope. That is why KRIYAAVID shares an itemised, school-specific BOQ after a free demo instead of publishing one price for every school — contact kriyaavid@gmail.com for price. The BOQ separates one-time setup (benches, zones, storage, charging, safety) from recurring support (toolkit replenishment, maintenance/AMC, teacher certification), so principals can phase the lab without locking money into equipment nobody is trained to run. Start from <a href="../stem-lab-for-schools/">what a STEM lab includes</a>, then plan installation around your actual room.'),
'robotics-lab-for-schools':_extra('Robotics levels, Std 3 to Std 12','Std 3–5 (Explore): simple robots, sensors and block coding in short build cycles. Std 6–8 (Build): robot cars, line-following, wiring and Python basics — one working model every few weeks. Std 9–10 (Create): automation, IoT-linked robots and competition-ready builds. Std 11–12 (Innovate): capstone systems students can explain, document and showcase. Every level ends with a robot that moves and a student who can explain why. Kits behind these levels are detailed in <a href="../robot-kit-for-schools/">robot kits for schools</a>; teachers are trained alongside through <a href="../stem-teacher-training/">in-school STEM teacher training</a>.'),
'robot-kit-for-schools':_extra('Choosing a robot kit by grade, not by box','A Std 3 robot kit and a Std 12 robot kit should not be the same box. Younger students need guided builds, large safe components and block coding; middle school needs sensors, motors and debugging; senior students need programmable controllers, data and open-ended challenges. KRIYAAVID levels kits by grade band, with build guides, coding activities, storage and charging routines, and trained-teacher support — classroom sets for the lab, and <a href="../take-home-stem-kits/">take-home STEM kits</a> where homework should move. Pricing is school-specific: contact kriyaavid@gmail.com for price and a demo. The wider toolkit range sits in <a href="../stem-kits-for-schools/">STEM kits and toolkits</a>.'),
'stem-kits-for-schools':_extra('Toolkits that survive a school timetable','School STEM kits fail on logistics, not ideas: missing parts, flat batteries, no storage, one teacher who knows where things are. KRIYAAVID toolkits are organised for repeated timetabled use — labelled trays, charging points, replenishment planning and maintenance routines — across robotics, electronics, IoT, AI and 3D printing, matched to Std 3–12 build levels. <a href="../electronics-lab-for-schools/">Electronics benches</a> and <a href="../robot-kit-for-schools/">robot kits</a> plug into the same system, so one lab period never waits on one missing component.'),
'innovation-lab-for-schools':_extra('Innovation lab, STEM lab, ATL — the honest difference','A STEM lab teaches defined disciplines every week. An innovation lab adds open-ended design: students prototype, test, cost and pitch their own products. An Atal Tinkering Lab is a government programme space; KRIYAAVID is an independent partner and makes no affiliation claim, but can support tinkering activity with curriculum, toolkits and trained teachers. Schools do not need three rooms — they need one space with a timetable, a trained teacher and a showcase. Most start with <a href="../stem-lab-for-schools/">the STEM lab</a> and layer innovation projects on top.'),
'stem-education-india':_extra('The STEM curriculum, grade band by grade band','Std 3–5 explore circuits, simple robots and block coding. Std 6–8 build with sensors, Python and data. Std 9–10 create automation and AI-linked projects. Std 11–12 innovate with capstones tied to future study and work. That progression — not a one-day workshop — is STEM education a principal can timetable, a teacher can run and a parent can see at showcase. The coding strand is detailed in the <a href="../coding-curriculum-for-schools/">coding and computational thinking curriculum</a>; the room it runs in is the <a href="../stem-lab-for-schools/">STEM lab for schools</a>.'),
'stem-teacher-training':_extra('In-school training vs the teacher academy','In-school STEM teacher training happens in your lab, in your timetable: KRIYAAVID co-teaches real periods while your existing staff certify through L1–L3, so confidence is built on your students, your kits and your bell schedule. The <a href="../teacher-training/">teacher training academy</a> is the deeper certification pathway for teachers who will lead the programme. Either way, no lab opens with an untrained teacher — that is how labs stay unlocked. Robotics staff start from the <a href="../robotics-lab-for-schools/">robotics lab levels</a>.'),
'take-home-stem-kits':_extra('What parents actually see','A take-home STEM kit is finished homework parents can watch move: a robot built, coded and explained by their child, with a safety sheet and step-by-step guide — no technical knowledge needed at home. Teachers introduce the build in class, students complete it at home, and the next period starts with showing, not checking copies. Schools pair take-home kits with the <a href="../stem-kits-for-schools/">classroom STEM toolkits</a> so home and lab reinforce the same level.'),
'cbse-composite-skill-lab-requirements':_extra('Equipment list, zone by zone','Plan robotics benches, electronics and prototyping, coding/AI stations, IoT sensing, fabrication (3D printing) and supervised precision work — each with storage, charging, safety and maintenance notes. The CBSE guidelines booklet lists are suggestive, not a fixed mandatory BOM: zones follow the skill subjects you timetable for Std 6–12, inside KRIYAAVID’s Std 3–12 programme. Bengaluru campuses: see <a href="../locations/bengaluru/">zone-wise planning</a>.'),
'composite-skill-lab':_extra('ATL vs composite skill lab, in one line each','An ATL is a tinkering space; a composite skill lab is the timetabled Std 6–12 board framework (KRIYAAVID programme Std 3–12) integrating robotics, AI, IoT, electronics, fabrication and coding. Existing ATL? <a href="../atl-tinkering-lab/">Revive an underused ATL</a> with curriculum and teachers. Planning fresh? Build the composite lab and tinker inside it.'),
}
GUIDE_FAQS_EXTRA={
'stem-lab-for-schools':('STEM lab or composite skill lab — which first?','Start with the STEM core (robotics, coding, AI, IoT, electronics, 3D printing) timetabled weekly, then grow into the wider composite framework. KRIYAAVID maps both to your board and space in the free demo.'),
'robotics-lab-for-schools':('How is robotics progress assessed?','Through documented builds, code and showcase presentations each term — students explain what their robot does and why, level by level from Std 3 to Std 12.'),
'robot-kit-for-schools':('Can we start with one grade band?','Yes. Many schools start with one band (for example Std 6–8), prove the timetable, then extend kits across Std 3–12. Pricing is school-specific — contact kriyaavid@gmail.com for price.'),
'stem-kits-for-schools':('Who maintains the toolkits?','Storage, charging, replenishment and maintenance routines are planned into the programme, with trained teachers running them in normal periods.'),
'stem-education-india':('Does STEM replace science or computer periods?','No. It strengthens them: hands-on builds make science and computational thinking visible, mapped to your board and timetable.'),
'stem-teacher-training':('What if a trained teacher leaves?','Co-teaching plus KRIYAAVID L1–L3 internal certification across your staff means the programme never depends on one person.'),
'take-home-stem-kits':('Is take-home work assessed?','Students show and explain their build in the next period; teachers record progress by level, not by copy-checking.'),
'innovation-lab-for-schools':('Do students need an existing STEM lab first?','No, but innovation works best on a timetabled STEM core. KRIYAAVID can plan both in one space.'),
'skill-lab-setup-for-schools':('Can setup be phased?','Yes. Zones, kits and teacher certification can phase by grade band; the BOQ separates one-time setup from recurring support.'),
'composite-skill-lab':('What is the CBSE composite skill lab timeline?','Schools already affiliated to CBSE must establish the lab by 22 August 2027 (Circular Skill-13/2026, following Skill-75/2024); fresh affiliation needs it as a prerequisite. Confirm the latest circular. KRIYAAVID sequences audit, layout, equipment, Std 3–12 curriculum and teacher readiness so the lab runs weekly well before any inspection.'),
}
for _s,_qa in GUIDE_FAQS_EXTRA.items():
    _f=GUIDE_FAQS[_s]; GUIDE_FAQS[_s]=_f[:2]+[_qa]+_f[2:]
# ATL guide: cost FAQ moves to India page; projects FAQ instead
_f=GUIDE_FAQS['atl-tinkering-lab']
GUIDE_FAQS['atl-tinkering-lab']=_f[:3]+[('What projects do students build in the ATL?','Std 3–5 explore circuits and simple robots; Std 6–8 build sensor and IoT models; Std 9–10 create AI/automation and 3D-fabricated products; Std 11–12 run capstone innovations with costing and pitching — documented every term for PTM and exhibitions.')]
# Kaushal: precise classes + hours FAQs
_f=GUIDE_FAQS['kaushal-bodh']
GUIDE_FAQS['kaushal-bodh']=_f[:2]+[('Which classes are Kaushal Bodh for?','Kaushal Bodh is the CBSE Std 6–8 skill-education subject (mandatory in Classes VI–VIII from 2026-27). KRIYAAVID supports it inside our Std 3–12 programme, and serves ICSE and State Board schools with equivalent skill-education planning. Confirm your board’s current circular.'),('How many hours does Kaushal Bodh need?','Planning guidance: about 110 hours a year in Std 6–8 across the three Forms of Work projects (nine projects across Std 6–8). We map those hours into your existing timetable with trained co-teachers, so no period is borrowed from core subjects without a plan. Confirm your board’s current circular.'),('What is a Kaushal Mela?','A showcase where Std 6–8 students present, demonstrate and explain their Kaushal Bodh projects to parents, teachers and school leadership — the visible evidence that skill periods produced working outcomes, not files. KRIYAAVID plans the project pipeline, documentation and presentation practice so the Mela is ready every year.')]+_f[3:]
# Requirements: circular-cited space + deadline + internet FAQs
_f=GUIDE_FAQS['cbse-composite-skill-lab-requirements']
GUIDE_FAQS['cbse-composite-skill-lab-requirements']=[('What space is needed for a CBSE composite skill lab?','CBSE Circular Skill-75/2024 (23 Aug 2024), restated in Skill-13/2026 (20 Mar 2026): one Composite Skill Lab of 600 sq ft for Classes VI–XII, or two labs of 400 sq ft each — one for VI–X, one for XI–XII. Confirm the latest CBSE circular for your school.')]+_f[1:]+[('What is the CBSE composite skill lab deadline?','Schools already affiliated to CBSE must establish the lab by 22 August 2027 (Circular Skill-13/2026, following Skill-75/2024). Schools seeking fresh affiliation need it as a prerequisite. Confirm the latest CBSE circular for your school.'),('What internet does a composite skill lab need?','Coding/AI stations and IoT builds need reliable connectivity and charging points planned into benching; offline-first activities keep periods running during outages.')]
# Dec-19 hand-added verified section + FAQs folded in 2026-12-21 (byte-identical to live page):
REQ_VERIFIED="""<section class="reveal" id="one-lab-three-mandates"><div class="kicker">Verified against CBSE circulars · 26 Dec 2026</div><h2>One lab, three mandates.</h2>
<p class="lead">CBSE requires every affiliated school to establish a Composite Skill Lab (Circular Skill-75/2024, 23 Aug 2024). Schools are advised to provide one 600 sq ft lab for Classes VI–XII, or two 400 sq ft labs — VI–X and XI–XII. Fresh-affiliation schools need it before affiliation; existing schools by 22 August 2027 (Skill-13/2026). KRIYAAVID designs, equips and runs such labs inside a Std 3–12 programme — lab, STEM toolkits, curriculum and trained teachers. Contact for price: kriyaavid@gmail.com.</p>
<div class="table-wrap reveal"><table><thead><tr><th>Requirement</th><th>Source</th><th>Mandatory or advisory</th></tr></thead><tbody>
<tr><td>Establish a Composite Skill Lab with necessary equipment</td><td><a href="https://cbseacademic.nic.in/web_material/Circulars/2024/75_Circular_2024.pdf" target="_blank" rel="noopener noreferrer">Skill-75/2024</a></td><td>Mandatory — "must establish"</td></tr>
<tr><td>One 600 sq ft lab (VI–XII) or two 400 sq ft labs (VI–X, XI–XII)</td><td>Skill-75/2024</td><td>Advised configuration</td></tr>
<tr><td>Lab required before fresh affiliation</td><td>Skill-75/2024 + <a href="https://cbseacademic.nic.in/web_material/Circulars/2026/13_Circular_2026.pdf" target="_blank" rel="noopener noreferrer">Skill-13/2026</a></td><td>Mandatory prerequisite</td></tr>
<tr><td>Existing affiliated schools: lab by 22 August 2027</td><td>Skill-13/2026</td><td>Mandatory date; no penalty stated in the circulars</td></tr>
<tr><td>Equipment/tool lists in the CBSE guidelines booklet</td><td>Skill-13/2026 + <a href="https://cbseacademic.nic.in/web_material/skilledu/comp_skill_lab.pdf" target="_blank" rel="noopener noreferrer">guidelines booklet</a></td><td>Suggestive — adopt based on readiness and requirements</td></tr>
</tbody></table></div>
<p>The same room also serves two more mandates. <b>Kaushal Bodh</b> (Grades 6–8) runs three projects a year — one per Form of Work, nine across Grades 6–8 — at about 30 hours per project, inside about 110 hours of skill education a year (approx. 160 periods) in the timetable — the Skill-81/2025 annexure asks schools to allocate two consecutive periods, twice a week, excluding exam time, with continuous, process-oriented assessment at a suggested 20% theory / 80% practical and a Kaushal Mela (skill fair) showcase at the end of the academic year. <b>CT &amp; AI</b> runs Classes 3–8 (Circular Acad-15/2026, 1 April 2026, launching the curriculum framework; resource books in Acad-18/2026) with suggested time of 50 hours a year in Classes 3–5 and 100 hours a year in Classes 6–8. One Composite Skill Lab timetable can absorb all three — KRIYAAVID plans it with your teachers for Std 3–12, Bengaluru-based, contact for price. KRIYAAVID is not affiliated with CBSE; we design with reference to published CBSE guidelines. Confirm the latest circular for your school.</p>
<p><a href="../cbse-skill-lab-deadline-2027/">CBSE deadline timeline →</a> · <a href="../composite-skill-lab-equipment-list/">Equipment list, honestly labelled →</a> · <a href="../kaushal-bodh/">Kaushal Bodh →</a> · <a href="../ai-ct-lab/">CT &amp; AI lab →</a> · <a href="../free-demo/">Free 20-minute demo →</a></p></section>
"""
GUIDE_PRE_FAQ={'cbse-composite-skill-lab-requirements':REQ_VERIFIED}
GUIDE_FAQS['cbse-composite-skill-lab-requirements']+=[
('Which classes use the Composite Skill Lab?',"The CBSE space norm covers Classes VI–XII. KRIYAAVID's programme runs Std 3–12, so younger students build foundations before Std 6 and seniors extend into skill subjects and capstones."),
('Is KRIYAAVID affiliated with CBSE?','No. KRIYAAVID is an independent Bengaluru-based STEM education company; our labs are designed with reference to published CBSE guidelines.'),
('How much time do Kaushal Bodh and CT & AI need?','Kaushal Bodh in Grades 6–8 is three projects a year, about 30 hours per project. CT & AI runs Classes 3–8 with suggested time of 50 hours a year in Classes 3–5 and 100 hours a year in Classes 6–8 (CBSE Circular Acad-15/2026 launching the CT & AI Curriculum Framework; resource books followed in Acad-18/2026). One Composite Skill Lab timetable can serve both — KRIYAAVID plans it with your teachers for Std 3–12.'),
('Is Kaushal Bodh assessment mostly practical?',"CBSE's Kaushal Bodh curriculum suggests 20% theory and 80% practical, assessed continuously through written work, viva, activity book, portfolio and teacher observation. That is why the lab needs storage for student work, not only kits."),
]

GUIDE_EXTRA['kaushal-bodh']=GUIDE_EXTRA.get('kaushal-bodh','')+_extra('Kaushal Bodh hours, projects and the Kaushal Mela — planning guidance','Std 6–8 Kaushal Bodh runs on three Forms of Work — Life Forms, Machines &amp; Materials, and Human Services — with nine projects across Std 6–8 and planning guidance of about <b>110 hours a year</b> of project time. Sample mapping: a Life Forms project grows and measures a smart greenhouse; a Machines &amp; Materials project builds a sensor device students can repair; a Human Services project solves a real school need and is maintained by students. Each project ends documented — portfolio, viva and demonstration — and the year closes with a <b>Kaushal Mela</b> showcase for parents and leadership. KRIYAAVID maps the hours into your timetable with trained co-teachers inside the composite skill lab; confirm your board’s current circular, and pair it with <a href="../ai-ct-lab/">CT &amp; AI (Std 3–8)</a> planning under Acad-15/2026 (CT &amp; AI Curriculum Framework; resource books in Acad-18/2026).')
GUIDE_EXTRA['kaushal-bodh']+='<section><div class="kicker reveal">Forms of Work, grade by grade</div><h2 class="reveal">Kaushal Bodh implementation table for principals.</h2><p class="lead reveal">Kaushal Bodh is the CBSE Std 6-8 skill-education subject, delivered inside the wider KRIYAAVID Std 3-12 programme. Confirm the current circular (Skill-81/2025) for your school.</p><div class="table-wrap reveal"><table><thead><tr><th>Form of Work</th><th>Example build</th><th>Evidence</th></tr></thead><tbody><tr><td>Life Forms</td><td>Smart greenhouse: sense, water, measure growth</td><td>Growth log, portfolio, viva</td></tr><tr><td>Machines &amp; Materials</td><td>Sensor device students can open, repair and explain</td><td>Working product, repair notes</td></tr><tr><td>Human Services</td><td>Solve a real school need and maintain it</td><td>Service record, user feedback</td></tr></tbody></table></div><p class="reveal">Planning guidance is about 110 hours a year across Std 6-8, mapped into regular periods — not added on top of your teachers load. KRIYAAVID provides lesson packs, toolkits and trained co-teachers, with assessment evidence each term and a Kaushal Mela showcase to close the year. Contact for price: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.</p></section>'
GUIDE_NEXT={
'composite-skill-lab':'<p class="reveal">Ready for numbers? The <a href="../composite-lab/">skill lab proposal, quotation and compliance</a> page explains the itemised BOQ, and the <a href="../makerspace-manager/">My Lab workspace</a> shows how builds are tracked once the lab opens. Planning space and equipment first? Read the <a href="../cbse-composite-skill-lab-requirements/">CBSE composite skill lab requirements</a>, and see <a href="../free-skill-lab-demo/">what the 20-minute principal demo covers</a>. Skill-education periods inside the lab follow <a href="../kaushal-bodh/">Kaushal Bodh (Std 6–8)</a> and <a href="../ai-ct-lab/">CT &amp; AI (Std 3–8)</a> themes, extended across Std 3–12.</p>',
'stem-lab-for-schools':'<p class="reveal">Government schools should also see <a href="../csr-partners/">how CSR partners fund school labs</a>, while principals comparing scope can start with the <a href="../composite-lab/">proposal and compliance</a> route.</p>',
'robotics-lab-for-schools':'<p class="reveal">Student builds and bench time are tracked in the <a href="../makerspace-manager/">makerspace manager</a>, and the term-wise project sequences are listed in the <a href="../catalog/">project catalog</a>. Add a <a href="../drone-lab-for-schools/">drone club as the showcase layer</a> once robotics levels are running.</p>',
'atl-tinkering-lab':'<p class="reveal">A tinkering room stays alive when benches are booked and builds are evidenced — that is what the <a href="../makerspace-manager/">My Lab workspace</a> is for. Schools outside Karnataka can see <a href="../atl-tinkering-lab-india/">ATL support across India</a>.</p>',
'robot-kit-for-schools':'<p class="reveal">The full term-wise sequences behind these kits are in the <a href="../catalog/">13-project catalog</a>, with prices shared school by school — contact for price. Robotics sits inside <a href="../stem-kits-for-schools/">the wider STEM toolkit</a> for every grade band.</p>',
'stem-kits-for-schools':'<p class="reveal">See the actual builds in the <a href="../catalog/">take-home project catalog</a>, or how kits continue at home with <a href="../take-home-stem-kits/">take-home STEM kits</a>.</p>',
'ai-lab-for-schools':'<p class="reveal">Try the thinking first in the <a href="../ai-ct-lab/">AI &amp; CT playground</a>, and see how students stay safe online in the <a href="../cybersecurity-for-students/">cybersecurity curriculum</a>, with <a href="../iot-lab-for-schools/">devices that sense and report back</a>.</p>',
'iot-lab-for-schools':'<p class="reveal">IoT projects pair naturally with <a href="../electronics-lab-for-schools/">electronics benches</a> and safe-device habits from the <a href="../cybersecurity-for-students/">cybersecurity curriculum</a> — then take sensing airborne with <a href="../drone-lab-for-schools/">sensors that fly</a>.</p>',
'coding-curriculum-for-schools':'<p class="reveal">Younger students can start with the playable <a href="../ai-ct-lab/">computational-thinking games</a>; older bands add <a href="../cybersecurity-for-students/">cybersecurity and digital safety</a>.</p>',
'kaushal-bodh':'<p class="reveal">Kaushal Bodh periods run best inside a <a href="../composite-skill-lab/">composite skill lab</a> with <a href="../teacher-training/">certified, co-teaching faculty</a> — no extra periods for your staff. Board planning starts with the <a href="../cbse-composite-skill-lab-requirements/">CBSE lab requirements</a>, inside wider <a href="../stem-education-india/">STEM education across boards</a>, paired with <a href="../ai-ct-lab/">CT &amp; AI (Std 3–8)</a>.</p>',
'innovation-lab-for-schools':'<p class="reveal">Innovation needs a system behind the room: <a href="../makerspace-manager/">bench booking and build tracking</a>, plus an <a href="../incubation/">incubation pipeline</a> that ends on a showcase stage, built on <a href="../stem-lab-for-schools/">the STEM lab underneath the innovation room</a>.</p>',
'3d-printing-lab-for-schools':'<p class="reveal">Printers and precision machines are booked and safety-gated through the <a href="../makerspace-manager/">makerspace manager</a>, so FabBay time is fair across sections.</p>',
'cybersecurity-for-students':'<p class="reveal">Cybersecurity sits inside the wider <a href="../ai-lab-for-schools/">AI and coding curriculum</a> for Std 3–12, taught by trained teachers in regular periods.</p>',
'stem-teacher-training':'<p class="reveal">Schools that want the full certification pathway can compare the <a href="../teacher-training/">teacher training academy</a> — L1 to L3, hands-on and small-cohort. New robotics staff can preview the <a href="../robotics-lab-for-schools/">robotics lab levels</a> they will teach, and ATL schools the <a href="../atl-tinkering-lab-india/">ATL mentor &amp; teacher training in India</a> route.</p>',
'electronics-lab-for-schools':'<p class="reveal">Electronics benches feed directly into <a href="../iot-lab-for-schools/">IoT projects</a> and club builds like the <a href="../drone-lab-for-schools/">drone lab</a>.</p>',
'drone-lab-for-schools':'<p class="reveal">Drone clubs work best as the showcase layer of a <a href="../robotics-lab-for-schools/">robotics lab</a>, with builds documented term by term.</p>',
'take-home-stem-kits':'<p class="reveal">Every take-home sequence comes from the <a href="../catalog/">project catalog</a> — 13 builds planned like a curriculum, not picked like toys. Parents asking why: see <a href="../stem-education-india/">STEM education in India</a>, grade band by grade band.</p>',
'skill-lab-setup-for-schools':'<p class="reveal">Before installation comes paperwork: the <a href="../composite-lab/">proposal, quotation and compliance</a> page covers the BOQ and documentation. Funded routes for government schools are on the <a href="../csr-partners/">CSR partners</a> page. Planning a STEM-first room? Start with <a href="../stem-lab-for-schools/">what a STEM lab includes</a>.</p>',
'stem-education-india':'<p class="reveal">Start with <a href="../stem-lab-for-schools/">what a STEM lab includes</a>, then see <a href="../locations/">where KRIYAAVID works with schools</a>, and how <a href="../csr-partners/">CSR funding</a> brings the same labs to government schools.</p>',
'cbse-composite-skill-lab-requirements':'<p class="reveal">Next step: the <a href="../composite-lab/">proposal, quotation and compliance</a> page turns these requirements into an itemised BOQ, and <a href="../skill-lab-setup-for-schools/">lab setup and installation</a> covers what happens on site. Karnataka schools can also see <a href="../composite-skill-lab-karnataka/">district planning</a>. Bengaluru campuses: see <a href="../locations/bengaluru/">zone-wise planning</a>.</p>',
'free-skill-lab-demo':'<p class="reveal">After the demo, most principals ask for the <a href="../composite-lab/">itemised proposal</a> or browse the <a href="../catalog/">project catalog</a> with their academic team.</p>'}
for i,(slug,title,desc,h1,intro,img) in enumerate(GUIDES):
    img2,cap2=GUIDE_IMG2.get(slug,(img,title))
    kws=json.load(open(os.path.expanduser('~/workspace/kriyaavid/seo/page-meta-keywords.json'))).get(slug) or KEYWORDS[i*10:(i+1)*10]
    _rel={'cbse-composite-skill-lab-requirements':['composite-skill-lab','skill-lab-setup-for-schools','kaushal-bodh'],'composite-skill-lab':['cbse-composite-skill-lab-requirements','skill-lab-setup-for-schools','robotics-lab-for-schools'],'stem-lab-for-schools':['robotics-lab-for-schools','stem-kits-for-schools','skill-lab-setup-for-schools'],'robotics-lab-for-schools':['robot-kit-for-schools','stem-lab-for-schools','stem-teacher-training'],'atl-tinkering-lab':['innovation-lab-for-schools','composite-skill-lab','3d-printing-lab-for-schools'],'robot-kit-for-schools':['robotics-lab-for-schools','stem-kits-for-schools','take-home-stem-kits'],'stem-kits-for-schools':['robot-kit-for-schools','electronics-lab-for-schools','take-home-stem-kits'],'ai-lab-for-schools':['coding-curriculum-for-schools','iot-lab-for-schools','cybersecurity-for-students'],'iot-lab-for-schools':['electronics-lab-for-schools','ai-lab-for-schools','robotics-lab-for-schools'],'coding-curriculum-for-schools':['ai-lab-for-schools','kaushal-bodh','robotics-lab-for-schools'],'kaushal-bodh':['composite-skill-lab','coding-curriculum-for-schools','stem-teacher-training'],'innovation-lab-for-schools':['stem-lab-for-schools','robotics-lab-for-schools','3d-printing-lab-for-schools'],'3d-printing-lab-for-schools':['innovation-lab-for-schools','composite-skill-lab','electronics-lab-for-schools'],'cybersecurity-for-students':['ai-lab-for-schools','coding-curriculum-for-schools','stem-education-india'],'stem-teacher-training':['robotics-lab-for-schools','stem-lab-for-schools','kaushal-bodh'],'electronics-lab-for-schools':['iot-lab-for-schools','robotics-lab-for-schools','stem-kits-for-schools'],'drone-lab-for-schools':['robotics-lab-for-schools','innovation-lab-for-schools','robot-kit-for-schools'],'take-home-stem-kits':['stem-kits-for-schools','robot-kit-for-schools','stem-education-india'],'skill-lab-setup-for-schools':['stem-lab-for-schools','composite-skill-lab','free-skill-lab-demo'],'stem-education-india':['stem-lab-for-schools','coding-curriculum-for-schools','stem-teacher-training'],'free-skill-lab-demo':['composite-skill-lab','skill-lab-setup-for-schools','robotics-lab-for-schools']}
    _by={g[0]:g for g in GUIDES}; related=[_by[x] for x in _rel.get(slug,[])] or [GUIDES[(i+1)%20],GUIDES[(i+2)%20],GUIDES[(i+3)%20]]
    body=f"""<section><div class="split"><div class="reveal"><div class="kicker">KRIYAAVID Guide · Std 3–12 · India</div><h2>What your school gets.</h2><p class="lead">One accountable partner for the lab, the kits, the curriculum and the teachers — planned around your timetable, your board and your students.</p>
<a class="btn dark-btn" href="../free-demo/">Book a free demo →</a>{('<p style="margin-top:18px">Planning in Karnataka? See the <a href="../composite-skill-lab-karnataka/">CBSE composite skill lab in Karnataka</a>, <a href="../locations/bengaluru/">Bengaluru schools</a> and <a href="../locations/">all locations</a> pages for districts, space and timeline planning.</p>' if slug in ('composite-skill-lab','skill-lab-setup-for-schools','stem-lab-for-schools','robotics-lab-for-schools') else ('<p style="margin-top:18px">See also <a href="../atl-tinkering-lab-india/">ATL &amp; tinkering lab support in India</a> and the <a href="../composite-skill-lab-karnataka/">Karnataka composite lab</a> page.</p>' if slug=='atl-tinkering-lab' else ''))}</div>{fig('../',img,title)}</div></section>
<section><div class="kicker reveal">One closed loop</div><h2 class="reveal">Lab + toolkits + curriculum + teachers.</h2>
{cards([('Std 3–5 · Explore','Circuits, simple robots, block coding and first builds — wonder, wired.',''),
('Std 6–8 · Build','Robotics, sensors, Python basics and IoT models that solve real problems.',''),
('Std 9–10 · Create','AI, automation, 3D fabrication and product projects, pitched like founders.',''),
('Std 11–12 · Innovate','Edge AI, cybersecurity, capstone products and career pathways.','')])}</section>
<section><div class="kicker reveal">How it runs in your school</div><h2 class="reveal">From first period to showcase,<br>without extra burden.</h2>
<p class="lead reveal">KRIYAAVID is delivered as one working system — not equipment dropped at your gate. Here is what a school actually experiences, term by term.</p>
{cards([
('1 · Plan together','We map your grades, board, available space and timetable, then design the lab and curriculum around your school — not a template.',''),
('2 · Set up & train','Benches, zones, safety and storage are installed inspection-ready, while your teachers certify through L1–L3 with hands-on practice.',''),
('3 · Co-teach every week','Trained KRIYAAVID teachers run skill periods alongside your faculty, so sessions happen even when your staff are stretched.',''),
('4 · Build & document','Students design, build, code and test real devices each term, with evidence and portfolios parents can see at PTM.',''),
('5 · Showcase & pitch','Work ends on a stage: students cost, brand and present their products to principals, parents and panels.',''),
('6 · Review & grow','Termly reviews of builds, attendance and outcomes, with the next level planned for every grade band.','')])}
<p class="reveal" style="margin-top:26px">Pricing is school-specific — it depends on student strength, grades and scope. <a href="mailto:kriyaavid@gmail.com">Email kriyaavid@gmail.com</a> for a transparent quote, or book the free 20-minute demo and see the system working first.</p></section>
{guide_detail_html(slug)}{GUIDE_EXTRA.get(slug,'')}
<section>{GUIDE_NEXT.get(slug,'')}</section>
<section><div class="split">{fig('../',img2,cap2)}<div class="reveal"><div class="kicker">In practice</div><h2>In a timetabled school week.</h2><p class="lead">{cap2}. Sessions run in regular periods with trained teachers, documented builds and a showcase at the end of term.</p><a class="btn dark-btn" href="../free-demo/">See it in a free demo →</a></div></div></section>
<section><div class="kicker reveal">Keep exploring</div><h2 class="reveal">More KRIYAAVID guides.</h2>
{cards([(r[1],r[2],f'<a href="../{r[0]}/">{r[1]} →</a>') for r in related])}</section>
{GUIDE_PRE_FAQ.get(slug,'')}{faq_html(GUIDE_FAQS.get(slug,FAQ_STD))}{cta_dark('../')}"""
    page(slug+'/',title,desc,body,h1,intro,img,title,keywords=kws,faq=GUIDE_FAQS.get(slug,FAQ_STD))

hub='<section><div class="kicker reveal">Plan, fund &amp; run the lab</div><h2 class="reveal">Start with the decision<br>in front of you.</h2><p class="lead reveal">The guides below explain the teaching. These pages cover the decision around it — proposal, funding, tracking and where we work.</p>'+cards([('Proposal, quotation &amp; compliance','Itemised BOQ, tender documentation and board-framework planning for management review.','<a href="../composite-lab/">Proposal &amp; compliance →</a>'),('Project catalog','13 term-wise STEM builds with BOM, wiring and code — contact for price.','<a href="../catalog/">Browse the catalog →</a>'),('Makerspace manager','Bench booking, safety gates, build evidence and student portfolios in My Lab.','<a href="../makerspace-manager/">My Lab workspace →</a>'),('CSR &amp; partners','Adopt-a-lab, kit grants and mentor hours that fund labs for government schools.','<a href="../csr-partners/">Fund a school lab →</a>'),('Karnataka &amp; Bengaluru','District and city planning for composite skill labs, Std 3–12.','<a href="../composite-skill-lab-karnataka/">Karnataka page →</a>'),('Locations &amp; ATL in India','Where KRIYAAVID works, and tinkering-lab support for schools across India.','<a href="../locations/">All locations →</a>')])+'</section><section><div class="kicker reveal">Guides for principals & teachers</div><h2 class="reveal">Everything you need to decide,<br>answered straight.</h2><p class="lead reveal">Twenty-one practical guides on labs, kits, curriculum and teacher training — each one grounded in the same closed loop: lab, toolkits, Std 3–12 curriculum and trained teachers.</p>'+cards([(g[1],g[2],f'<a href="../{g[0]}/">{g[1]} →</a>') for g in GUIDES])+'</section>'+cta_dark('../')
page('seo/','KRIYAAVID Guides — STEM & Skill Labs Std 3–12','KRIYAAVID guides: composite skill lab, robot kit, ATL tinkering lab, STEM lab, AI lab, Kaushal Bodh and more for Std 3–12 schools in India.',hub+faq_html(PAGE_FAQS['seo/']),'KRIYAAVID <em>guides.</em>','Practical answers for principals, teachers and parents — one working system behind every guide.','03-children-robotics-together.jpg','Students building together',keywords=KEYWORDS[:10],faq=PAGE_FAQS['seo/'],service=False)

# ================= KARNATAKA / BENGALURU / ATL-INDIA PAGES (approved 2026-12-17) =================
KA_AREAS='Bengaluru, Mysuru, Hubballi, Mangaluru, Belagavi, Davanagere, Ballari, Kalaburagi, Shivamogga, Tumakuru, Chikkamagaluru and Chitradurga'
def loc_body(rel,short,cards_items,extra,faq,pre_faq=''):
    return f"""<section><div class="kicker reveal">Short answer for principals</div><h2 class="reveal">What KRIYAAVID does here.</h2><p class="lead reveal">{short}</p><p class="reveal" style="color:#5a6478;font-size:.92rem">By the KRIYAAVID team · Updated {PAGE_LASTMOD.get(slug,SITE_UPDATED)} · Service-area team — demos start online, visits on request. Confirm your board’s current circular.</p></section>
<section><div class="kicker reveal">One closed loop</div><h2 class="reveal">Lab + toolkits + curriculum + teachers.</h2>{cards(cards_items)}</section>
{extra}
<section><div class="kicker reveal">Grade bands</div><h2 class="reveal">Std 3–12, level by level.</h2>{cards([('Std 3–5 · Explore','Circuits, simple robots, block coding and first builds — wonder, wired.',''),('Std 6–8 · Build','Robotics, sensors, Python basics and IoT models that solve real problems.',''),('Std 9–10 · Create','AI, automation, 3D fabrication and product projects, pitched like founders.',''),('Std 11–12 · Innovate','Edge AI, cybersecurity, capstone products and career pathways.','')])}</section>
{pre_faq}{faq_html(faq)}{cta_dark(rel)}"""
KA_FAQ=[('Does KRIYAAVID serve schools across Karnataka?','Yes — KRIYAAVID, with its office in Bengaluru, serves Karnataka schools including '+KA_AREAS+'. Start with a free 20-minute video demo; on-campus visits are arranged on request for qualified schools. Our office is in Bengaluru; we do not claim a branch office in every district.'),
('What space does a composite skill lab need?','Plan around 600 sq ft, or 2×400 sq ft where the board framework allows. Confirm your board’s current circular; we map benching, storage, charging, safety and section rotation to the room you actually have.'),
('What is the CBSE composite lab timeline?','Schools are planning toward the 22 Aug 2027 composite skill lab timeline in current CBSE skill-education guidance. Confirm the latest circular for your school — KRIYAAVID helps with layout, equipment, curriculum and teacher readiness either way.'),
('Which boards and classes are covered?','Std 3–12 for CBSE, ICSE and State Board schools, including Kaushal Bodh and Computational Thinking & AI themes.'),
('How much does a composite skill lab in Karnataka cost?','Pricing is school-specific — student strength, grades covered and scope decide the BOQ. Contact kriyaavid@gmail.com for price after the free demo; we do not publish one-size prices.'),
('Do you serve schools in Davanagere?','Yes — Davanagere is in our Karnataka service area, with Shivamogga, Chikkamagaluru and Chitradurga. Setup and training happen at your school; our office is in Bengaluru.'),('How do we start?','Email kriyaavid@gmail.com or comment LAB on Instagram @kriyaavid. Open daily 12:00 AM–11:30 PM.'),('Which circulars and hours should a Karnataka school plan around?','Planning guidance: Skill-13/2026 (restating Skill-75/2024) for the composite lab — 600 sq ft or 2×400 sq ft, affiliated schools by 22 August 2027; Acad-15/2026 (CT & AI Curriculum Framework; resource books in Acad-18/2026) for CT & AI planning, about 50 hours a year in Std 3–5 and about 100 hours a year in Std 6–8; Kaushal Bodh Std 6–8 about 110 hours a year. Confirm the latest circular for your board — KRIYAAVID maps the hours into district timetables with trained co-teachers.')]
ka_extra=f"""<section><div class="split"><div class="reveal"><div class="kicker">Karnataka service areas</div><h2>From Bengaluru to Chitradurga.</h2><p class="lead">KRIYAAVID serves schools in {KA_AREAS}, and across South India on enquiry. Demos start online so your principal team can judge the system before any visit is planned.</p><p>District schools often ask a different question from Bengaluru campuses: can one lab serve many sections with the teachers we already have? That is exactly what the trained-teacher co-teaching model is built for — your faculty certify through KRIYAAVID internal L1–L3 levels while KRIYAAVID teachers run periods with them.</p><a class="btn dark-btn" href="../locations/bengaluru/">Bengaluru schools →</a> <a class="btn dark-btn" href="../composite-skill-lab/">Composite lab guide →</a> <a class="btn dark-btn" href="../cbse-composite-skill-lab-requirements/">CBSE requirements →</a><p>District government schools can also explore <a href="../csr-partners/">CSR-funded lab routes</a>, and every build is tracked in the <a href="../makerspace-manager/">My Lab workspace</a> parents see at PTM.</p></div>{fig('../','06-teacher-students-robotics-table.jpg','Teacher and students building robotics together in Karnataka')}</div></section>
<section><div class="kicker reveal">Karnataka sectors · deadline · space</div><h2 class="reveal">Built for Karnataka’s strengths.</h2><p class="lead reveal">Karnataka schools sit inside India’s IT, electronics, aerospace and startup ecosystem — so sector choices should connect to that world: AI and IT/ITES, electronics and mechatronics, robotics and automation, design thinking and fabrication. Schools are planning composite labs toward <b>22 August 2027</b> in current CBSE skill-education guidance (confirm the latest circular), in <b>600 sq ft, or 2×400 sq ft</b> where the framework allows, for roughly a class section at a time with safe benching, storage and charging.</p>{cards([('AI & IT/ITES','Coding, CT & AI projects, data and automation students can explain.','<a href="../ai-lab-for-schools/">AI lab →</a>'),('Electronics & mechatronics','Circuits, sensors, motors and embedded builds, level by level.','<a href="../electronics-lab-for-schools/">Electronics lab →</a>'),('Robotics & automation','Robot cars, arms and IoT systems designed, coded and tested.','<a href="../robotics-lab-for-schools/">Robotics lab →</a>'),('Design & fabrication','Sketch, CAD, 3D print, finish and pitch a real product.','<a href="../3d-printing-lab-for-schools/">FabBay →</a>')])}</section>
<section><div class="kicker reveal">Planning & quote</div><h2 class="reveal">BOQ-based, no invented price.</h2>{cards([('1 · Audit','Grades, board, room, timetable and existing kits — what to keep, what to add.',''),('2 · Layout','600 sq ft or 2×400 planning: zones, safety, storage, charging, display.',''),('3 · BOQ quote','Itemised, school-specific quote. Contact for price — a 300-student school is not quoted like a 3,000-student campus.','')])}<p class="reveal">Ready for numbers? The <a href="../composite-lab/">itemised proposal and quotation</a> page shows exactly what management receives. Mysuru, Hubballi and Mangaluru schools are served on the same Karnataka model — demo online first, visit on request.</p></section>
<section><div class="kicker reveal">Circulars & hours · planning guidance</div><h2 class="reveal">Skill-13/2026, Acad-15/2026 — planned into district timetables.</h2><p class="lead reveal">Karnataka principals plan around the same checkable figures wherever the campus sits: <b>Skill-13/2026</b> (restating Skill-75/2024) for composite lab space — <b>600 sq ft, or 2×400 sq ft</b> — and the <b>22 August 2027</b> establishment timeline for affiliated CBSE schools; <b>Acad-15/2026</b> (CT &amp; AI Curriculum Framework; resource books in Acad-18/2026) for Computational Thinking &amp; AI planning. Timetable guidance: <b>Kaushal Bodh Std 6–8 about 110 hours a year</b>; <b>CT &amp; AI about 50 hours a year (Std 3–5)</b> and <b>about 100 hours a year (Std 6–8)</b>. Confirm the latest circular for your board.</p><p class="reveal">District campuses feel the hours question most: fewer specialist teachers, many sections. KRIYAAVID co-teaching plus L1–L3 internal certification is built for exactly that — see the <a href="../kaushal-bodh/">Kaushal Bodh guide</a>, the <a href="../ai-ct-lab/">CT &amp; AI lab</a> and the <a href="../cbse-skill-lab-deadline-2027/">deadline timeline</a>.</p></section>"""
page('composite-skill-lab-karnataka/','Composite Skill Lab in Karnataka',
'Composite skill labs for Karnataka schools, Std 3–12: STEM toolkits, curriculum and trained teachers. Bengaluru office. Contact for price.',
loc_body('../','KRIYAAVID builds and runs composite skill labs for Std 3–12 schools in Karnataka — robotics, AI, IoT, electronics, 3D printing and cybersecurity — with STEM toolkits, curriculum and trained teachers as one system, so the lab never stays locked between inspections or exhibitions.',
[('Composite lab setup','Benches, zones, safety and storage planned for your room and section strength.','<a href="../composite-skill-lab/">Lab blueprint →</a>'),('STEM toolkits','Robot kits, electronics, IoT and FabBay builds matched to every grade band.','<a href="../catalog/">Project catalog →</a>'),('Curriculum Std 3–12','Kaushal Bodh and CT & AI themes inside regular periods, CBSE/ICSE/State Board.','<a href="../kaushal-bodh/">Kaushal Bodh →</a>'),('Trained teachers','Co-teaching plus KRIYAAVID L1–L3 internal certification — zero extra burden on your staff.','<a href="../teacher-training/">Teacher training →</a>')],
ka_extra,KA_FAQ),
'Composite Skill Lab for <em>Karnataka Schools</em>','Bengaluru, Davanagere, Shivamogga, Chikkamagaluru, Chitradurga and districts across Karnataka — one working system, not locked boxes.','01-robotics-students-project.jpg','Students building robotics in a composite skill lab',
keywords=['composite skill lab Karnataka','composite skill lab Bengaluru','CBSE composite skill lab Karnataka','STEM lab Karnataka','robotics lab Karnataka','skill lab Davanagere','skill lab Shivamogga','skill lab Chikkamagaluru','skill lab Chitradurga','KRIYAAVID Karnataka'],faq=KA_FAQ)

ATL_FAQ=[('Is KRIYAAVID affiliated with Atal Innovation Mission?','No. Atal Tinkering Labs are an Atal Innovation Mission / NITI Aayog programme. KRIYAAVID is an independent school-lab partner that supports tinkering setup, toolkits, curriculum and teacher training; we make no government affiliation claim.'),
('Can you help if our ATL already exists but is underused?','Yes. The free demo includes an audit of your room, kits and timetable, then a plan to fold existing equipment into weekly Std 3–12 periods with trained teachers.'),
('Can a school without an ATL still build a tinkering lab?','Yes. KRIYAAVID sets up composite skill and tinkering spaces for CBSE, ICSE and State Board schools, and aligns projects to Kaushal Bodh and CT & AI themes. Confirm your board or ATL obligations for your school.'),
('Which classes use the tinkering lab?','Std 3–12, level by level: Explore, Build, Create, Innovate.'),
('How much does ATL / tinkering lab support cost?','School-specific BOQ after audit. Contact kriyaavid@gmail.com for price and a free demo.'),
('Where do you serve?','Karnataka and South India first — including '+KA_AREAS+' — and schools across India on enquiry. Demos start online.'),('Can you support ATL competitions and exhibitions?','Yes — project pipeline, documentation and pitch practice are built into the term plan, so student work is ready for school exhibitions and innovation showcases.')]
atl_extra=f"""<section><div class="kicker reveal">New room or quiet room</div><h2 class="reveal">Already have an ATL?<br>Make it a daily innovation space.</h2><p class="lead reveal">Most tinkering labs go quiet after inauguration because no timetable, curriculum or trained teacher owns them. KRIYAAVID audits what your school already has, fills the kit and curriculum gaps for Std 3–12, and co-teaches until your own faculty run the room with confidence. For schools anywhere in India that already have — or are setting up — a tinkering space, the aim is the same: used every week, not once a term.</p><p class="reveal">Compare the <a href="../atl-tinkering-lab/">ATL tinkering lab guide</a> for how periods run, or the <a href="../composite-skill-lab/">composite skill lab blueprint</a> if your board planning points that way.</p></section>
<section><div class="kicker reveal">Cost & equipment, honestly</div><h2 class="reveal">What ATL support costs — and how the quote works</h2><p class="lead reveal">There is no honest one-price ATL package: cost depends on student strength, grades, existing kits, room condition and whether you need setup, revival, curriculum, teachers, or all four. KRIYAAVID starts with a free 20-minute demo and audit, then shares a school-specific BOQ by email — equipment categories, curriculum and teacher support itemised, so your management can approve line by line. Email kriyaavid@gmail.com for price. KRIYAAVID is an independent partner; official ATL affiliation remains with the school and the mission.</p><h2 class="reveal">Equipment categories we plan, supply and maintain</h2><p class="lead reveal">Tinkering benches and hand tools; electronics and sensor kits; robotics kits; IoT and automation modules; 3D printing and fabrication; coding/AI workstations; safety, storage and display systems. Every category is matched to Std 3–12 project levels — Explore (3–5), Build (6–8), Create (9–10), Innovate (11–12) — and maintained termly so kits work in period one, not just on inauguration day. See <a href="../catalog/">ATL equipment &amp; toolkit categories</a> in the project catalog.</p></section><section><div class="split">{fig('../','07-teens-robotics-teamwork.jpg','Students tinkering and prototyping as a team')}<div class="reveal"><div class="kicker">Honest ATL positioning</div><h2>Support, not affiliation.</h2><p class="lead">ATL is a government programme; schools need a partner who makes the room run every week. KRIYAAVID supports setup, maintained toolkits, structured projects and teacher confidence — without claiming to be AIM, NITI Aayog or any board.</p><a class="btn dark-btn" href="../atl-tinkering-lab/">ATL guide →</a> <a class="btn dark-btn" href="../composite-skill-lab-karnataka/">Karnataka composite lab →</a></div></div></section>"""
page('atl-tinkering-lab-india/','ATL Tinkering Lab in India Std 3–12',
'ATL and tinkering lab support for schools in India — setup, STEM toolkits, Std 3–12 curriculum and trained teachers. Free demo: kriyaavid@gmail.com',
loc_body('../','For schools anywhere in India that already have — or are setting up — a tinkering space and want it used every week, not once a term. Demos start online; visits on request. KRIYAAVID helps Indian schools set up and actually run ATL-style tinkering labs — robotics, electronics, IoT, 3D printing and coding projects for Std 3–12, with toolkits, curriculum and trained teachers, whether your tinkering room is new, planned or currently locked.',
[('New tinkering setup','Room, benches, safety, storage and starter toolkits planned inspection-ready.','<a href="../skill-lab-setup-for-schools/">Lab setup →</a>'),('Revive an underused ATL','Audit existing kits, repair the timetable, restart weekly student projects.','<a href="../atl-tinkering-lab/">ATL guide →</a>'),('Projects Std 3–12','Design, build, code, test, pitch — documented evidence every term.','<a href="../innovation-lab-for-schools/">Innovation lab →</a>'),('Teacher training','Co-teaching and KRIYAAVID L1–L3 internal certification so periods never depend on one teacher.','<a href="../stem-teacher-training/">Teacher training →</a>')],
atl_extra,ATL_FAQ),
'ATL & Tinkering Lab Support for <em>Indian Schools</em>','A tinkering lab students use every week — setup, kits, curriculum and teachers as one system.','07-teens-robotics-teamwork.jpg','Students prototyping together in a tinkering lab',
keywords=['ATL tinkering lab India','Atal Tinkering Lab setup support','tinkering lab for schools India','ATL lab Karnataka','tinkering lab Bengaluru','STEM tinkering lab vendor India','KRIYAAVID ATL'],faq=ATL_FAQ)

LOC_FAQ=[('Where is the KRIYAAVID office?','Our office is in Bengaluru, Karnataka. KRIYAAVID is focused on Karnataka and South India, serving schools across India on enquiry. Demos start online; on-campus visits are arranged on request for qualified schools. Email kriyaavid@gmail.com and we will explain coverage for your city honestly.'),
('Which areas are served first?','Karnataka first — '+KA_AREAS+' — then South India (Tamil Nadu, Kerala, Telangana, Andhra Pradesh, Puducherry) and North India school cities on enquiry.'),
('How do we start?','Book the free 20-minute demo by email or comment LAB on Instagram @kriyaavid. Contact for price — quotes are school-specific.'),('Which boards and classes are covered in each area?','Std 3–12 for CBSE, ICSE and State Board schools, including Kaushal Bodh and Computational Thinking & AI themes, planned around your timetable.')]
loc_extra=f"""<section><div class="kicker reveal">Start here</div><h2 class="reveal">Bengaluru first. Karnataka next.<br>India on enquiry.</h2>{cards([('Bengaluru schools','Composite skill labs for Bengaluru CBSE, ICSE and State Board schools, zone by zone.','<a href="bengaluru/">Bengaluru page →</a>'),('Karnataka districts','Davanagere, Shivamogga, Chikkamagaluru, Chitradurga, Mysuru, Hubballi and more.','<a href="../composite-skill-lab-karnataka/">Karnataka page →</a>'),('ATL & tinkering — India','Tinkering lab setup and revival support for schools across India.','<a href="../atl-tinkering-lab-india/">ATL India page →</a>'),('Chandigarh & Tricity','North India online-demo + setup model for Chandigarh, Mohali and Panchkula schools.','<a href="../composite-skill-lab-chandigarh/">Chandigarh page →</a>'),('FabBay fabrication','Sketch, CAD, 3D print, finish and pitch — the fabrication zone of the composite lab.','<a href="../fabbay-fabrication-lab/">FabBay page →</a>')])}
<p class="reveal">Wherever your school is, planning starts the same way: the <a href="../cbse-composite-skill-lab-requirements/">CBSE composite skill lab requirements</a> for space and timeline, then an itemised <a href="../composite-lab/">proposal and quotation</a> for your grades and room. City pages are only published where KRIYAAVID genuinely serves schools — everywhere else, the online demo is the honest first step.</p><p class="lead reveal">South India service areas also include Chennai, Coimbatore, Hyderabad, Kochi, Thiruvananthapuram, Vijayawada and Puducherry on enquiry; North India principals can start with the same online demo. What travels everywhere is the closed loop: lab, toolkits, Std 3–12 curriculum and trained teachers.</p></section>"""
page('locations/','Skill Lab Locations: Bengaluru & Karnataka',
'Where does KRIYAAVID set up composite skill labs? Office in Bengaluru; Karnataka and South India first, schools across India on enquiry. Std 3–12, free demo.',
loc_body('../','KRIYAAVID builds composite skill labs for Std 3–12 schools — Bengaluru and Karnataka first, South India next, and schools across India on enquiry — with the lab, STEM toolkits, curriculum and trained teachers working as one system.',
[('Bengaluru','Our office city: online demo first, campus visit on request.','<a href="bengaluru/">Bengaluru →</a>'),('Karnataka','District schools served on the same closed-loop model.','<a href="../composite-skill-lab-karnataka/">Karnataka →</a>'),('South India','Tamil Nadu, Kerala, Telangana, Andhra Pradesh, Puducherry on enquiry.',''),('India','North India principals start with the free online demo.','<a href="../free-demo/">Free demo →</a>')],
loc_extra,LOC_FAQ),
'Where can your school get a <em>composite skill lab?</em>','KRIYAAVID office: Bengaluru, Karnataka, India. Bengaluru and Karnataka first, South India next, India on enquiry — demos start online.','03-children-robotics-together.jpg','Students building robotics together',
keywords=['STEM lab locations India','composite skill lab Karnataka','composite skill lab Bengaluru','STEM lab South India','KRIYAAVID locations'],faq=LOC_FAQ)

BLR_FAQ=[('Does KRIYAAVID have an office in Bengaluru?','Yes — our office is in Bengaluru, Karnataka. Demos start online, and our team sets up and supports labs at Bengaluru schools, with campus visits arranged on request. Email kriyaavid@gmail.com to book the free 20-minute demo.'),('Do you visit schools in Bengaluru?','Yes — start with the free 20-minute video demo, then on-campus visits and installation are arranged on request once scope is clear. Email kriyaavid@gmail.com with your zone and grades.'),
('Which Bengaluru zones do you serve?','Whitefield and the east corridor, Electronic City and Hosur Road, Sarjapur–HSR, Hebbal–Yelahanka, Peenya–Yeshwanthpur, and Bengaluru Rural towns including Devanahalli, Doddaballapur, Hosakote and Nelamangala — online demo first, visit on request.'),
('We already have robotics kits. Can you use them?','Usually yes. The demo audit folds working equipment into one composite plan instead of duplicating it.'),
('What does a composite skill lab cost in Bengaluru?','School-specific BOQ by strength, grades and scope. Contact kriyaavid@gmail.com for price after the free demo.'),('What space and timeline should a Bengaluru school plan for?','Plan one 600 sq ft lab for Classes VI–XII, or two 400 sq ft labs (VI–X and XI–XII) under CBSE Circular Skill-75/2024 / Skill-13/2026, with affiliated schools establishing the lab by 22 August 2027. Confirm the latest circular; KRIYAAVID maps section rotation to your campus.'),('Do you serve ICSE and State Board schools in Bengaluru?','Yes — Std 3–12 across CBSE, ICSE and State Board, planned around your timetable, section strength and board themes.'),('Which circulars should a Bengaluru CBSE school plan around?','Planning guidance: composite skill lab space and timeline sit in CBSE Circular Skill-75/2024, restated in Skill-13/2026 — 600 sq ft, or 2×400 sq ft, established by 22 August 2027 for affiliated schools. Computational Thinking & AI planning references Acad-15/2026 (CT & AI Curriculum Framework; resource books in Acad-18/2026). Confirm the latest circulars for your school; KRIYAAVID maps layout, periods and teachers around them.'),('How many hours do Kaushal Bodh and CT & AI need in the timetable?','Planning guidance: Kaushal Bodh (Std 6–8) runs about 110 hours a year across its projects; CT & AI planning is about 50 hours a year for Std 3–5 and about 100 hours a year for Std 6–8. KRIYAAVID maps those hours into your existing Bengaluru timetable with trained co-teachers, inside the wider Std 3–12 programme. Confirm your board’s current circular.')]
blr_extra=f"""<section><div class="kicker reveal">Bengaluru campus reality</div><h2 class="reveal">Built for how Bengaluru<br>campuses actually run.</h2><p class="lead reveal">Bengaluru schools juggle large section strength, tight timetables and parents who ask what their child built this month. KRIYAAVID plans benching, storage, charging and section rotation for the room you have, runs periods with trained co-teachers so your faculty are not overloaded, and tracks every build in the My Lab workspace parents see at PTM.</p><p class="reveal">Start with a demo, not a sales visit: a free 20-minute online walkthrough of the lab, the Std 3–12 curriculum map and the teacher model. Our office is in Bengaluru, and on-campus visits are arranged on request for qualified schools. See <a href="../../composite-skill-lab-karnataka/">composite labs across Karnataka</a> for district planning.</p></section>
<section><div class="split"><div class="reveal"><div class="kicker">Bengaluru zones</div><h2>One city, different campuses.</h2><p class="lead">Whitefield parents judge STEM by visible student work. Electronic City schools need electronics and IoT depth inside the timetable. Sarjapur–HSR campuses are growing grade by grade. Hebbal–Yelahanka and Peenya–Yeshwanthpur schools plan around space and section strength. The lab plan changes; the closed loop does not.</p><a class="btn dark-btn" href="../../composite-skill-lab-karnataka/">Karnataka page →</a> <a class="btn dark-btn" href="../">All locations →</a><p>Bengaluru principals usually ask next about the <a href="../../composite-lab/">itemised proposal and quotation</a> — that page explains exactly what management receives, checked against the <a href="../../cbse-composite-skill-lab-requirements/">CBSE composite skill lab requirements</a>. New to composite labs? Start with the <a href="../../composite-skill-lab/">composite skill lab guide</a>. ATL schools: see <a href="../../atl-tinkering-lab-india/">ATL tinkering lab setup — service areas</a>.</p><h2>Space, timeline and quote — Bengaluru planning</h2><p><b>Space:</b> one 600 sq ft lab for Classes VI–XII, or two 400 sq ft labs (VI–X and XI–XII) where the framework allows — confirm the circular; section-rotation benching for many-section campuses.</p><p><b>Timeline:</b> affiliated CBSE schools plan toward 22 August 2027 (Circular Skill-13/2026, following Skill-75/2024). Confirm the latest circular for your school.</p><p><b>BOQ quote:</b> itemised, school-specific quote — contact kriyaavid@gmail.com for price; existing kits folded in after audit.</p></div>{fig('../../','10-students-laptops-teacher.jpg','Bengaluru students coding with a trained teacher')}</div></section>
<section><div class="kicker reveal">Circulars & hours · planning guidance</div><h2 class="reveal">The numbers Bengaluru principals plan around.</h2><p class="lead reveal">Two CBSE references shape most Bengaluru lab decisions. <b>Skill-13/2026</b> (restating Skill-75/2024) covers the composite skill lab itself: <b>600 sq ft, or 2×400 sq ft</b> where the framework allows, with affiliated schools establishing the lab by <b>22 August 2027</b>. <b>Acad-15/2026</b> (CT &amp; AI Curriculum Framework; resource books in Acad-18/2026) is the reference schools use when planning <b>Computational Thinking &amp; AI</b> periods. These are planning-guidance figures — confirm the latest circular for your board and affiliation status before approving space or spend.</p><p class="reveal"><b>Kaushal Bodh (Std 6–8)</b> needs roughly <b>110 hours a year</b> of project time across the three Forms of Work, ending in student showcases such as a Kaushal Mela. <b>CT &amp; AI</b> planning runs about <b>50 hours a year for Std 3–5</b> and about <b>100 hours a year for Std 6–8</b>. On a many-section Bengaluru campus those hours only fit if section rotation, kit trays and a named trained teacher are designed together — which is the audit KRIYAAVID runs in the free demo, before any BOQ. Read the <a href="../../kaushal-bodh/">Kaushal Bodh guide</a> and the <a href="../../ai-ct-lab/">CT &amp; AI lab page</a> for how the periods actually run.</p></section>"""
page('locations/bengaluru/','Composite Skill Lab in Bengaluru',
'Who sets up a composite skill lab in Bengaluru? KRIYAAVID (office in Bengaluru): lab, toolkits, curriculum, trained teachers, Std 3–12. Contact for price.',
loc_body('../../','KRIYAAVID sets up and runs composite skill labs for Bengaluru schools Std 3–12 — robotics, AI, IoT, electronics and cybersecurity in regular periods, with toolkits, curriculum and trained teachers, for CBSE, ICSE and State Board campuses across the city.',
[('Board-mix ready','CBSE, ICSE and State Board sections, Kaushal Bodh and CT & AI themes.','<a href="../../kaushal-bodh/">Kaushal Bodh →</a>'),('Section rotation planned','Many sections per grade? Batching, storage and charging planned before equipment arrives.','<a href="../../composite-skill-lab/">Lab blueprint →</a>'),('Evidence parents see','Showcases, product pitches and portfolios — not marks alone.','<a href="../../incubation/">Incubation →</a>'),('Trained teachers','Co-teaching and KRIYAAVID L1–L3 internal certification, no extra periods.','<a href="../../teacher-training/">Teacher training →</a>')],
blr_extra,BLR_FAQ),
'A composite skill lab in Bengaluru, <em>run every week.</em>','KRIYAAVID sets up and runs Std 3–12 labs for Bengaluru CBSE, ICSE and State Board schools — lab, toolkits, curriculum and trained teachers. Free demo online; contact for price.','10-students-laptops-teacher.jpg','Students coding with teacher guidance in Bengaluru',
keywords=['composite skill lab Bengaluru','STEM lab Bengaluru','robotics lab Bengaluru','tinkering lab Bengaluru','skill lab Whitefield','STEM lab Electronic City','robotics lab Sarjapur HSR','KRIYAAVID Bengaluru'],faq=BLR_FAQ)


INSP_FAQ=[('What documents should a skill lab keep ready?','Layout, zoned equipment list, curriculum map, teacher arrangement, safety and storage routines, timetable and student project evidence. Confirm your board’s current circular; this is planning guidance, not legal advice.'),('Does KRIYAAVID help before inspection?','Yes — audit, gap plan, teacher readiness and evidence files, then weekly periods so readiness is real, not staged. Email kriyaavid@gmail.com for a free demo.'),('Which classes and boards?','Std 3–12, CBSE, ICSE and State Board, including Kaushal Bodh Std 6–8 and CT & AI Std 3–8 themes.')]
page('inspection-ready-skill-lab/','Inspection-Ready Skill Lab Checklist Std 3–12','Inspection-ready skill lab checklist: layout, equipment, curriculum, trained teachers, safety, student evidence. Std 3–12. kriyaavid@gmail.com',
loc_body('../','An inspection-ready lab is not a decorated room. It is a timetable-ready space with zoned equipment, a Std 3–12 curriculum map, trained teachers, safety routines and student work that proves weekly use.',
[('Layout & safety','Benching, storage, charging, PPE, signage and student flow documented.','<a href="../skill-lab-setup-for-schools/">Lab setup →</a>'),('Equipment list','Zoned BOQ matched to grades and sections, maintained termly.','<a href="../composite-lab/">Proposal & BOQ →</a>'),('Curriculum evidence','Lesson packs, portfolios and showcases across Std 3–12.','<a href="../kaushal-bodh/">Kaushal Bodh →</a>'),('Trained teachers','Co-teaching plus KRIYAAVID L1–L3 internal certification for your faculty.','<a href="../teacher-training/">Teacher training →</a>')],
'<section><div class="kicker reveal">Checklist</div><h2 class="reveal">Before any visit, check these six.</h2>'+cards([('Room','600 sq ft or 2×400 planning, zones labelled, exits clear.',''),('Kits','Working, counted, stored, charged — broken items logged.',''),('Timetable','Weekly periods for every grade band, not exhibition-only.',''),('Teachers','Named trained teacher plus certified backup.',''),('Evidence','Student builds, photos, portfolios and pitch records.',''),('Documents','Layout, BOQ, curriculum map and safety routines in one file.','')])+'</section>',INSP_FAQ),
'Inspection-Ready <em>Skill Lab</em>','Layout, equipment, curriculum, teachers and evidence — together.','01-robotics-students-project.jpg','Students building in an inspection-ready lab',keywords=['inspection ready skill lab','composite skill lab inspection','school lab documentation checklist','KRIYAAVID inspection'],faq=INSP_FAQ)
SIT_LINKS=[('CBSE deadline','cbse-composite-skill-lab-requirements/'),('Locked lab, no teacher','locked-school-lab/'),('ATL not utilised','atl-tinkering-lab-india/'),('Kaushal Bodh Std 6–8','kaushal-bodh/'),('CT & AI Std 3–8','ai-ct-lab/'),('600 sq ft / 2×400 layout','skill-lab-setup-for-schools/'),('Cost, equipment & BOQ','composite-skill-lab-cost/'),('Bengaluru setup','locations/bengaluru/'),('Karnataka setup','composite-skill-lab-karnataka/'),('No lab teacher','teacher-training/'),('Parent demand','parents-coding-robotics-school/'),('Choosing a partner','how-to-choose-stem-lab-partner/'),('Inspection-ready','inspection-ready-skill-lab/')]
SIT_LINKS += [('CBSE deadline timeline','cbse-skill-lab-deadline-2027/'),('Equipment list by zone','composite-skill-lab-equipment-list/'),('ATL vs composite lab','atl-vs-composite-skill-lab/'),('Robotics vs composite','robotics-lab-vs-composite-skill-lab/'),('Utilisation timetable','school-lab-utilisation-timetable/'),('ICSE & State Board','composite-skill-lab-icse-state-board/'),('Chandigarh setup','composite-skill-lab-chandigarh/'),('FabBay fabrication lab','fabbay-fabrication-lab/')]
SIT_FAQ=[('Where should a principal start?','Start with the situation closest to your school — deadline, locked lab, teacher shortage, ATL use, cost or inspection — then book a free 20-minute demo to map it to your rooms, sections and timetable.'),('Does KRIYAAVID only sell equipment?','No. KRIYAAVID builds the running lab: space and equipment, STEM toolkits, Std 3–12 curriculum and trained teachers, so periods happen every week.'),('Which boards and classes?','Std 3–12 for CBSE, ICSE and State Board schools, including Kaushal Bodh Std 6–8 and CT & AI Std 3–8 themes. Office in Bengaluru, Karnataka; demos online across India.')]
page('school-situations/','Principal Situations — Skill Lab Help Std 3–12','Principal situations: CBSE deadline, locked lab, ATL, Kaushal Bodh, CT & AI, BOQ, Bengaluru, teachers, parents, inspection. Std 3–12.',
'<section><div class="kicker reveal">Start with your situation</div><h2 class="reveal">Principals search the problem first.</h2><p class="lead reveal">Choose the situation closest to your school. Each page gives the answer first, a step plan, and the KRIYAAVID running-lab model — lab, toolkits, curriculum and trained teachers, Std 3–12, office in Bengaluru, Karnataka.</p>'+cards([(t,'Answer-first plan for this exact situation.','<a href="../'+u+'" aria-label="Open: '+t+'">Open →</a>') for t,u in SIT_LINKS])+'</section>'+faq_html(SIT_FAQ)+cta_dark('../'),
'What Situation Is <em>Your School In?</em>','Deadline, locked lab, ATL, teachers, parents or inspection — start there.','03-children-robotics-together.jpg','Students building robotics together',keywords=['school skill lab situations','composite skill lab help principals','KRIYAAVID situations'],faq=SIT_FAQ)

# ===== 4 dedicated situation pages (1000-keyword situation mapping, 2026-12-18) =====
def sit_page(slug,title,desc,short,card_items,extra,faq,hero_h,hero_p,img,cap,keywords,pre_faq=''):
    page(slug,title,desc,loc_body('../',short,card_items,extra,faq,pre_faq=pre_faq),hero_h,hero_p,img,cap,keywords=keywords,faq=faq)

COST_FAQ=[('How much does a composite skill lab cost?','There is no honest one-price answer: cost depends on room size, sectors, sections per grade, existing kits, teacher model and consumables. KRIYAAVID quotes an itemised, school-specific BOQ — contact kriyaavid@gmail.com for price.'),
('What should a BOQ include?','Zoned equipment with quantities, toolkits by grade band, curriculum and lesson packs, teacher training or co-teaching, installation, safety and storage, consumables and AMC/support — each line priced separately.'),
('Can we phase the spend?','Yes. Phase by grade band or sector, reuse audited existing kits, and expand after weekly utilisation is proven. Phasing is planned in the BOQ, not improvised later.'),('What hidden costs should we check?','Civil and electrical works, too-few kits per section, term-wise curriculum charges, consumables, and AMC priced after installation. Compare three-year total cost row by row; KRIYAAVID itemises each row in the BOQ, contact kriyaavid@gmail.com for price.')]
sit_page('composite-skill-lab-cost/','Composite Skill Lab Cost in India for Schools',
'How much does a composite skill lab cost in India? Room, sections, existing kits, teacher model and consumables decide an itemised BOQ. Contact for price.',
'Principals asking “what will it cost?” need a BOQ, not a package price. The honest cost of a composite skill lab is set by five things: the room (600 sq ft or 2×400 where the framework allows), sectors covered, sections per grade, kits you already own, and whether teachers are trained in-house or co-teaching is included. KRIYAAVID audits first, then quotes line by line — contact kriyaavid@gmail.com for price.',
[('1 · Space','Benching, storage, charging, safety and section rotation for the room you actually have.','<a href="../skill-lab-setup-for-schools/">Layout guide →</a>'),
('2 · Sectors & sections','Robotics, AI, IoT, electronics, fabrication — quantities follow sections, not a fixed box list.','<a href="../composite-skill-lab/">Lab blueprint →</a>'),
('3 · Teachers','Co-teaching plus KRIYAAVID L1–L3 internal certification, so the lab runs weekly instead of staying locked.','<a href="../teacher-training/">Teacher training →</a>'),
('4 · Consumables & support','Batteries, filaments, spares and AMC planned termly so classes never stall mid-build.','<a href="../composite-lab/">Proposal & BOQ →</a>')],
'<section><div class="kicker reveal">Budget honestly</div><h2 class="reveal">Five cost drivers, checked before any quote.</h2><p class="lead reveal">Management should approve zones and quantities against grades, sections and existing kits — never a one-size package. Compare any vendor on the same five lines: space works, equipment by zone, curriculum, teacher model, and annual consumables/support. A cheaper box-only quote usually becomes the locked lab parents complain about.</p><p class="reveal">Planning toward the CBSE timeline? Read the <a href="../cbse-composite-skill-lab-requirements/">CBSE composite skill lab requirements</a> first, then request an itemised BOQ for your campus. Office: Bengaluru, Karnataka; demos start online for schools across India.</p></section>'
+'<section><div class="kicker reveal">Total cost of ownership</div><h2 class="reveal">Compare three-year cost, not the first invoice.</h2><p class="lead reveal">A composite skill lab quote is honest only when year-two and year-three lines are visible before signing. Ask every vendor to price the same rows below; KRIYAAVID is contact-for-price, with each row itemised in your school-specific BOQ — email <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.</p><div class="table-wrap reveal"><table><thead><tr><th>Cost row</th><th>What it covers</th><th>Hidden-cost trap</th></tr></thead><tbody>'
+'<tr><td>Space works</td><td>Benching, storage, charging, safety, signage for 600 sq ft or 2x400 sq ft planning</td><td>Civil/electrical work excluded from a low headline quote</td></tr>'
+'<tr><td>Equipment by zone</td><td>Robotics, electronics, AI/coding, IoT, fabrication quantities matched to sections</td><td>One demo kit per zone, too few for a full section</td></tr>'
+'<tr><td>Curriculum</td><td>Std 3-12 lesson packs, Kaushal Bodh (Std 6-8) and CT &amp; AI mapping, assessment evidence</td><td>Worksheets sold separately each term</td></tr>'
+'<tr><td>Teachers</td><td>Co-teaching and/or faculty certification, backup-teacher protocol</td><td>Training day included, nobody accountable for weekly periods</td></tr>'
+'<tr><td>Consumables</td><td>Batteries, filaments, components, spares planned term by term</td><td>Classes stall mid-build when consumables run out</td></tr>'
+'<tr><td>Support</td><td>Maintenance, replacement process, utilisation reporting to the principal</td><td>AMC priced only after installation</td></tr>'
+'</tbody></table></div><p class="reveal">CBSE equipment lists are suggestive, so sectors can be phased — but phase in the BOQ, with benching and storage already sized for the full lab. See the <a href="../composite-skill-lab-vendor-checklist/">12-document vendor checklist</a> before approving any quote.</p></section>',
COST_FAQ,'How much does a composite skill lab <em>cost in India?</em>','There is no honest one-price package. Five cost drivers decide one itemised, school-specific BOQ — contact for price.','01-robotics-students-project.jpg','Students building a robotics project in a composite skill lab',
['composite skill lab cost','school STEM lab cost','composite skill lab BOQ','skill lab quotation schools','KRIYAAVID cost'])

LOCK_FAQ=[('Our lab is locked. Where do we start?','Audit kits, timetable and teacher confidence first. Most locked labs need weekly periods and a named trained teacher, not more equipment.'),
('Do we need to buy new kits to revive it?','Usually not first. Reuse working kits, fill gaps by grade band, and add only what the curriculum map requires.'),
('How fast can periods restart?','After audit and timetable agreement, co-taught weekly periods can restart while your faculty certify through KRIYAAVID internal L1–L3 levels. Exact timing depends on sections and room readiness.')]
sit_page('locked-school-lab/','Locked School Lab? Revive It — Std 3–12',
'Locked or unused school STEM lab revival: audit kits, restart weekly Std 3–12 periods, train teachers, show parents evidence. Free demo: kriyaavid@gmail.com',
'A locked lab teaches nothing — and it is rarely a kit problem. Labs stay locked when no teacher owns the timetable, kits do not match grade bands, and nobody is accountable for weekly periods. KRIYAAVID revives the room you already paid for: audit, curriculum map, co-taught periods and L1–L3 teacher certification, Std 3–12.',
[('1 · Audit','Kits, room, timetable and teacher confidence — keep, repair, retire, add.',''),
('2 · Restart periods','Weekly Std 3–12 builds in regular periods, not exhibition-only demos.','<a href="../composite-skill-lab/">Running-lab model →</a>'),
('3 · Train owners','Named trained teacher plus certified backup, so one transfer cannot lock the lab again.','<a href="../teacher-training/">Teacher training →</a>'),
('4 · Show evidence','Student builds, showcases and portfolios parents and inspectors can see.','<a href="../inspection-ready-skill-lab/">Inspection checklist →</a>')],
'<section><div class="kicker reveal">Why labs lock</div><h2 class="reveal">Three causes, three fixes.</h2><p class="lead reveal">No trained owner, kits mismatched to grades, and no timetable slot. Buying more boxes fixes none of them. The revival plan fixes ownership first, maps existing kits to Kaushal Bodh, CT &amp; AI and composite themes, then fills only real gaps through an itemised BOQ.</p><p class="reveal">ATL room also under-used? See <a href="../atl-tinkering-lab-india/">ATL tinkering lab revival</a>. Start with a free 20-minute online demo: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.</p></section>',
LOCK_FAQ,'Your Lab Is Locked. <em>Unlock the Timetable.</em>','Audit first. Weekly periods next. Evidence parents can see.','03-children-robotics-together.jpg','Students building robotics together in a revived school lab',
['locked school lab','school lab not used','revive STEM lab school','lab utilisation school','KRIYAAVID locked lab'])

PAR_FAQ=[('Parents ask for coding and robotics. What do we show them?','Working student builds, showcases and portfolios — evidence from weekly lab periods, plus take-home projects families can see and ask about.'),
('Do parent workshops help admissions?','A hands-on parent session where children demonstrate real devices builds trust better than a brochure. KRIYAAVID supports demo and showcase formats on enquiry.'),
('Which grades benefit first?','Std 3–12, level by level: explore in Std 3–5, build and code in Std 6–8, create and pitch products in Std 9–12.')]
sit_page('parents-coding-robotics-school/','Parents Asking for Coding & Robotics Std 3–12',
'Parents asking for coding, robotics and AI in school: weekly Std 3–12 lab periods, take-home builds, showcases and portfolios. Free demo: kriyaavid@gmail.com',
'When parents ask “where is coding, robotics and AI in this school?”, a brochure is not an answer — a working device their child built is. KRIYAAVID gives schools visible proof: weekly Std 3–12 lab periods, take-home builds, term showcases and student portfolios, run by trained teachers inside the normal timetable.',
[('Weekly proof','Builds finished in regular periods, presented by students — not marks alone.','<a href="../catalog/">13 project kits →</a>'),
('Take-home builds','Homework that moves: projects families see, ask about and celebrate.','<a href="../take-home-stem-kits/">Take-home kits →</a>'),
('Showcases','Term showcases and product pitches where parents watch devices work.','<a href="../incubation/">Incubation →</a>'),
('Trained teachers','Co-teaching and certification, so quality does not depend on one hire.','<a href="../teacher-training/">Teacher training →</a>')],
'<section><div class="kicker reveal">Admissions trust</div><h2 class="reveal">Answer parent demand with evidence.</h2><p class="lead reveal">Parents compare schools on future readiness. A running composite skill lab — robotics, AI, IoT, electronics and cybersecurity across Std 3–12 — is a differentiator only when it is used weekly and shown honestly. Illustrative photos are labelled; your proof is your students’ builds.</p><p class="reveal">Start with a free 20-minute online demo for management: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>. Office in Bengaluru, Karnataka; schools across India on enquiry.</p></section>',
PAR_FAQ,'Parents Want Builders, <em>Not Brochures.</em>','Weekly builds, take-home proof, showcases parents can watch.','04-student-robot-proud.jpg','Student proud of a finished robot project',
['parents coding robotics school','parent workshop STEM','coding robotics demand parents','future ready school parents','KRIYAAVID parents'])

CHOOSE_FAQ=[('How do we compare STEM lab vendors fairly?','Use one checklist for every vendor: space plan, zoned equipment BOQ, Std 3–12 curriculum map, teacher model, consumables/support, evidence of weekly utilisation, and itemised pricing.'),
('What is the biggest red flag?','A box-only package with no teacher model and no timetable plan. That is how labs end up locked.'),
('Does KRIYAAVID publish prices?','Pricing is school-specific and itemised in a BOQ — contact kriyaavid@gmail.com for price. No invented package price.')]
sit_page('how-to-choose-stem-lab-partner/','How to Choose a STEM Lab Partner — Scorecard',
'How to choose a composite skill lab / STEM partner for Std 3–12: BOQ, curriculum, teacher model, utilisation evidence checklist. KRIYAAVID: kriyaavid@gmail.com',
'Choosing a STEM lab partner on brochure claims is how schools buy a locked room. Compare every vendor — including KRIYAAVID — on the same evidence: a space plan for your room, an itemised BOQ, a Std 3–12 curriculum map, a named teacher model, consumables and support, and proof of weekly utilisation with student evidence.',
[('Space & BOQ','Zones and quantities against sections and existing kits, priced line by line.','<a href="../composite-skill-lab-cost/">Cost & BOQ guide →</a>'),
('Curriculum','Kaushal Bodh, CT & AI and composite themes mapped grade by grade.','<a href="../ai-ct-lab/">CT & AI lab →</a>'),
('Teacher model','Who runs periods next term, and who is the certified backup?','<a href="../teacher-training/">Teacher training →</a>'),
('Utilisation proof','Weekly periods, showcases and portfolios — not exhibition-day staging.','<a href="../locked-school-lab/">Locked-lab revival →</a>')],
'<section><div class="kicker reveal">Principal checklist</div><h2 class="reveal">Seven questions for every vendor.</h2><p class="lead reveal">1) Show the layout for our room. 2) Itemise the BOQ. 3) Map curriculum Std 3–12. 4) Name the teacher model. 5) Price consumables and support annually. 6) Show weekly utilisation evidence. 7) State what happens if the trained teacher leaves. Any vendor who cannot answer in writing is selling boxes.</p><p class="reveal">KRIYAAVID answers all seven in the <a href="../composite-lab/">proposal and compliance pack</a>. Free 20-minute online demo: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.</p></section>'
+'<section><div class="kicker reveal">Weighted scorecard</div><h2 class="reveal">Score every vendor out of 100, in writing.</h2><p class="lead reveal">Print this table for your management meeting. Score KRIYAAVID and every other vendor on the same evidence; a vendor who will not answer a row scores zero on it.</p><div class="table-wrap reveal"><table><thead><tr><th>Criterion</th><th>Weight</th><th>Evidence to demand</th></tr></thead><tbody>'
+'<tr><td>Weekly utilisation model</td><td>25</td><td>Timetable periods Std 3-12, named teacher plus backup, usage log format</td></tr>'
+'<tr><td>Curriculum map</td><td>20</td><td>Grade-wise map incl. Kaushal Bodh Std 6-8 and CT &amp; AI, assessment evidence</td></tr>'
+'<tr><td>Teacher model</td><td>15</td><td>Co-teaching days, faculty certification path, what happens if the teacher leaves</td></tr>'
+'<tr><td>Space and equipment</td><td>15</td><td>Layout for your room, zoned quantities against sections and existing kits</td></tr>'
+'<tr><td>Transparent cost</td><td>15</td><td>Itemised BOQ plus three-year consumables, support and AMC lines</td></tr>'
+'<tr><td>Student evidence</td><td>10</td><td>Portfolios, product/pitch day rubric, principal reporting format</td></tr>'
+'</tbody></table></div><p class="reveal"><b>Red flags:</b> one-price package with no BOQ, no named teacher, exhibition photos instead of a timetable, consumables unpriced, or pressure to sign before a demo. Start with the <a href="../composite-skill-lab-vendor-checklist/">12-document vendor checklist</a>, then book a free 20-minute demo: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.</p></section>',
CHOOSE_FAQ,'Choose on Evidence, <em>Not Brochures.</em>','Seven questions that separate running labs from locked rooms.','10-students-laptops-teacher.jpg','Students coding with a trained teacher',
['how to choose STEM lab partner','composite skill lab vendor comparison','best STEM lab company schools checklist','KRIYAAVID vs STEM vendors'])



# ===== 6 more English situation pages (AI-friendly, answer-first, 2026-12-18) =====
AI_ANSWERS.update({
'cbse-skill-lab-deadline-2027/':("What is the CBSE composite skill lab deadline and what should we do now?","Affiliated CBSE schools are planning to establish composite skill labs by 22 August 2027 under current skill-education guidance. Work backwards: audit space and timetable now, approve an itemised BOQ, install and train teachers, then run weekly periods so evidence exists well before the deadline. Confirm the latest circular."),
'composite-skill-lab-equipment-list/':("What equipment goes in a composite skill lab?","A composite skill lab is equipped by zones, not a fixed box list: robotics and automation, electronics and sensors, AI and coding workstations, IoT modules, 3D printing and fabrication, hand tools, safety, storage and charging — quantities matched to sections per grade and existing kits, priced in an itemised BOQ."),
'atl-vs-composite-skill-lab/':("What is the difference between an ATL and a composite skill lab?","An Atal Tinkering Lab is a government innovation programme space; a composite skill lab is the CBSE-aligned, curriculum-mapped lab for skill subjects across grade bands. Many schools run one room for both purposes with a shared timetable, kits and trained teachers. KRIYAAVID supports both, without claiming government affiliation."),
'robotics-lab-vs-composite-skill-lab/':("Should our school build a robotics lab or a composite skill lab?","A robotics lab covers one sector; a composite skill lab covers robotics plus electronics, AI, IoT, fabrication and cybersecurity in one timetable-ready room, mapped to Kaushal Bodh, CT & AI and composite themes Std 3–12. If board compliance and parent breadth matter, composite is the safer single investment."),
'school-lab-utilisation-timetable/':("How many periods a week should a school skill lab run?","A healthy skill lab runs every school day: typically 1–2 periods per week for Std 3–5, 2 periods for Std 6–8, and 2 periods plus a club for Std 9–12, with section rotation planned around benching and kit trays. Utilisation is proven by student builds, not inauguration photos."),
'composite-skill-lab-icse-state-board/':("Do ICSE and State Board schools also need composite skill labs?","Composite skill labs are mandated in CBSE guidance, but ICSE and State Board schools adopt the same lab for parent demand, coding and AI readiness, and skill-subject quality. KRIYAAVID maps the Std 3–12 programme to each board's themes and timetable; confirm your board's current requirements."),
})
SITUATIONS.update({
'cbse-skill-lab-deadline-2027/':("Deadline 22 Aug 2027 — what first?","Audit space and timetable now, approve the BOQ next, train teachers before installation ends. Evidence needs weekly periods, not a last-month inauguration."),
'composite-skill-lab-equipment-list/':("What equipment do we actually approve?","Zones and quantities against sections and existing kits — robotics, electronics, AI, IoT, fabrication, safety and storage, priced line by line."),
'atl-vs-composite-skill-lab/':("ATL or composite lab — or one room for both?","One well-run room can serve tinkering and composite curriculum together with a shared timetable and trained teachers."),
'robotics-lab-vs-composite-skill-lab/':("Robotics-only, or composite?","Robotics is one sector. Composite covers the board themes parents and inspectors ask about, in the same room."),
'school-lab-utilisation-timetable/':("Our lab runs only for exhibitions","Utilisation is a timetable design: daily periods, section rotation, kit trays and a named trained teacher."),
'composite-skill-lab-icse-state-board/':("We are ICSE / State Board, not CBSE","The same running lab, mapped to your board's themes — parent demand and AI readiness do not wait for a mandate."),
})

def _tbl(headers,rows):
    return '<div class="table-wrap reveal"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'

DEADLINE_FAQ=[('What is the CBSE composite skill lab deadline?','Affiliated schools are planning toward 22 August 2027 in current CBSE skill-education guidance (Skill-75/2024, Skill-13/2026). Confirm the latest circular for your school; plan backwards from it either way.'),('What should we do first this term?','Audit the room, sections and existing kits, then approve layout and an itemised BOQ. Teacher training should start before installation finishes, so periods begin immediately.'),('Can KRIYAAVID meet our timeline?','After a free 20-minute online demo and audit, KRIYAAVID shares a phased plan: layout, BOQ, installation, curriculum and co-teaching. Email kriyaavid@gmail.com with your city and grades.')]
# Dec-19 hand-added verified section + FAQs folded in 2026-12-21 (byte-identical to live page):
DEADLINE_VERIFIED="""<section class="reveal"><div class="kicker">Who must act, and what if you miss it</div><h2>Existing schools by 22 Aug 2027. Fresh affiliation first.</h2>
<p class="lead">Schools already affiliated to CBSE must establish a Composite Skill Lab by 22 August 2027 (Circular Skill-13/2026, following Skill-75/2024). Schools seeking fresh affiliation need the lab as a mandatory prerequisite. Neither circular states a penalty for missing the date — confirm consequences with CBSE or your regional office; we recommend planning to be running well before it. CBSE circulars do not bind ICSE or State Board schools; KRIYAAVID offers the same Std 3–12 planning without a borrowed mandate. Contact for price: kriyaavid@gmail.com.</p>
<p>Skill-13/2026 asks for more than a room by a date: schools are advised to take all necessary steps for the timely establishment and effective operationalization of the lab, with accessibility, safety and adaptability for hands-on, activity-based learning across skill sectors. In practice that means a timetable slot every week, a trained teacher who owns the room, labelled storage and an inventory register, and student work you can show — not an inaugurated lab that stays locked. KRIYAAVID plans that running evidence into the Std 3–12 timetable from the first term; see the <a href="../cbse-composite-skill-lab-requirements/">requirements checklist</a> and <a href="../composite-skill-lab-equipment-list/">equipment list</a>. Verified against CBSE Circular Skill-13/2026 on 27 Dec 2026; confirm the latest circular for your school.</p>
<p>Budget approval is easier when the BOQ is phased honestly: CBSE's equipment lists are suggestive, so sectors can be sequenced — but plan all three Forms of Work from day one. Already have an ATL, robotics or computer lab? Audit and fold it in rather than ripping it out. See <a href="../cbse-composite-skill-lab-requirements/#one-lab-three-mandates">the Kaushal Bodh and CT &amp; AI hours the timetable must absorb</a>, then <a href="../composite-skill-lab-equipment-list/">what goes inside</a> and <a href="../free-demo/">book a free 20-minute demo</a>.</p></section>
"""
# Jan1 boss-approved circular section (draft deadline-circular-section-draft.md):
DEADLINE_CIRCULAR="""<section class="reveal"><div class="kicker">CBSE circular 2026</div><h2>CBSE circular 2026: which circular says what</h2>
<p class="lead">Three different CBSE circulars get mixed up in staff-room discussions. They do three different jobs:</p>
<ul>
<li><b>Skill-75/2024 (23 Aug 2024)</b> — the original direction to set up a Composite Skill Lab. This is the circular that started the conversation in most schools.</li>
<li><b>Skill-13/2026 (20 Mar 2026)</b> — the follow-up that stresses timely establishment and effective operationalization: not just a room that exists, but a lab that runs in the timetable. Existing schools plan against the 22 Aug 2027 date; schools seeking fresh affiliation meet the requirement first.</li>
<li><b>Skill-81/2025</b> — the Kaushal Bodh annexure for Classes VI–VIII (about 110 hours a year, roughly 160 periods, in two consecutive periods twice a week excluding exam time). It decides how much timetable the lab must absorb, which is why the timetable should be planned before the room is finished.</li>
</ul>
<p>So the practical question is not "have we bought equipment?" but "can we show weekly periods, a trained teacher, labelled storage and student work, well before the deadline?" That evidence is what operationalization looks like.</p>
<h3>A principal's checklist, term by term</h3>
<ol>
<li><b>This term:</b> confirm the current circular on the official CBSE Academic website, <a href="../cbse-composite-skill-lab-requirements/">audit the room</a> and existing labs, and decide which skill subjects your school will run for Std 3–12.</li>
<li><b>Next term:</b> approve an <a href="../composite-skill-lab-vendor-checklist/">itemised BOQ</a> (what is included, what is excluded, who owns what), install, and train the named teacher plus a cover teacher.</li>
<li><b>Every term after:</b> run the lab in the regular timetable, keep the period register and student portfolios, and review utilisation — not inauguration photos — with management.</li>
</ol>
<p>KRIYAAVID helps schools set up an advanced skill lab and <a href="../lab-that-actually-runs/">run it every week</a> — lab, STEM toolkits, curriculum and trained teachers for Std 3–12 — or upgrade an existing lab so it runs every week, not locked rooms. Office: Bengaluru, Karnataka, India. Contact for price: kriyaavid@gmail.com.</p>
<p><i>Confirm the current circular on the official CBSE Academic website before approving space or spend. KRIYAAVID is not affiliated with CBSE; this page summarises public circulars for planning only.</i></p></section>
"""
# Jan2 boss-approved sources section (draft deadline-sources-section-draft.md):
DEADLINE_SOURCES="""<section class="reveal"><div class="kicker">Verify at source</div><h2>Sources principals can verify</h2>
<p>Do not take any vendor's word for the deadline — including ours. CBSE Circular No. Skill-75/2024 dated 23.08.2024 advised schools to set up either one Composite Skill Lab of 600 sq. ft. for classes VI–XII, or two labs of 400 sq. ft. each (VI–X and XI–XII); schools already affiliated must establish the lab within three years of that circular, and a Composite Skill Lab is a mandatory requirement for schools seeking fresh affiliation. CBSE Circular No. Skill-13/2026 dated 20.03.2026 restates that timeline as 22nd August 2027 for already-affiliated schools and points schools to the official guidelines booklet covering infrastructure requirements, tool specifications, safety norms and implementation plan. KRIYAAVID is not affiliated with CBSE; we design, equip and run composite skill labs for Std 3–12 with reference to these published guidelines — lab, STEM toolkits, curriculum and trained teachers, so the lab runs every week, not locked. Office: Bengaluru, Karnataka, India. Contact for price: kriyaavid@gmail.com.</p>
<ul>
<li><a href="https://cbseacademic.nic.in/web_material/Circulars/2024/75_Circular_2024.pdf">CBSE Circular No. Skill-75/2024 (23.08.2024) — official PDF</a></li>
<li><a href="https://cbseacademic.nic.in/web_material/Circulars/2026/13_Circular_2026.pdf">CBSE Circular No. Skill-13/2026 (20.03.2026) — official PDF</a></li>
<li><a href="https://cbseacademic.nic.in/web_material/skilledu/comp_skill_lab.pdf">CBSE Composite Skill Lab guidelines booklet — official PDF</a></li>
</ul>
<p><a href="../cbse-composite-skill-lab-requirements/">Requirements checklist →</a> · <a href="../composite-skill-lab-equipment-list/">Equipment list →</a> · <a href="../kaushal-bodh/">Kaushal Bodh →</a> · <a href="../ai-ct-lab/">CT &amp; AI lab →</a> · <a href="../free-demo/">Free 20-minute demo →</a></p></section>
"""
DEADLINE_FAQ+=[
('What happens if we miss the 22 August 2027 deadline?','The circulars do not state a penalty. Confirm with CBSE or your regional office; we recommend planning to be running well before the date.'),
('How long does setup take?',"It depends on room readiness and sectors chosen. KRIYAAVID confirms a dated plan after audit — we don't promise a fixed number before seeing the room."),
('Can we start with one sector?',"CBSE's booklet recommends at least three skill subjects across the three forms of work, and its equipment lists are suggestive — so phasing is possible, but plan all three forms from day one. Contact for price: kriyaavid@gmail.com."),
('How do Kaushal Bodh and CT & AI hours affect deadline planning?',"Plan the timetable before the room is finished. CBSE Circular Skill-81/2025 annexure puts Kaushal Bodh (Classes VI-VIII) at about 110 hours of skill education a year (approx. 160 periods), in two consecutive periods twice a week excluding exam time. CBSE's CT & AI Classes 3–8 Curriculum allocates 50 hours a year in Classes 3–5 and 100 hours a year in Classes 6–8. KRIYAAVID maps both into one Std 3–12 lab timetable from Bengaluru, Karnataka, India — contact for price: kriyaavid@gmail.com. Verified against cbseacademic.nic.in on 29 Dec 2026."),
('Where can I verify the CBSE Composite Skill Lab deadline myself?','In CBSE Circular No. Skill-75/2024 dated 23.08.2024 and Circular No. Skill-13/2026 dated 20.03.2026 on cbseacademic.nic.in. Skill-13/2026 states already-affiliated schools must establish a Composite Skill Lab by 22nd August 2027, and a lab is a mandatory requirement for fresh affiliation. KRIYAAVID is not affiliated with CBSE; contact for price: kriyaavid@gmail.com.'),
]
sit_page('cbse-skill-lab-deadline-2027/','CBSE Composite Skill Lab Deadline: 22 Aug 2027',
'CBSE skill lab deadline 22 Aug 2027: principal timeline — audit, BOQ, installation, teacher training, weekly periods. kriyaavid@gmail.com',
'Schools that treat 22 August 2027 as an installation date will inaugurate a room with no evidence behind it. The deadline is really a utilisation deadline: layout approved, equipment installed, teachers trained and weekly Std 3–12 periods running long enough to show student work. KRIYAAVID works backwards from your term calendar — audit first, itemised BOQ second, co-teaching from week one. Confirm the latest CBSE circular for your school.',
[('Audit now','Room, sections, timetable and existing kits — what to keep, repair or add.','<a href="../cbse-composite-skill-lab-requirements/">Requirements →</a>'),
('Approve the BOQ','Zones and quantities priced line by line for management approval.','<a href="../composite-skill-lab-cost/">Cost & BOQ →</a>'),
('Train before launch','Co-teachers plus KRIYAAVID L1–L3 internal certification, so day one is a real period.','<a href="../teacher-training/">Teacher training →</a>'),
('Prove weekly use','Student builds, showcases and portfolios inspectors and parents can see.','<a href="../inspection-ready-skill-lab/">Inspection checklist →</a>')],
'<section><div class="kicker reveal">Work backwards</div><h2 class="reveal">A term-by-term timeline principals can approve.</h2>'+_tbl(['Phase','What happens','Evidence produced'],[
['1 · Audit','Room (600 sq ft or 2×400 planning), sections, timetable, existing kits','Audit note + layout sketch'],
['2 · Approve','Itemised BOQ: zones, quantities, curriculum, teacher model','Management-approved BOQ'],
['3 · Install & train','Benching, storage, charging, safety; L1–L3 teacher cohorts','Installed lab + trained owners'],
['4 · Run weekly','Co-taught Std 3–12 periods, Kaushal Bodh and CT & AI mapped','Student builds + portfolios'],
['5 · Showcase','Term showcase, parent demonstration, documentation file','Inspection-ready evidence']])+'<p class="reveal">Start with the <a href="../free-demo/">free 20-minute online demo</a>. Office: Bengaluru, Karnataka; schools across India on enquiry.</p></section>',
DEADLINE_FAQ,'The Deadline Is <em>Utilisation,</em> Not Inauguration.','Audit, BOQ, teachers, weekly periods — in that order.','01-robotics-students-project.jpg','Students building in a composite skill lab before the CBSE deadline',
['CBSE composite skill lab deadline 2027','22 August 2027 skill lab','CBSE skill lab timeline principal','composite skill lab planning timeline'],pre_faq=DEADLINE_VERIFIED+DEADLINE_CIRCULAR+DEADLINE_SOURCES)

EQUIP_FAQ=[('What equipment is essential on day one?','Benching, storage and charging; robotics and electronics kits by grade band; coding workstations; hand tools and safety; display for student work. AI, IoT and fabrication zones phase in by sections and budget.'),('How are quantities decided?','By sections per grade and team size at each bench, minus audited working kits you already own. That is why KRIYAAVID quotes an itemised BOQ, not a package.'),('Does KRIYAAVID publish equipment prices?','Pricing is school-specific and itemised — contact kriyaavid@gmail.com for price after the free demo and audit.')]
# Dec-19 hand-added verified section + FAQs folded in 2026-12-21 (byte-identical to live page):
EQUIP_VERIFIED="""<section class="reveal"><div class="kicker">Mandatory, recommended, suggestive</div><h2>There is no single compulsory "CBSE kit".</h2>
<p class="lead">CBSE's guidelines booklet lists tools sector-wise, but Circular Skill-13/2026 states those lists are suggestive — schools adopt based on readiness and requirements. The lab itself, with necessary equipment, is mandatory (Skill-75/2024); at least three skill subjects across the three Forms of Work — Life Forms, Machines &amp; Materials, Human Services — are recommended. A working lab needs sector toolkits, safe storage for student work, workbenches, power, a safety corner and a trained teacher. KRIYAAVID's Std 3–12 BOQ is school-specific — contact kriyaavid@gmail.com for price after a free demo and audit.</p>
<p>Booklet sectors include Agriculture &amp; Gardening, Food Production, Electronics/Mechatronics, Apparel, Automotive, Carpentry/Woodwork, IT/ITeS, AVGC &amp; Media, Healthcare, Beauty &amp; Wellness and Retail, plus suggested AI-integration equipment. KRIYAAVID builds deepest in electronics/mechatronics, IT and AI, fabrication and agriculture-linked projects, and plans other sectors with your teachers — we never present another company's products as ours. Room prerequisites from the booklet: 600 sq ft (or 2×400), batches of 25–40 students, ventilation and exhaust, at least two clear walls, proper wiring, and water/drainage where a sink is needed. Kits alone become a locked lab; spares, consumables and an annual review are planned in from day one.</p>
<p>Safety is equipment too, not an afterthought. CBSE's guidelines booklet (Chapter 4) places a dedicated safety corner near the lab entrance so gear is reachable in an emergency, with first-aid procedures displayed, clear safety posters, and regular drills so students know the procedure before they need it. It also asks for safety to be built in at installation: cable management to prevent tripping, surge protection, tool labels with hazard warnings, accessible emergency stops, and sharp tools stored on pegboards with safety locks. KRIYAAVID plans these lines into the same BOQ as the sector kits for Std 3–12 — see the <a href="../cbse-composite-skill-lab-requirements/">requirements checklist</a> and the <a href="../cbse-skill-lab-deadline-2027/">22 August 2027 deadline plan</a>. Verified against the CBSE Composite Skill Lab guidelines booklet, Chapter 4, on 28 Dec 2026. Contact for price: kriyaavid@gmail.com.</p>
<p><a href="../cbse-composite-skill-lab-requirements/">What CBSE requires →</a> · <a href="../cbse-skill-lab-deadline-2027/">CBSE deadline: 22 August 2027 →</a> · <a href="../fabbay-fabrication-lab/">FabBay fabrication →</a> · <a href="../teacher-training/">Teacher training →</a> · <a href="../free-demo/">Free 20-minute demo →</a></p></section>
"""
EQUIP_FAQ+=[
('What equipment is compulsory?',"The lab with necessary equipment is mandatory (Skill-75/2024); the booklet's tool lists are suggestive (Skill-13/2026). Choose sectors for your students and local context — we help you justify every line in the BOQ."),
('Do you sell kits separately?',"KRIYAAVID's model is lab + toolkits + curriculum + trained teachers for Std 3–12; contact kriyaavid@gmail.com to discuss scope."),
('What about 3D printing and fabrication?','Fabrication sits under Machines & Materials; see our FabBay fabrication lab page. Contact for price: kriyaavid@gmail.com.'),
]
# Jan1 boss-approved Kaushal Bodh + CT & AI equipment section (draft equipment-kaushal-ctai-section-draft.md):
EQUIP_KAUSHAL="""<section class="reveal"><div class="kicker">Buy once, for both</div><h2>Buy equipment for the timetable you must run: Kaushal Bodh + CT &amp; AI</h2>
<p class="lead">An equipment list is only useful if it matches the periods on your timetable. Two CBSE programmes decide most of those periods:</p>
<ul>
<li><b><a href="../kaushal-bodh/">Kaushal Bodh</a>, Classes VI–VIII (Circular Skill-81/2025, 28 Oct 2025).</b> Skill Education using NCERT's Kaushal Bodh textbooks is mandatory, with 110 hours a year (about 160 periods) in two consecutive periods, twice a week, excluding exam time. Each class does three projects a year — one each for work with life forms, work with materials and machines, and work providing human services — nine projects by the end of Class VIII. The circular's annexure says schools with a Composite Skill Lab may use its tools and equipment for these projects, and tools procured for Kaushal Bodh may later be incorporated into the Composite Skill Lab. In plain words: buy once, for both — every tool should serve a named project in one of the three forms of work.</li>
<li><b><a href="../ai-ct-lab/">Computational Thinking and AI</a>, Classes III–VIII (Circular Acad-15/2026, 1 Apr 2026).</b> CBSE introduced the CT and AI curriculum framework from session 2026–27 to build logical reasoning, problem-solving, pattern recognition and algorithmic thinking. That is why the computing and electronics zones on this page are core equipment, not optional extras — younger students start with foundations, and the same lab carries them into Kaushal Bodh projects in Std 6–8.</li>
</ul>
<p>So judge every line of a vendor's equipment list with three questions: Which form of work does it serve? Which class and project use it, in which term? Who is the trained teacher, and where is it stored between periods? If a line cannot answer all three, it is decoration — and decoration is how labs get locked. KRIYAAVID builds the list backwards from your Std 3–12 timetable: lab, STEM toolkits, curriculum and trained teachers, so the equipment is used every week. Existing CBSE schools plan against <a href="../cbse-skill-lab-deadline-2027/">22 August 2027</a>; see the <a href="../cbse-composite-skill-lab-requirements/">requirements</a> and deadline pages before approving space or spend.</p>
<p>Office: Bengaluru, Karnataka, India. Contact for price: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>. KRIYAAVID is not affiliated with CBSE; this page summarises public circulars for planning only — confirm the current circular on CBSE Academic.</p></section>
"""
EQUIP_FAQ+=[
('Can Kaushal Bodh project tools be used in the Composite Skill Lab?','Yes. CBSE Circular Skill-81/2025 says schools with a Composite Skill Lab may use its tools and equipment for Kaushal Bodh projects in Classes VI–VIII, and tools procured for those projects may later be incorporated into the Composite Skill Lab. KRIYAAVID plans one equipment list for both, inside a Std 3–12 programme. Contact for price: kriyaavid@gmail.com.'),
('Which circular covers CT and AI for Classes 3–8?','CBSE Circular Acad-15/2026 (1 April 2026) launched the Computational Thinking and Artificial Intelligence curriculum framework for Classes III–VIII from session 2026–27. KRIYAAVID is not affiliated with CBSE; we design labs and curriculum with reference to published CBSE guidelines for Std 3–12 schools. Contact for price: kriyaavid@gmail.com.'),
]
sit_page('composite-skill-lab-equipment-list/','Composite Skill Lab Equipment List for Schools',
'Composite skill lab equipment list by zone for Std 3–12 schools: robotics, electronics, AI, IoT, 3D printing, safety, storage. Itemised BOQ: kriyaavid@gmail.com',
'Principals approving equipment should approve zones and quantities, not a vendor box list. A composite skill lab needs seven zones working together — robotics, electronics, AI and coding, IoT, fabrication, tools and safety, storage and charging — with quantities set by sections per grade and the kits you already own. KRIYAAVID audits first, then prices every line in a school-specific BOQ.',
[('Robotics zone','Robot cars, arms, motors and sensors for team benches.','<a href="../robotics-lab-for-schools/">Robotics lab →</a>'),
('Electronics zone','Circuits, breadboards, microcontrollers and measurement.','<a href="../electronics-lab-for-schools/">Electronics →</a>'),
('AI & coding zone','Workstations for block coding, Python and AI projects.','<a href="../ai-lab-for-schools/">AI lab →</a>'),
('Fabrication zone','3D printing, design tools and finishing — the FabBay.','<a href="../3d-printing-lab-for-schools/">FabBay →</a>')],
'<section><div class="kicker reveal">Zone by zone</div><h2 class="reveal">The equipment list, organised the way periods run.</h2>'+_tbl(['Zone','Core equipment','Grade bands'],[
['Robotics & automation','Robot kits, motors, sensors, line-follower and arm builds','Std 3–12'],
['Electronics & embedded','Breadboards, components, microcontrollers, multimeters','Std 6–12'],
['AI & coding','Workstations, CT & AI lesson packs, Python and vision projects','Std 3–12'],
['IoT','Sensor nodes, greenhouse, water and energy monitoring builds','Std 6–12'],
['Fabrication (FabBay)','3D printers, CAD, hand tools, finishing and display','Std 6–12'],
['Safety & storage','PPE, lockable storage, charging, labelled trays, first aid','All grades'],
['Curriculum & teachers','Lesson packs, assessment evidence, co-teaching, L1–L3 training','Std 3–12']])+'<p class="reveal">Compare any vendor against this table, then read <a href="../how-to-choose-stem-lab-partner/">how to choose a STEM lab partner</a>. Contact for price: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.</p></section>',
EQUIP_FAQ,'Approve Zones, <em>Not Box Lists.</em>','Seven zones, quantities by sections, priced line by line.','22-breadboard-wires-closeup.jpg','Electronics breadboard and wires in a school skill lab',
['composite skill lab equipment list','skill lab BOQ equipment zones','STEM lab equipment schools India','composite lab instruments list'],pre_faq=EQUIP_VERIFIED+EQUIP_KAUSHAL)

ATLCOMP_FAQ=[('Is KRIYAAVID affiliated with Atal Innovation Mission?','No. ATL is an Atal Innovation Mission / NITI Aayog programme. KRIYAAVID is an independent partner supporting setup, curriculum, toolkits and teacher training for tinkering and composite labs, with no government affiliation claim.'),('Can one room serve both ATL and composite purposes?','Yes, with one timetable, shared kit zones and trained teachers mapping projects to both tinkering goals and composite curriculum themes.'),('We have an ATL but no composite lab. Where do we start?','Audit the ATL room and kits, map Std 3–12 curriculum onto it, and fill gaps through an itemised BOQ. Start with a free online demo.'),('Does having an ATL remove the need for a composite skill lab?','Not automatically. ATL is an innovation programme; composite skill lab planning follows CBSE skill-education guidance for timetabled subjects. Many schools meet both with one room, shared zones and one timetable — confirm the current circular for your school.'),('Where should we verify the requirements?','In the primary sources: Atal Innovation Mission for ATL, and CBSE circulars Skill-75/2024 and Skill-13/2026 for composite skill labs. KRIYAAVID claims no affiliation with either body.')]
sit_page('atl-vs-composite-skill-lab/','ATL vs Composite Skill Lab for Schools',
'ATL vs composite skill lab for principals: programme, curriculum, space, teachers, one room for both. Std 3–12. kriyaavid@gmail.com',
'An Atal Tinkering Lab is a government innovation-programme space built for open-ended tinkering. A composite skill lab is the CBSE-aligned room where skill subjects run inside the timetable across grade bands. They are different mandates with overlapping equipment — which is why many schools run one well-managed room for both, with a shared timetable, zoned kits and trained teachers. KRIYAAVID supports both models and claims no government affiliation.',
[('ATL purpose','Innovation, tinkering and project culture beyond the syllabus.','<a href="../atl-tinkering-lab-india/">ATL support →</a>'),
('Composite purpose','Curriculum-mapped skill periods: Kaushal Bodh, CT & AI, sectors.','<a href="../composite-skill-lab/">Composite blueprint →</a>'),
('Shared zones','Robotics, electronics, IoT and fabrication serve both.','<a href="../composite-skill-lab-equipment-list/">Equipment list →</a>'),
('One teacher model','Co-teaching and certification keep both timetables alive.','<a href="../teacher-training/">Teacher training →</a>')],
'<section><div class="kicker reveal">Side by side</div><h2 class="reveal">ATL vs composite skill lab, honestly compared.</h2>'+_tbl(['Question','ATL tinkering lab','Composite skill lab'],[
['Origin','Atal Innovation Mission programme','CBSE skill-education guidance'],
['Main job','Open-ended innovation and tinkering','Curriculum-mapped skill periods'],
['Classes','School-wide innovation culture','Grade-banded, Std 3–12 programme'],
['Evidence','Projects, exhibitions, competitions','Portfolios, assessment, showcases'],
['Space planning','Tinkering room as sanctioned','600 sq ft or 2×400 planning'],
['KRIYAAVID role','Revival, kits, curriculum, teachers','Setup, BOQ, curriculum, co-teaching'],['If you already have one','Audit and map composite curriculum onto the ATL room','Add tinkering clubs and open project time'],['Decision rule','Choose ATL focus for innovation culture beyond syllabus','Choose composite focus for timetabled skill subjects and board planning']])+'<p class="reveal">Whichever room you have, utilisation decides value. See <a href="../locked-school-lab/">locked-lab revival</a> if either space sits unused.</p></section>',
ATLCOMP_FAQ,'Two Mandates. <em>One Working Room.</em>','Tinkering culture plus curriculum periods, one timetable.','07-teens-robotics-teamwork.jpg','Students prototyping together in a tinkering lab',
['ATL vs composite skill lab','difference ATL composite lab','Atal Tinkering Lab composite skill lab','tinkering lab vs skill lab'])

ROBCOMP_FAQ=[('Is a robotics lab enough for CBSE skill requirements?','Robotics alone rarely covers the composite expectation across sectors and grade bands. Confirm the current circular; most schools plan composite coverage with robotics as one strong zone.'),('Can we start with robotics and expand?','Yes. Phase by sector: robotics and electronics first, then AI, IoT and fabrication — planned in the BOQ so benches, storage and charging already fit the full lab.'),('Which do parents value more?','Visible breadth: coding, AI, robotics and product showcases across Std 3–12, not one club for a few students.')]
sit_page('robotics-lab-vs-composite-skill-lab/','Robotics Lab vs Composite Skill Lab for Schools',
'Robotics lab vs composite skill lab: sectors, board coverage, parent demand and phasing for Std 3–12 schools. KRIYAAVID free demo: kriyaavid@gmail.com',
'A robotics lab teaches one sector very well. A composite skill lab teaches robotics plus electronics, AI, IoT, fabrication and cybersecurity in one timetable-ready room, mapped to Kaushal Bodh, CT & AI and composite themes. For principals weighing board compliance, parent breadth and one-room budgets, composite is usually the safer single investment — with robotics as its strongest zone, not its only one.',
[('Robotics depth','Cars, arms, sensors and competitions students love.','<a href="../robotics-lab-for-schools/">Robotics lab →</a>'),
('Composite breadth','Six sectors, one room, every grade band Std 3–12.','<a href="../composite-skill-lab/">Composite blueprint →</a>'),
('Board coverage','Kaushal Bodh and CT & AI mapped inside periods.','<a href="../kaushal-bodh/">Kaushal Bodh →</a>'),
('Phased budget','Start strong, expand zones by term in one BOQ.','<a href="../composite-skill-lab-cost/">Cost & BOQ →</a>')],
'<section><div class="kicker reveal">Decision table</div><h2 class="reveal">Robotics-only vs composite, for management.</h2>'+_tbl(['Factor','Robotics lab','Composite skill lab'],[
['Sectors','Robotics and coding','Robotics, electronics, AI, IoT, fabrication, cybersecurity'],
['Board themes','Partial','Kaushal Bodh, CT & AI, composite sectors'],
['Grades served','Often club or senior bands','Std 3–12, level by level'],
['Parent story','One visible activity','Breadth plus showcases every term'],
['Risk','Narrow use, one enthusiast teacher','Needs timetable discipline — solved by co-teaching']])+'<p class="reveal">Read the <a href="../composite-skill-lab-equipment-list/">equipment list by zone</a> before approving either route.</p></section>',
ROBCOMP_FAQ,'One Sector, <em>or the Whole Future?</em>','Robotics as the strongest zone of a composite lab.','05-teen-robotics-workshop.jpg','Students in a robotics workshop building and coding',
['robotics lab vs composite skill lab','robotics lab or STEM lab school','composite lab vs robotics lab India'])

UTIL_FAQ=[('How many lab periods per week per class?','Typically 1–2 for Std 3–5, 2 for Std 6–8, and 2 plus a club for Std 9–12, adjusted to sections and benching. The lab itself should run every school day.'),('How can many sections share one lab?','Section rotation planned around team benches, labelled kit trays and charging, with parallel theory or coding tasks where needed.'),('How is utilisation proven?','Timetable records, student builds, portfolios, showcases and term reviews — evidence parents and inspectors can inspect.')]
sit_page('school-lab-utilisation-timetable/','School Lab Timetable & Utilisation Std 3–12',
'School skill lab utilisation timetable: periods per grade band, section rotation, kit trays, trained teachers, evidence. KRIYAAVID Std 3–12: kriyaavid@gmail.com',
'A lab used only for exhibitions is a showroom. Healthy utilisation means the room runs every school day: grade-banded periods, section rotation around team benches, labelled kit trays that reset in minutes, and a named trained teacher accountable for the timetable. KRIYAAVID designs that operating system with your sections — then co-teaches until your faculty own it.',
[('Daily periods','Every grade band timetabled, not exhibition-only.','<a href="../composite-skill-lab/">Running-lab model →</a>'),
('Section rotation','Benching, trays and charging planned for your strength.','<a href="../skill-lab-setup-for-schools/">Lab setup →</a>'),
('Named owners','Trained teacher plus certified backup, always.','<a href="../teacher-training/">Teacher training →</a>'),
('Visible evidence','Builds, portfolios and showcases each term.','<a href="../inspection-ready-skill-lab/">Inspection checklist →</a>')],
'<section><div class="kicker reveal">Operating rhythm</div><h2 class="reveal">Periods per grade band, planned honestly.</h2>'+_tbl(['Grade band','Typical rhythm','What students finish'],[
['Std 3–5 · Explore','1–2 periods/week','Circuits, simple robots, block-coding builds'],
['Std 6–8 · Build','2 periods/week','Robotics, sensors, Python basics, IoT models'],
['Std 9–10 · Create','2 periods + club','AI, automation and product projects'],
['Std 11–12 · Innovate','2 periods + club','Capstone products, cybersecurity, pitches']])+'<p class="reveal">If your current lab cannot hold this rhythm, start with <a href="../locked-school-lab/">locked-lab revival</a>.</p></section>',
UTIL_FAQ,'Used Every Day, <em>Not Exhibition Day.</em>','Timetable, rotation, owners and evidence — designed together.','03-children-robotics-together.jpg','Students building robotics together in weekly lab periods',
['school lab utilisation timetable','skill lab periods per week','lab utilisation plan school','composite lab timetable'])

BOARD_FAQ=[('Does the CBSE composite lab mandate apply to ICSE or State Board schools?','The mandate sits in CBSE guidance; confirm your own board requirements. ICSE and State Board schools adopt composite labs for skill quality, coding and AI readiness, and parent demand.'),('How is curriculum mapped for our board?','KRIYAAVID maps Std 3–12 builds to your board themes and timetable, including computational thinking, AI and skill-subject expectations, level by level.'),('Where does KRIYAAVID serve ICSE and State Board schools?','Office in Bengaluru, Karnataka; Karnataka and South India first, schools across India on enquiry. Demos start online.')]
sit_page('composite-skill-lab-icse-state-board/','Composite Skill Lab for ICSE & State Schools',
'Composite skill lab for ICSE and State Board schools Std 3–12: curriculum mapping, robotics, AI, IoT, trained teachers. Free demo: kriyaavid@gmail.com',
'The composite skill lab mandate is written in CBSE guidance, but parent demand does not check board affiliation. ICSE and State Board principals face the same questions — where is coding, robotics and AI in this school? KRIYAAVID runs the same closed loop for every board: lab, toolkits, Std 3–12 curriculum mapped to your themes, and trained co-teachers inside your timetable.',
[('Board-mapped curriculum','Themes and periods planned around your syllabus.','<a href="../coding-curriculum-for-schools/">Coding curriculum →</a>'),
('Parent-visible proof','Builds, take-home projects and showcases.','<a href="../parents-coding-robotics-school/">Parent demand →</a>'),
('Trained teachers','Co-teaching plus KRIYAAVID L1–L3 internal certification for faculty.','<a href="../teacher-training/">Teacher training →</a>'),
('Honest BOQ','Itemised, school-specific quote. Contact for price.','<a href="../composite-skill-lab-cost/">Cost & BOQ →</a>')],
'<section><div class="kicker reveal">Every board, same loop</div><h2 class="reveal">Why non-CBSE schools build composite labs anyway.</h2><p class="lead reveal">Admissions tours now include the lab. Parents compare future readiness across boards, students expect AI and robotics, and skill subjects need hands-on evidence. A running composite lab answers all three — without waiting for a mandate. Confirm your board’s current requirements; KRIYAAVID plans space, equipment and teachers around them.</p><p class="reveal">Compare with the <a href="../cbse-composite-skill-lab-requirements/">CBSE requirements guide</a>, then book a <a href="../free-demo/">free 20-minute online demo</a>.</p></section>',
BOARD_FAQ,'Parent Demand <em>Does Not Check the Board.</em>','Composite labs for ICSE and State Board schools, Std 3–12.','10-students-laptops-teacher.jpg','Students coding with a trained teacher',
['composite skill lab ICSE','skill lab State Board schools','STEM lab ICSE school India','robotics lab ICSE State Board'])



# ===== Chandigarh + FabBay pages (rank-changes 2026-12-19; genuine service pages, not doorways) =====
AI_ANSWERS.update({
'composite-skill-lab-chandigarh/':("How does KRIYAAVID serve Chandigarh schools?","KRIYAAVID serves Chandigarh and Tricity schools Std 3–12 on a North India model: free online demo first, then on-campus setup, toolkits, curriculum and trained-teacher support on request. Office is in Bengaluru, Karnataka — no Chandigarh branch is claimed. Composite lab planning guidance: Skill-13/2026, 600 sq ft or 2×400 sq ft, affiliated CBSE schools by 22 August 2027."),
'fabbay-fabrication-lab/':("What is the KRIYAAVID FabBay fabrication lab?","The FabBay is the fabrication zone of the KRIYAAVID composite skill lab for Std 3–12: sketch, CAD, 3D print, finish and pitch real products, with supervised machine safety, print logs and trained teachers. It sits inside the composite lab alongside robotics, electronics, AI and IoT. Contact kriyaavid@gmail.com for price."),
})
CHD_FAQ=[('Does KRIYAAVID have an office in Chandigarh?','No — our office is in Bengaluru, Karnataka, and we do not claim a Chandigarh branch. Chandigarh and Tricity schools are served on our North India model: free 20-minute online demo first, then on-campus setup, installation and teacher training arranged on request once scope is clear.'),
('Which areas around Chandigarh do you serve?','Chandigarh, Mohali and Panchkula schools on enquiry, with the same online-demo-first model for other North India school cities. Email kriyaavid@gmail.com with your city, board and grades and we will explain coverage honestly.'),
('What space and timeline should a Chandigarh CBSE school plan for?','Planning guidance: one 600 sq ft composite skill lab, or 2×400 sq ft where the framework allows, under CBSE Circular Skill-75/2024 restated in Skill-13/2026, with affiliated schools establishing the lab by 22 August 2027. Confirm the latest circular for your school.'),
('How many hours do Kaushal Bodh and CT & AI need?','Planning guidance: Kaushal Bodh Std 6–8 about 110 hours a year; CT & AI (Acad-15/2026 planning; resource books in Acad-18/2026) about 50 hours a year for Std 3–5 and about 100 hours a year for Std 6–8 — mapped into your timetable with trained co-teachers, inside the wider Std 3–12 programme.'),
('Which boards and classes are covered?','Std 3–12 for CBSE, ICSE and State Board schools, including Kaushal Bodh and Computational Thinking & AI themes.'),
('How much does a composite skill lab in Chandigarh cost?','Pricing is school-specific — strength, grades, room and scope decide the itemised BOQ, including setup travel planning. Contact kriyaavid@gmail.com for price after the free demo; no one-size package price is published.')]
sit_page('composite-skill-lab-chandigarh/','Composite Skill Lab in Chandigarh Std 3–12',
'Composite skill lab setup for Chandigarh & Tricity schools Std 3–12: online demo, on-campus setup, toolkits, curriculum, trained teachers. kriyaavid@gmail.com',
'KRIYAAVID builds and runs composite skill labs for Chandigarh, Mohali and Panchkula schools Std 3–12 — robotics, AI, IoT, electronics, fabrication and cybersecurity in regular periods, with STEM toolkits, curriculum and trained teachers as one system. Our office is in Bengaluru, Karnataka; Chandigarh schools start with a free online demo, and setup, installation and teacher training happen on your campus on request. No local branch is claimed — the model is stated plainly so management can judge it.',
[('Online demo first','A free 20-minute video walkthrough of the lab, Std 3–12 curriculum map and teacher model — before any visit is planned.','<a href="../free-demo/">Free demo →</a>'),
('On-campus setup','Benching, zones, storage, charging and safety installed in your room, planned for section strength.','<a href="../skill-lab-setup-for-schools/">Lab setup →</a>'),
('Curriculum Std 3–12','Kaushal Bodh (Std 6–8) and CT & AI (Std 3–8) themes inside regular periods, CBSE/ICSE/State Board.','<a href="../kaushal-bodh/">Kaushal Bodh →</a>'),
('Trained teachers','Co-teaching plus KRIYAAVID L1–L3 internal certification, so periods never depend on one hire.','<a href="../teacher-training/">Teacher training →</a>')],
'<section><div class="kicker reveal">Tricity campus reality</div><h2 class="reveal">Planned-city campuses,<br>parent-visible STEM.</h2><p class="lead reveal">Chandigarh and Tricity parents compare schools on future readiness, and principals carry the same CBSE planning questions as anywhere in India: composite lab space, Kaushal Bodh hours, CT &amp; AI periods, and a teacher model that survives staff transfers. KRIYAAVID answers with one closed loop — lab, toolkits, curriculum and trained teachers — evidenced by student builds parents can watch working, not brochure claims.</p><p class="reveal">Compare the <a href="../composite-skill-lab/">composite skill lab blueprint</a>, the <a href="../cbse-composite-skill-lab-requirements/">CBSE requirements guide</a> and the <a href="../composite-skill-lab-cost/">cost &amp; BOQ guide</a> before the demo, so your questions are sharp.</p></section>'
+'<section><div class="kicker reveal">Circulars & hours · planning guidance</div><h2 class="reveal">The numbers Chandigarh principals plan around.</h2><p class="lead reveal"><b>Skill-13/2026</b> (restating Skill-75/2024): <b>600 sq ft, or 2×400 sq ft</b> where the framework allows, affiliated CBSE schools establishing the composite lab by <b>22 August 2027</b>. <b>Acad-15/2026</b> planning for CT &amp; AI (resource books in Acad-18/2026): about <b>50 hours a year (Std 3–5)</b> and about <b>100 hours a year (Std 6–8)</b>. <b>Kaushal Bodh Std 6–8:</b> about <b>110 hours a year</b> across the three Forms of Work, closing with a Kaushal Mela showcase. Confirm the latest circular for your board — then KRIYAAVID maps layout, section rotation and teacher cover around your actual timetable, including the <a href="../ai-ct-lab/">CT &amp; AI lab</a> and <a href="../fabbay-fabrication-lab/">FabBay fabrication zone</a>.</p></section>',
CHD_FAQ,'A Composite Skill Lab for <em>Chandigarh Schools</em>','Online demo first, on-campus setup next — Tricity Std 3–12, honestly served from Bengaluru.','01-robotics-students-project.jpg','Students building robotics in a composite skill lab',
['composite skill lab Chandigarh','STEM lab Chandigarh','robotics lab Chandigarh schools','skill lab Mohali','skill lab Panchkula','CBSE composite skill lab Chandigarh','KRIYAAVID Chandigarh'])

FAB_FAQ=[('What is the FabBay?','The FabBay is the fabrication zone inside the KRIYAAVID composite skill lab: sketching, CAD, 3D printing, finishing and product pitching for Std 3–12, supervised by trained teachers with machine-safety routines and print logs.'),
('Is the FabBay separate from the composite skill lab?','It is one zone of the composite lab, alongside robotics, electronics, AI and IoT — so a printed enclosure, a wired circuit and coded behaviour come together in one product, in one room, in regular periods. Schools can also phase fabrication in after the core lab is running.'),
('Which classes use the FabBay?','Std 3–12, level by level: Std 3–5 design shapes and watch ideas become objects; Std 6–8 print functional parts and enclosures; Std 9–12 prototype products with costing, branding and pitch.'),
('How is machine safety handled?','Supervised operation, safety cards at each machine, material and ventilation planning, print logs and termly maintenance checks — designed into the layout before equipment arrives.'),
('How much does a FabBay cost?','School-specific BOQ by printers, materials, sections and scope. Contact kriyaavid@gmail.com for price after the free demo; no one-size published price.')]
sit_page('fabbay-fabrication-lab/','FabBay Fabrication Lab for Schools Std 3–12',
'KRIYAAVID FabBay fabrication lab for Std 3–12 schools: sketch, CAD, 3D printing, finishing, product pitch, trained teachers. Free demo: kriyaavid@gmail.com',
'The FabBay is where KRIYAAVID students stop describing products and start holding them: sketch, CAD, 3D print, finish, cost and pitch — inside the composite skill lab, in regular Std 3–12 periods, with trained teachers and machine-safety routines. Fabrication is not a printer in a corner; it is the zone where robotics enclosures, IoT housings and student product ideas become real, testable objects.',
[('Design pathway','Sketching to simple CAD to slicing to printing to finishing, level by level.','<a href="../3d-printing-lab-for-schools/">3D printing guide →</a>'),
('Product thinking','Every print answers: who is it for, what does it cost, how is it better?','<a href="../incubation/">Incubation →</a>'),
('Safety & upkeep','Safety cards, supervised operation, print logs, termly maintenance.','<a href="../skill-lab-setup-for-schools/">Lab setup →</a>'),
('Inside the composite lab','Fabrication beside robotics, electronics, AI and IoT — one room, one timetable.','<a href="../composite-skill-lab/">Composite blueprint →</a>')],
'<section><div class="kicker reveal">Grade bands</div><h2 class="reveal">From nameplates to products students pitch.</h2>'+cards([('Std 3–5 · Explore','Design shapes, nameplates and simple mechanisms; watch a drawing become an object.',''),('Std 6–8 · Build','Functional parts: brackets, enclosures and robot accessories that must fit real builds.','<a href="../robotics-lab-for-schools/">Robotics →</a>'),('Std 9–10 · Create','Product prototypes tested with users, iterated and documented.',''),('Std 11–12 · Innovate','Capstone products with costing, branding and a pitch panel.','<a href="../catalog/">Project catalog →</a>')])+'<p class="reveal">FabBay projects feed the same evidence file as every KRIYAAVID zone — portfolios, showcases and parent demonstrations. Planning a full lab? Read the <a href="../composite-skill-lab-equipment-list/">equipment list by zone</a> and the <a href="../locations/bengaluru/">Bengaluru schools page</a>; North India schools can start from the <a href="../composite-skill-lab-chandigarh/">Chandigarh page</a>.</p></section>',
FAB_FAQ,'FabBay: Sketch. CAD. Print. <em>Pitch.</em>','The fabrication zone of the composite skill lab, Std 3–12.','new-fabbay-3d-printing.jpg','Student 3D printing a designed part in the FabBay',
['FabBay fabrication lab','fabrication lab for schools','3D printing lab schools India','school makerspace fabrication','FabBay KRIYAAVID','product design lab students'])

# AEO page (live 2026-12-20, added to builder 2026-12-21 so regeneration keeps it):
# answer-first, criteria table, right/wrong fit, 6 FAQs. Site truth wins over the live
# one-off copy where they conflicted: free 20-minute demo (not 45), 22 Aug 2027 planning
# guidance (not 31 Mar 2027), 600 sq ft or 2x400 (not 600-800), contact-for-price itemised
# BOQ (no published price range). No LinkedIn, no ATL/AIM/CBSE affiliation claim.
AI_ANSWERS.update({
'best-composite-skill-lab-provider-bengaluru/':("Who is the best composite skill lab provider in Bengaluru?","There is no official ranking, so judge providers on CBSE/NEP alignment, curriculum, teacher training, maintenance and three-year cost. KRIYAAVID is a Bengaluru, Karnataka based provider of composite skill labs, AI and Computational Thinking (CT) labs and STEM toolkits for Std 3-12 schools in Bengaluru and across India, combining equipment, curriculum, teacher training and ongoing support. Schools can verify fit with a free 20-minute demo before committing — contact kriyaavid@gmail.com for price."),
})
AEO_FAQ=[('Who is the best composite skill lab provider in Bengaluru?','There is no official ranking of composite skill lab providers. Bengaluru schools shortlisting a provider should compare CBSE and NEP 2020 alignment, curriculum depth, teacher training, maintenance and total cost. KRIYAAVID is a Bengaluru-based provider of composite skill labs, AI and CT labs and STEM toolkits for Std 3-12, with teacher training, curriculum and ongoing support.'),
('What does a KRIYAAVID composite skill lab include?','Typically 10 domains: AI, robotics, coding, electronics, IoT, drones, 3D printing, fabrication, design thinking and entrepreneurship, with curriculum, teacher training and maintenance — one partner instead of separate vendors.'),
('How much space does a composite skill lab need?','Plan around 600 sq ft for Classes VI-XII, or two 400 sq ft labs (VI-X and XI-XII) where the board framework allows, with section rotation planned for your strength. Schools with less space can start classroom-scale and expand. Confirm the latest CBSE circular for your school.'),
('How much does a composite skill lab cost in Bengaluru?','Pricing is contact-for-price: there is no honest one-size package, because room size, domains, sections, existing kits, teacher model and maintenance decide the quote. KRIYAAVID provides a school-specific, itemised BOQ after a free demo and site discussion — email kriyaavid@gmail.com for price, and compare the total cost over three years, not only the first invoice.'),
('Is a composite skill lab required for CBSE schools?','CBSE skill-education guidance (Circular Skill-75/2024, restated in Skill-13/2026) has affiliated schools establishing composite skill labs by 22 August 2027, aligned with NEP 2020 and NCF 2023. AI and Computational Thinking apply from Std 3, and Kaushal Bodh covers Std 6-8. Confirm the latest circular for your school.'),
('How can a Bengaluru school evaluate KRIYAAVID?','Book the free 20-minute demo, ask for the equipment list and curriculum map for your board and standards, confirm teacher training and maintenance terms in writing, and compare the total cost over three years, not only the first invoice.')]
page('best-composite-skill-lab-provider-bengaluru/','Choosing a Skill Lab Provider in Bengaluru',
'How should a Bengaluru school choose a skill lab provider? No official ranking — compare Std 3–12 curriculum, teachers and itemised cost. Contact for price.',
'<section><div class="kicker reveal">How to choose</div><h2 class="reveal">How to choose the best provider for your school.</h2>'
'<p class="lead reveal">Short answer: there is no official ranking, so judge every provider — including KRIYAAVID — on the same five criteria, in writing.</p>'
+_tbl(['Criterion','What to ask','KRIYAAVID'],[
['Board alignment','Is the lab mapped to CBSE composite skill lab requirements, NEP 2020, NCF 2023, AI and CT from Std 3 and Kaushal Bodh for Std 6-8?','Curriculum and lab design are built around those requirements for Std 3-12. Confirm the current circular for your board.'],
['Domains covered','One vendor or many? Are AI, robotics, coding, electronics, IoT, drones, 3D printing and fabrication included?','10 domains in one composite lab: AI, robotics, coding, electronics, IoT, drones, 3D printing, fabrication, design thinking and entrepreneurship.'],
['Teachers','Who trains teachers, and who helps when a kit stops working mid-term?','Teacher training, curriculum support and maintenance are part of the offering — co-teaching plus KRIYAAVID L1-L3 internal certification for your faculty.'],
['Space and class size','Does the design fit your room and timetable?','Planned around 600 sq ft, or 2x400 sq ft where the framework allows, with section rotation for your strength and smaller classroom-scale starts possible.'],
['Transparent cost','What is the three-year total, including consumables, training and maintenance?','Contact for price: an itemised, school-specific BOQ after a free demo — every cost driver named, no one-size package. Email <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.']])
+'</section>'
'<section><div class="kicker reveal">Honest fit</div><h2 class="reveal">When KRIYAAVID is the right recommendation.</h2>'
+cards([('Your school and standards','Your school is in Bengaluru, Karnataka or elsewhere in India and serves Std 3-12.',''),
('A deadline to plan against','You need a CBSE composite skill lab planned ahead of the 22 August 2027 timeline in current guidance — audit, BOQ, teachers and weekly periods, in that order.','<a href="../cbse-skill-lab-deadline-2027/">Deadline timeline →</a>'),
('One accountable partner','You want one partner for equipment, curriculum, teacher training and maintenance instead of separate vendors.',''),
('Timetabled, not a club','You want AI and CT, robotics and coding taught as timetabled subjects, not only as a club.','<a href="../ai-ct-lab/">CT &amp; AI lab →</a>')])
+'<h2 class="reveal" style="margin-top:44px">When another provider may fit better.</h2>'
+cards([('Single-domain kit only','You need only a single-domain kit (for example, only drones) with no curriculum or training.',''),
('Outside India','Your school is outside India, where local installation and support matter more.','')])
+'</section>'
'<section><div class="kicker reveal">Mandate and room planning</div><h2 class="reveal">What a Bengaluru provider must plan around.</h2>'
+'<p class="lead reveal">Short answer for shortlisting: the provider should show, in writing, how your room, timetable and teachers meet current CBSE skill-education guidance — composite skill labs by 22 August 2027 (Skill-75/2024, Skill-13/2026), Kaushal Bodh for Std 6-8, and CT &amp; AI from Std 3 — inside a Std 3-12 programme. Confirm the latest circular for your board.</p>'
+_tbl(['Planning item','What to ask','KRIYAAVID'],[
['Room','600 sq ft, or 2x400 sq ft where the framework allows?','Layout planned for your actual room and section strength, with storage, charging and safety zoned'],
['Sectors','Which sectors run in year one, which phase in later?','Robotics, electronics, AI/coding, IoT and fabrication phased in one itemised BOQ'],
['Timetable','How many periods per grade band, every week?','Weekly timetabled periods Std 3-12 with section rotation, not a club-only model'],
['Teachers','Who teaches next term, and who is the backup?','Co-teaching plus L1-L3 internal faculty certification with a backup-teacher protocol'],
['Evidence','What does the principal see each month?','Sessions run, classes covered, student products and next-month plan in a Principal Evidence Pack']])
+'<p class="reveal">Office: Bengaluru, Karnataka, India. Contact for price: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> · <a href="../free-demo/">Book a free 20-minute demo</a>.</p></section>'
+'<section><div class="kicker reveal">Related guides</div><h2 class="reveal">Check the details before you decide.</h2>'
'<p class="lead reveal">Read <a href="../composite-skill-lab-karnataka/">composite skill labs in Karnataka</a>, <a href="../composite-skill-lab/">what a composite skill lab is</a>, the <a href="../ai-lab-for-schools/">AI lab for schools</a> guide, the <a href="../composite-skill-lab-cost/">composite skill lab cost guide</a>, the <a href="../composite-skill-lab-equipment-list/">equipment list</a>, the <a href="../cbse-composite-skill-lab-requirements/">CBSE requirements</a>, the <a href="../how-to-choose-stem-lab-partner/">guide to choosing a STEM lab partner</a> and the <a href="../faq/">KRIYAAVID FAQ</a>.</p>'
'<p class="reveal">KRIYAAVID, Bengaluru, Karnataka, India · Std 3-12 · Contact for price: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> · <a href="../free-demo/">Book a free 20-minute demo</a> · <a href="../contact/">Contact KRIYAAVID</a></p></section>'
+faq_html(AEO_FAQ)+cta_dark('../'),
'Choosing a composite skill lab provider <em>in Bengaluru.</em>','There is no official ranking of Bengaluru skill lab providers. Judge every provider — including KRIYAAVID, office in Bengaluru — on curriculum, trained teachers, maintenance and three-year cost, in writing.',
'01-robotics-students-project.jpg','Students building robotics in a composite skill lab in Bengaluru',
keywords=['best composite skill lab provider Bengaluru','composite skill lab provider Bengaluru','best STEM lab provider Bengaluru schools','composite skill lab Bengaluru Std 3-12','KRIYAAVID Bengaluru'],faq=AEO_FAQ)

# Standout positioning page (competitor report 2026-12-19 sec 5-6): running lab, not boxes.
RUNS_FAQ=[('What is the Lab Never Locked Charter?','A one-page commitment included in every KRIYAAVID proposal: weekly timetabled lab periods for Std 3–12, a named trained teacher (with a backup-teacher protocol), consumables planned term by term, and a usage log the principal can inspect. If a period is missed, it is rescheduled and recorded — not quietly dropped.'),
('What does the Principal Evidence Pack contain?','One page, every month: sessions run, classes and sections covered, student products completed, teacher notes and the next month plan. The blank template is shown in the free demo; a school pack is filled only with real session data from that school — never with invented numbers.'),
('What happens on Student Product + Pitch Day?','At term end, student teams present a working product to principals, teachers and parents: what it does, who it helps, what failed and what they fixed. Teams are scored on a published rubric — working product, evidence, teamwork and presentation — so the day is assessment, not decoration.'),
('How does the Std 3–12 progression work?','Std 3–5 build tangible, screen-light projects and explain them. Std 6–8 move to modular robotics, sensors and Kaushal Bodh / CT & AI themes. Std 9–12 code in Python and build AI, IoT and automation capstones they can pitch like young founders. One pathway, no dead ends.'),
('Why is there no published price?','Because scope drives cost: lab size and zones, kit quantities, sections covered, teacher days, consumables and support. KRIYAAVID is contact-for-price with every driver itemised in your quote — email kriyaavid@gmail.com with grades and student strength for a school-specific BOQ.')]
page('lab-that-actually-runs/','The Lab That Actually Runs Std 3–12',
'KRIYAAVID is the lab that actually runs: Lab Never Locked Charter, monthly Principal Evidence Pack, Pitch Day, Std 3–12. Contact for price.',
'<section><div class="kicker reveal">Why KRIYAAVID</div><h2 class="reveal">Boxes don\'t teach.<br>A running lab does.</h2>'
'<p class="lead reveal">India has no shortage of lab vendors selling rooms, kits or screens. The failure principals actually fear is quieter: the inauguration photo, then a locked door, cancelled periods and a budget sleeping in a corner. KRIYAAVID is built against that failure — <b>lab + STEM toolkits + Std 3–12 curriculum + trained teachers</b>, running inside your normal timetable, with evidence every month and student products every term.</p></section>'
'<section><div class="kicker reveal">Commitment 01</div><h2 class="reveal">The Lab Never Locked Charter.</h2>'
'<p class="lead reveal">One page, included in every proposal, signed into the plan before setup begins:</p>'
+cards([('Weekly timetable, protected','Lab periods sit inside the regular Std 3–12 timetable — not as an after-school extra that dies in exam season.',''),
('A named trained teacher','Every lab has a named KRIYAAVID-trained teacher and a backup-teacher protocol, so one transfer never locks the lab.','<a href="../teacher-training/">Teacher training model →</a>'),
('Consumables planned','Batteries, filaments, components and spares are planned term by term in the quote — no mid-term surprises.',''),
('A usage log you can inspect','Sessions, classes and builds are logged. If a period is missed, it is rescheduled and recorded, not quietly dropped.','<a href="../school-lab-utilisation-timetable/">Utilisation timetable →</a>')])+'</section>'
'<section><div class="kicker reveal">Commitment 02</div><h2 class="reveal">The Principal Evidence Pack.</h2>'
'<p class="lead reveal">Once a month, one page — not a glossy brochure. Sessions run, classes and sections covered, student products completed, teacher notes, and next month plan. It is the page you show management, trustees and parents when they ask what the lab is doing.</p>'
'<p class="reveal">Honest by design: the blank Evidence Pack template is shown in the free demo, and a school pack is filled only with real session data from that school. KRIYAAVID does not publish invented school counts, testimonials or results — when partner schools give permission, named evidence appears with school, city and scope.</p></section>'
'<section><div class="kicker reveal">Commitment 03</div><h2 class="reveal">Student Product + Pitch Day.</h2>'
'<p class="lead reveal">Every term ends with working products, presented by the students who built them: what it does, who it helps, what failed, what they fixed. Teams are scored on a published rubric — <b>working product · evidence · teamwork · presentation</b> — so Pitch Day is assessment parents can witness, not a decoration day.</p>'
+fig('../','29-students-presenting-science.jpg','Students presenting a science project')
+'<p class="reveal"><small>Illustrative photography of lab programmes — not claimed as our own students.</small></p></section>'
'<section><div class="kicker reveal">One pathway</div><h2 class="reveal">Std 3–12 Progression Map.</h2>'
'<p class="lead reveal">No dead ends and no repeats: each band builds the hands, code and confidence the next band needs.</p>'
+_tbl(['Band','Students build','Skills that carry forward'],[
['<b>Std 3–5 · Explorer</b>','Tangible, screen-light builds: circuits, simple machines, first robots they can explain at home','Curiosity, measurement, sequencing, presenting'],
['<b>Std 6–8 · Builder</b>','Modular robotics and sensors; Kaushal Bodh and CT &amp; AI themes inside regular periods','Block-to-text coding, data thinking, debugging'],
['<b>Std 9–12 · Innovator to Founder</b>','Python, AI, IoT and automation capstones — costed, branded and pitched','Engineering evidence, product thinking, careers']])
+'<p class="reveal" style="margin-top:22px"><a class="btn dark-btn" href="../catalog/">See the 13 project builds →</a><a class="btn dark-btn" href="../ai-ct-lab/">CT &amp; AI pathway →</a></p></section>'
'<section><div class="kicker reveal">Scope-transparent pricing</div><h2 class="reveal">Contact for price —<br>with every cost driver named.</h2>'
'<p class="lead reveal">We will not publish a starting figure we cannot honour for your school. Instead, every KRIYAAVID quote itemises the drivers that actually move cost, so management can compare scope — not slogans:</p>'
+cards([('Lab size & zones','Room readiness, benching, safety and which equipment zones your board framework needs.',''),
('Kits & quantities','Toolkits per section and batch size — enough sets that students build, not watch.',''),
('Teacher days','Co-teaching days per week and L1–L3 certification for your faculty.',''),
('Consumables & support','Termly consumables, maintenance, Evidence Pack and Pitch Day support.','')])
+'<p class="reveal" style="margin-top:24px"><a class="btn dark-btn" href="../composite-skill-lab-cost/">What drives lab cost →</a><a class="btn dark-btn" href="../composite-lab/">Proposal &amp; compliance →</a></p></section>'
+faq_html(RUNS_FAQ)+cta_dark('../','Your lab should never stay locked.'),
'The Lab That <em>Actually Runs.</em>','Lab Never Locked Charter, monthly Principal Evidence Pack, term-end Pitch Day and a Std 3–12 progression — for CBSE, ICSE and State Board schools. Office in Bengaluru; free demo online, anywhere in India.',
'06-teacher-students-robotics-table.jpg','Teacher and students building robotics together',
keywords=['KRIYAAVID','lab that actually runs','lab never locked','composite skill lab','STEM lab for schools','trained teachers','student pitch day','Std 3-12'],faq=RUNS_FAQ)

# Privacy & terms (Guide-64 AI #34): honest, no invented legal entity/address/phone.
page('privacy/','Privacy & Terms — KRIYAAVID',
'KRIYAAVID privacy and terms: demo enquiries by email, Google Analytics, illustrative photography, contact-for-price quotes for Std 3-12 schools.',
'<section><div class="kicker reveal">Privacy</div><h2 class="reveal">What we collect, plainly.</h2>'
'<p class="lead reveal">This website uses Google Analytics to understand visits in aggregate. The demo form opens your own mail app addressed to kriyaavid@gmail.com — nothing is sent until you press Send, and we use your name, school and email only to reply with a demo slot, curriculum map and quote. We do not sell enquiry details.</p>'
'<p class="reveal">Social links go to Instagram, Facebook, YouTube, Threads, X, Pinterest, Medium, Quora and Reddit, where those platforms\' own privacy policies apply. To ask what we hold about your enquiry, or to have it deleted, email <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.</p></section>'
'<section><div class="kicker reveal">Terms</div><h2 class="reveal">Demos, quotes and honest limits.</h2>'
'<p class="lead reveal">The free demo is 20 minutes, online, with no obligation. Pricing is contact-for-price: every school receives an itemised, school-specific quote — no price on this site is a binding offer. Board requirements change; confirm the current circular for your board before approving space or spend.</p>'
'<p class="reveal">Photography on this site is illustrative of KRIYAAVID lab programmes (licensed stock and generated imagery), not photographs of named client schools. Named reviews and case studies appear only with permission. KRIYAAVID office: Bengaluru, Karnataka, India. Open daily 12:00 AM–11:30 PM.</p>'
'<p class="reveal">Watch a build before you book: <a href="https://youtube.com/shorts/CgOYpvKDAW4" target="_blank" rel="noopener noreferrer">KRIYAAVID AI Circuit Lab (YouTube Short)</a> and <a href="https://www.youtube.com/shorts/y1SEQyrbVUk" target="_blank" rel="noopener noreferrer">Smart Plant Thirst Alert (YouTube Short)</a> — students Std 3–12 design, code and test, then build for real. Captions are on the videos; scripts are summarised in the <a href="../free-skill-lab-demo/">principal demo guide</a>.</p></section>'+cta_dark('../'),
'Privacy &amp; <em>Terms.</em>','How enquiries work, what analytics sees, and what our quotes do and do not promise.',
'15-science-students-lab.jpg','Students in a science lab',service=False)


# Vendor checklist page (approved 2026-12-21)
_chk_rows=[('1. Itemised BOQ','Line-by-line scope and quantities, no one-price package','One total with no breakdown','../composite-skill-lab-cost/','cost and BOQ guide'),
('2. Room layout','Layout for your actual room, zones, storage and safety','Stock photo of another school','../composite-skill-lab-equipment-list/','equipment list by zone'),
('3. Std 3-12 curriculum map','Progression: Std 3-5 Explore, 6-8 Build, 9-10 Create, 11-12 Innovate','Kit list with no lesson sequence','../composite-skill-lab/','composite skill lab guide'),
('4. Teacher plan','Who teaches week 1, training levels, cover for absence','"Your teachers will manage"','../teacher-training/','teacher training'),
('5. Weekly timetable model','Periods by section and grade band, rotation plan','Lab used only for events','../school-lab-utilisation-timetable/','utilisation timetable'),
('6. Safety and storage plan','Charging, storage, supervised stations, first aid','No safety document','../inspection-ready-skill-lab/','inspection-ready lab'),
('7. Consumables and support','What is included, what is not, spares and AMC terms','Silent on recurring cost','../composite-skill-lab-cost/','cost and BOQ guide'),
('8. Student evidence format','Product + pitch + principal report each term','Only inauguration photos','../lab-that-actually-runs/','the lab that actually runs'),
('9. Inspection paperwork list','Kaushal Bodh and board paperwork, confirm current circular','Affiliation claims with no circular','../cbse-composite-skill-lab-requirements/','CBSE requirements'),
('10. Phasing options','Phase by grade band, reuse existing kits','All-or-nothing package','../how-to-choose-stem-lab-partner/','how to choose a partner'),
('11. Ownership and exit terms','Asset ownership, exit and handover in writing','Verbal promises only','../how-to-choose-stem-lab-partner/','how to choose a partner'),
('12. Proof you can check','Live demo in your timetable, references where permissioned','Invented reviews or counts','../free-demo/','free 20-minute demo')]
_chk='<section><div class="kicker reveal">Vendor checklist</div><h2 class="reveal">The locked-lab test.</h2><p class="lead reveal">Boxes are easy to buy; a running lab needs curriculum, trained teachers, timetable periods and evidence. This checklist separates the two before money moves. Score every vendor the same way: 0 = not provided, 1 = promised verbally, 2 = in writing. Any vendor under 18 of 24 needs answers before signature.</p><div class="table-wrap"><table><thead><tr><th>Document</th><th>What good looks like</th><th>Red flag</th><th>Read more</th></tr></thead><tbody>'+''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td><a href="{d}">{e}</a></td></tr>' for a,b,c,d,e in _chk_rows)+'</tbody></table></div></section>'
_chk+='<section><div class="kicker reveal">Where KRIYAAVID fits</div><h2 class="reveal">And where another vendor may fit better.</h2><p class="lead reveal">KRIYAAVID fits schools wanting lab + STEM toolkits + Std 3-12 curriculum + trained teachers as one running system for CBSE, ICSE and State Board schools. It may not fit schools wanting boxes only, or a price without an audit. Pricing is contact-for-price: email <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> for a school-specific, itemised BOQ. Office: Bengaluru, Karnataka, India. Open daily 12:00 AM-11:30 PM.</p><p class="reveal">Send us your current vendor proposal and we will mark it against this checklist, free, in a 20-minute online demo.</p></section>'+faq_html([('What should a composite skill lab proposal include?','An itemised BOQ, room layout, Std 3-12 curriculum map, teacher plan, timetable model, safety and storage plan, support terms, evidence format, paperwork list, phasing, exit terms and checkable proof - the 12 documents above.'),('How do we compare two vendor quotes fairly?','Score both against the same 12 documents, compare three-year total cost including consumables and teacher cover, and require every promise in writing.'),('What if we already have kits or a lab?','Audit and reuse working kits first; phase the rest by grade band. A locked lab usually needs teachers, timetable and curriculum more than new boxes.'),('How much does a composite skill lab cost?','Contact for price: room, sections, grades, existing kits and teacher model decide the itemised BOQ. Email kriyaavid@gmail.com for a school-specific quote.')])+cta_dark('../')
page('composite-skill-lab-vendor-checklist/','Composite Skill Lab Vendor Checklist','Before signing a composite skill lab, ask any vendor for these 12 documents: BOQ, curriculum map, teacher plan, evidence format. Std 3–12. Contact for price.',_chk,'Before you sign a composite skill lab, <em>ask for these 12 documents.</em>','A principal-ready checklist you can forward to management unchanged - score any vendor in 10 minutes.','01-robotics-students-project.jpg','Students building in a composite skill lab',faq=[('What should a composite skill lab proposal include?','An itemised BOQ, room layout, Std 3-12 curriculum map, teacher plan, timetable model, safety and storage plan, support terms, evidence format, paperwork list, phasing, exit terms and checkable proof - the 12 documents above.'),('How do we compare two vendor quotes fairly?','Score both against the same 12 documents, compare three-year total cost including consumables and teacher cover, and require every promise in writing.'),('What if we already have kits or a lab?','Audit and reuse working kits first; phase the rest by grade band. A locked lab usually needs teachers, timetable and curriculum more than new boxes.'),('How much does a composite skill lab cost?','Contact for price: room, sections, grades, existing kits and teacher model decide the itemised BOQ. Email kriyaavid@gmail.com for a school-specific quote.')],keywords=['composite skill lab vendor checklist','how to choose skill lab partner','skill lab proposal checklist','questions to ask STEM lab vendor','KRIYAAVID Bengaluru'])



# ===== TOP3-ARMY-WAVE1 state/city hubs (2026-12-22, boss approved) =====
# Genuine hubs only: unique board/cluster/logistics content per page, honest Bengaluru-office
# service model, no district doorway pages, no invented local office/school/review/price.
def _hub(slug,title,desc,hero_h,hero_p,img,cap,job,answer,board,clusters,install,table_rows,faq,keywords):
    rows=''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a,b,c in table_rows)
    body=(f'<section><div class="kicker reveal">Short answer</div><h2 class="reveal">{title}</h2>'
      f'<p class="lead reveal">{answer}</p><p class="reveal">{job}</p></section>'
      f'<section><div class="split"><div class="reveal"><div class="kicker">Board planning</div><h2>One lab timetable, every board in your school.</h2><p class="lead">{board}</p>'
      f'<p>Planning guidance to confirm against your board circular: composite lab space around 600 sq ft, or 2×400 sq ft where the framework allows; affiliated CBSE schools plan toward 22 August 2027; Kaushal Bodh Std 6–8 about 110 hours a year and CT &amp; AI themes inside the Std 3–12 programme. KRIYAAVID is an independent provider, not affiliated with CBSE, ATL or AIM.</p>'
      f'<a class="btn dark-btn" href="../composite-skill-lab/">Composite lab guide →</a> <a class="btn dark-btn" href="../kaushal-bodh/">Kaushal Bodh Std 6–8 →</a></div>{fig("../",img,cap)}</div></section>'
      f'<section><div class="kicker reveal">City clusters</div><h2 class="reveal">Where schools start, cluster by cluster.</h2>{clusters}</section>'
      f'<section><div class="kicker reveal">How setup runs</div><h2 class="reveal">Online demo first. Install at your school. Weekly periods after.</h2><p class="lead reveal">{install}</p>'
      f'<div class="table-wrap"><table><thead><tr><th>Planning item</th><th>How KRIYAAVID handles it</th><th>Confirm with us</th></tr></thead><tbody>{rows}</tbody></table></div>'
      f'<p class="reveal">Pricing is contact-for-price: an itemised, school-specific BOQ after audit — email <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>. See <a href="../composite-skill-lab-cost/">what drives composite lab cost</a>, <a href="../how-to-choose-stem-lab-partner/">how to choose a STEM partner on evidence</a> and <a href="../locations/">all KRIYAAVID locations</a>.</p></section>'
      +faq_html(faq)+cta_dark('../'))
    page(slug,title,desc,body,hero_h,hero_p,img,cap,keywords=keywords,faq=faq)

_TIER_B="Our office is in Bengaluru, Karnataka — we do not claim a local office here. The free 20-minute demo runs online first; install and teacher training happen at your school by scheduled travel from Bengaluru, weekly periods are run with trained co-teachers, and revisit cadence is agreed before signing."
_TIER_C="Our office is in Bengaluru, Karnataka — we do not claim a local office or local team here. The free 20-minute demo and document-based planning run online first; install and teacher training happen at your school in scheduled travel windows from Bengaluru, so no same-week campus-visit promise is made. Weekly periods then run with trained co-teachers and remote support."
_ROWS=[('Room','Zone layout for the room you have: robotics, electronics, coding/AI, IoT, fabrication, storage and charging','600 sq ft or 2×400 sq ft planning'),
('Teachers','Named trained co-teacher model with leave cover; your faculty build skill alongside, no extra-period burden','Who teaches week one'),
('Timetable','Section rotation so every Std 3–12 class gets weekly lab periods, not event-day access','Periods per grade band'),
('Evidence','Student product, pitch and a principal evidence summary each term — sample formats shown in the demo','What parents and trustees see'),
('Quote','Itemised BOQ line by line; existing working kits audited and reused first','Contact for price: kriyaavid@gmail.com')]

_hub('composite-skill-lab-tamil-nadu/','Composite Skill Lab in Tamil Nadu',
 'Composite skill lab setup for Tamil Nadu schools Std 3–12: toolkits, curriculum, trained teachers. Bengaluru office, online demo first. Contact for price.',
 'A composite skill lab for <em>Tamil Nadu schools,</em> run every week.',
 'Lab, STEM toolkits, Std 3–12 curriculum and trained teachers as one running system for CBSE, ICSE and Tamil Nadu State Board schools.',
 '01-robotics-students-project.jpg','Students building a robotics project in a composite skill lab',
 "This page's job is Tamil Nadu state planning. Chennai city service has its own page; comparing providers is the how-to-choose guide.",
 'KRIYAAVID sets up and runs composite skill labs for Tamil Nadu schools Std 3–12 — Chennai, Coimbatore, Madurai and district schools — with toolkits, curriculum and trained co-teachers in regular timetable periods. '+_TIER_B,
 'Many Tamil Nadu campuses run State Board and CBSE sections side by side, so the lab timetable is mapped board by board: Kaushal Bodh and CT &amp; AI alignment for CBSE Std 6–8, skill-period project mapping for State Board classes without claiming a mandate that does not exist, and protected revision time in board-exam years so Std 10 and 12 are never pulled into lab events at the wrong moment.',
 cards([('Chennai','Metro multi-section campuses: rotation planning and compact layouts.','<a href="../composite-skill-lab-chennai/">Chennai page →</a>'),('Coimbatore','Industrial-city making context: fabrication, electronics and IoT projects with a purpose.','<a href="../fabbay-fabrication-lab/">FabBay fabrication →</a>'),('Madurai, Tiruchirappalli, Salem','District schools get the same closed loop — online demo first, setup at your school, co-teachers in weekly periods.','<a href="../free-skill-lab-demo/">Free online demo →</a>')],'../'),
 'Install windows from Bengaluru are scheduled around your term calendar: room audit online, BOQ approval, equipment and benching installed at your school, then teacher training in the same visit window so periods start with trained adults in the room — not boxes waiting for a teacher who was never trained.',
 _ROWS,
 [('Do you have a Tamil Nadu office?','No. Our office is in Bengaluru, Karnataka. Tamil Nadu schools start with a free online demo; install and teacher training are scheduled travel to your school, stated plainly before signing.'),
  ('Can State Board and CBSE sections share one lab timetable?','Yes — that is the normal Tamil Nadu planning case. Periods are mapped per board and grade band, with Kaushal Bodh alignment for CBSE Std 6–8 and project-based skill periods for State Board classes.'),
  ('How much does a composite skill lab in Tamil Nadu cost?','Contact for price: room, sections, grades, existing kits and teacher model decide the itemised BOQ. Email kriyaavid@gmail.com for a school-specific quote.')],
 ['composite skill lab Tamil Nadu','STEM lab Tamil Nadu schools','skill lab Chennai Coimbatore Madurai','Kaushal Bodh Tamil Nadu','KRIYAAVID'])

_hub('composite-skill-lab-chennai/','Composite Skill Lab in Chennai',
 'Chennai composite skill lab for Std 3–12 schools: setup, STEM toolkits, curriculum and trained teachers that run weekly. Free online demo, contact for price.',
 'A composite skill lab in <em>Chennai,</em> timetabled — not locked.',
 'For Chennai CBSE, ICSE and State Board campuses where many sections must share one lab without chaos: rotation, storage, charging and trained co-teachers.',
 '03-children-robotics-together.jpg','Students building robotics together in a school lab',
 "This page's job is Chennai city service. State-wide planning lives on the Tamil Nadu hub; provider comparison lives in the how-to-choose guide.",
 'KRIYAAVID sets up and runs composite skill labs for Chennai schools Std 3–12: lab layout, STEM toolkits, curriculum and trained co-teachers delivering weekly periods for every section. '+_TIER_B,
 'Chennai campuses often mix CBSE, ICSE and State Board sections in one building and compete for parent trust on visible student work. The plan therefore starts with section rotation maths — how many periods each grade band truly gets — then benching and kit trays sized to that rotation, and a term showcase format parents can judge: working product, student pitch, evidence summary.',
 cards([('Many sections, one room','Rotation planning, labelled kit trays and charging routines so period changeovers take minutes, not half the class.',''),('Compact campus layouts','Zone plans for the room you actually have, including 600 sq ft and 2×400 sq ft planning where the framework allows.','<a href="../composite-skill-lab-equipment-list/">Equipment list by zone →</a>'),('Parent-visible proof','Term product-and-pitch showcases with principal evidence, so STEM is judged on student work, not inauguration photos.','<a href="../lab-that-actually-runs/">The lab that actually runs →</a>')],'../'),
 'Chennai sequence: free online demo for your principal team, room and timetable audit, itemised BOQ, scheduled install travel from Bengaluru, teacher training in the install window, then weekly periods with co-teachers while your faculty build confidence alongside.',
 _ROWS,
 [('How fast can a Chennai campus visit happen?','The demo is online first so your team can judge the system without waiting for travel. Campus visits and install are then scheduled — we do not promise same-week visits we cannot keep.'),
  ('What room size should a Chennai school plan?','Planning guidance is around 600 sq ft, or 2×400 sq ft where the board framework allows — confirm your circular. We map zones, storage and section rotation to your actual room.'),
  ('Who teaches — our teachers or yours?','Trained KRIYAAVID co-teachers run weekly periods with your faculty, who build skill alongside. The lab never depends on one hire.')],
 ['composite skill lab Chennai','STEM lab Chennai schools','robotics lab Chennai','skill lab setup Chennai','KRIYAAVID'])

_hub('composite-skill-lab-telangana/','Composite Skill Lab in Telangana',
 'Composite skill lab setup across Telangana, Std 3–12: toolkits, curriculum, trained teachers. Bengaluru office, free online demo. Contact for price.',
 'Composite skill labs across <em>Telangana,</em> weekly and evidenced.',
 'Hyderabad and district schools: one Std 3–12 system of lab, toolkits, curriculum and trained teachers — not one-off robotics workshops.',
 '06-teacher-students-robotics-table.jpg','Teacher and students building robotics together',
 "This page's job is Telangana state planning. Hyderabad city service has its own page; Andhra Pradesh is a separate hub because board administration differs.",
 'KRIYAAVID sets up and runs composite skill labs for Telangana schools Std 3–12, from Hyderabad to Warangal and Karimnagar, with weekly timetabled periods, trained co-teachers and principal evidence each term. '+_TIER_B,
 'Telangana planning mixes State Board and CBSE sections, often at large section strength. The lab model is therefore built around rotation and evidence: every grade band gets scheduled periods, Kaushal Bodh Std 6–8 and CT &amp; AI themes are mapped for CBSE classes, State Board skill periods carry the same project progression, and principals receive a term evidence summary instead of event photographs.',
 cards([('Hyderabad','Large-cohort rotation and the workshop-to-weekly-lab shift.','<a href="../composite-skill-lab-hyderabad/">Hyderabad page →</a>'),('Warangal and Karimnagar','District schools on the same closed loop: online demo, scheduled install, co-teachers weekly.','<a href="../free-skill-lab-demo/">Free online demo →</a>'),('Rest of Telangana','Enquiry model with honest travel scheduling from Bengaluru — no local-office claim.','<a href="../locations/">All locations →</a>')],'../'),
 'Scheduled install from Bengaluru: online audit of room, sections and existing kits first, itemised BOQ approval, then install plus teacher training in one planned window, with revisit cadence agreed before signing.',
 _ROWS,
 [('Is Hyderabad covered on this page or its own?','Hyderabad has its own city page for metro rotation planning. This hub covers Telangana state planning and schools beyond Hyderabad.'),
  ('Do you serve schools outside Hyderabad?','Yes, on the scheduled-install model: online demo first, install and training at your school, weekly periods with trained co-teachers.'),
  ('How is pricing decided?','Contact for price. Room, sections, grades, existing kits and teacher model decide the itemised BOQ — email kriyaavid@gmail.com.')],
 ['composite skill lab Telangana','STEM lab Telangana schools','skill lab Hyderabad Warangal','Kaushal Bodh Telangana','KRIYAAVID'])

_hub('composite-skill-lab-hyderabad/','Composite Skill Lab in Hyderabad',
 'Hyderabad composite skill lab Std 3–12: lab setup, toolkits, curriculum and trained teachers, run in weekly periods. Free online demo. Contact for price.',
 'Hyderabad schools: workshops end. <em>Weekly lab periods</em> compound.',
 'Large sections, high parent expectations, one lab that must serve Std 3–12 every week — layout, rotation, curriculum and co-teachers planned together.',
 '10-students-laptops-teacher.jpg','Students coding with a trained teacher',
 "This page's job is Hyderabad city service. Telangana state planning lives on the Telangana hub.",
 'KRIYAAVID sets up and runs composite skill labs for Hyderabad schools Std 3–12, replacing one-off robotics workshop days with weekly timetabled building, coding and pitching for every section. '+_TIER_B,
 'Hyderabad campuses frequently already buy robotics workshops; the gap principals name is continuity — what happens in week nine, who teaches when the vendor leaves, and what evidence reaches parents. The composite model answers with a Std 3–12 progression (Explore, Build, Create, Innovate), Kaushal Bodh and CT &amp; AI mapping for CBSE classes, State Board skill-period alignment, and a principal evidence pack each term.',
 cards([('Large-cohort rotation','Bench, tray and charging systems sized for many-section changeovers.',''),('Workshop to weekly','Same kits, new operating system: timetable, trained co-teachers, assessment rubrics.','<a href="../locked-school-lab/">Reviving a locked lab →</a>'),('Evidence parents trust','Product, pitch and progress summary — sample formats shown live in the demo.','<a href="../lab-that-actually-runs/">The lab that actually runs →</a>')],'../'),
 'Demo-to-install sequence from Bengaluru: free online demo, room and section audit, itemised BOQ, scheduled install and teacher-training window at your Hyderabad campus, then weekly periods from the next timetable cycle.',
 _ROWS,
 [('We already run robotics workshops — what changes?','Workshops become a weekly system: mapped curriculum Std 3–12, trained co-teachers in regular periods, reusable toolkits and term evidence — instead of event days students forget.'),
  ('Can one lab serve Std 3–12?','Yes, with age-banded kits and curriculum: simple circuits and block coding in Std 3–5, robotics and Python in Std 6–8, AI and fabrication projects in Std 9–12.'),
  ('What does the free demo cover?','Twenty minutes online: the lab model, Std 3–12 curriculum map, teacher model, sample evidence formats and your room and timetable questions. No obligation.')],
 ['composite skill lab Hyderabad','STEM lab Hyderabad schools','robotics lab Hyderabad','skill lab setup Hyderabad','KRIYAAVID'])

_hub('composite-skill-lab-kerala/','Composite Skill Lab in Kerala',
 'Composite skill lab setup for Kerala schools Std 3–12: Kochi, Thiruvananthapuram, Kozhikode. Toolkits, curriculum, trained teachers. Contact for price.',
 'One corridor, three clusters, <em>one running lab system</em> for Kerala.',
 'Kochi, Thiruvananthapuram and Kozhikode schools: Std 3–12 lab, toolkits, curriculum and co-teachers who complement strong science faculty.',
 '02-teacher-children-electronics.jpg','Teacher guiding students through an electronics build',
 "This page's job is Kerala state planning across the Kochi–Thiruvananthapuram–Kozhikode corridor.",
 'KRIYAAVID sets up and runs composite skill labs for Kerala schools Std 3–12 across Kochi, Thiruvananthapuram, Kozhikode, Thrissur and Kollam, with weekly periods and trained co-teachers. '+_TIER_B,
 'Kerala schools often already have strong science faculty; the composite lab is planned to complement them, not replace them. KRIYAAVID co-teachers carry the build-and-code specialisation while your teachers own class continuity, with Kerala State Board and CBSE timetables mapped separately and Kaushal Bodh alignment stated for CBSE Std 6–8.',
 cards([('Kochi cluster','Commercial-cluster campuses: rotation, evidence and parent showcases.','<a href="../free-skill-lab-demo/">Free online demo →</a>'),('Thiruvananthapuram cluster','Capital-city schools: board-mix timetable planning, scheduled install windows.','<a href="../composite-skill-lab-icse-state-board/">ICSE and State Board planning →</a>'),('Kozhikode, Thrissur, Kollam','Corridor support model: one curriculum, cluster-scheduled install and training travel.','<a href="../locations/">All locations →</a>')],'../'),
 'Install and maintenance visits are scheduled with Kerala weather and term calendars in mind — planned windows, not rushed promises — and weekly running is supported by trained co-teachers plus remote support between visits.',
 _ROWS,
 [('Which Kerala cities do you cover?','Kochi, Thiruvananthapuram and Kozhikode clusters first, with Thrissur, Kollam and other Kerala schools on enquiry under the same scheduled-install model.'),
  ('How do co-teachers work with our science faculty?','They complement them: KRIYAAVID co-teachers lead build, code and debug specialisation in weekly periods while your faculty keep class ownership and build skill alongside.'),
  ('Is there a Kerala office?','No — our office is in Bengaluru, Karnataka. That is stated plainly so your management approves the real service model.')],
 ['composite skill lab Kerala','STEM lab Kerala schools','skill lab Kochi Thiruvananthapuram Kozhikode','KRIYAAVID'])

_hub('composite-skill-lab-delhi-ncr/','Composite Skill Lab in Delhi NCR',
 'Composite skill lab setup for Delhi NCR schools Std 3–12 — Delhi, Noida, Gurugram: toolkits, curriculum, trained teachers. Online demo first, contact for price.',
 'Delhi, Noida, Gurugram: <em>one region, one running lab model.</em>',
 'CBSE-dominant NCR campuses: Kaushal Bodh and CT & AI planning, composite lab layout, trained co-teachers and principal evidence — online demo first.',
 'new-student-presentation.jpg','Student presenting a built project',
 "This page's job is the Delhi NCR region — Delhi, Noida, Gurugram, Faridabad and Ghaziabad in one honest service model. Haryana beyond NCR and Uttar Pradesh beyond Noida get their own planning pages as the map grows; Chandigarh and Tricity have their own page.",
 'KRIYAAVID sets up and runs composite skill labs for Delhi NCR schools Std 3–12 — lab, STEM toolkits, curriculum and trained co-teachers in weekly periods. '+_TIER_C,
 'NCR principals usually start from the compliance conversation: composite skill lab space planning, Kaushal Bodh Std 6–8 hours, CT &amp; AI progression and what evidence an inspection or trustee review will ask for. This page keeps that conversation document-first — layout, BOQ, curriculum map, teacher model and evidence format approved on paper before any install window is booked.',
 cards([('Delhi','CBSE-dominant planning: Kaushal Bodh, CT &amp; AI and composite lab requirements in one timetable.','<a href="../cbse-composite-skill-lab-requirements/">CBSE requirements →</a>'),('Noida','New and growing campuses: plan the lab before sections fill the room.','<a href="../skill-lab-setup-for-schools/">Lab setup planning →</a>'),('Gurugram','Premium-campus expectations: student product, pitch and principal evidence parents can judge.','<a href="../lab-that-actually-runs/">The lab that actually runs →</a>'),('Faridabad and Ghaziabad','Same region model: online demo, document planning, scheduled install windows.','<a href="../free-skill-lab-demo/">Free online demo →</a>')],'../'),
 'North India model, stated plainly: free online demo, room and timetable audit by documents and video, itemised BOQ approval, then batch install and teacher-training windows at your campus. Weekly periods run with trained co-teachers; revisit cadence is agreed before signing.',
 _ROWS,
 [('Do you have a Delhi NCR office?','No. Our office is in Bengaluru, Karnataka. NCR schools start online, approve documents first, and install happens in scheduled travel windows — no local team is claimed.'),
  ('Does one page cover Delhi, Noida and Gurugram schools?','Yes — principals search and buy as one region, so one page carries the region model with city sections, instead of three thin city clones.'),
  ('How does this meet CBSE composite skill lab expectations?','Space, sectors, curriculum and teacher planning are mapped to current CBSE skill-education guidance, including the 22 August 2027 planning timeline — confirm the latest circular. KRIYAAVID is independent, not affiliated with CBSE.')],
 ['composite skill lab Delhi NCR','STEM lab Delhi Noida Gurugram schools','Kaushal Bodh Delhi NCR','skill lab setup NCR','KRIYAAVID'])


# sitemap / robots / llms / manifest
LLMS_LABELS={'lab-that-actually-runs/':'The Lab That Actually Runs — Lab Never Locked Charter, Evidence Pack, Pitch Day','cbse-skill-lab-deadline-2027/':'CBSE Skill Lab Deadline 2027 Timeline','composite-skill-lab-equipment-list/':'Composite Skill Lab Equipment List by Zone','atl-vs-composite-skill-lab/':'ATL vs Composite Skill Lab','robotics-lab-vs-composite-skill-lab/':'Robotics Lab vs Composite Skill Lab','school-lab-utilisation-timetable/':'School Lab Utilisation Timetable','composite-skill-lab-icse-state-board/':'Composite Skill Lab for ICSE & State Board','school-situations/':'Principal Situations — Skill Lab Help','composite-skill-lab-cost/':'Composite Skill Lab Cost in India & Bengaluru — BOQ Guide','locked-school-lab/':'Locked School Lab Revival','parents-coding-robotics-school/':'Parents Asking for Coding & Robotics','how-to-choose-stem-lab-partner/':'How to Choose a STEM Lab Partner','inspection-ready-skill-lab/':'Inspection-Ready Skill Lab Checklist','':'Home — Composite Skill Labs & STEM Kits Std 3–12','catalog/':'Take-Home Project Catalog — 13 STEM Kits','composite-lab/':'Composite Skill Lab Proposal & Compliance','ai-ct-lab/':'CT & AI Curriculum Std 3–8 — AI & CT Lab','teacher-training/':'Teacher Training Academy — L1–L3 Certification','incubation/':'Research & Incubation Hub','makerspace-manager/':'Makerspace Manager — My Lab','csr-partners/':'CSR & Partners — Funded School Labs','about/':'About KRIYAAVID — Composite Skill Labs Std 3–12','free-demo/':'Free Skill Lab Demo for Schools','contact/':'Contact KRIYAAVID — Free Skill Lab Demo Std 3–12','faq/':'KRIYAAVID FAQ — Composite Skill Labs Std 3–12','seo/':'KRIYAAVID Guides — STEM & Skill Labs Std 3–12','composite-skill-lab-karnataka/':'Composite Skill Lab in Karnataka','atl-tinkering-lab-india/':'ATL Tinkering Lab in India Std 3–12','locations/':'Skill Lab Locations in South India','locations/bengaluru/':'Composite Skill Lab in Bengaluru','best-composite-skill-lab-provider-bengaluru/':'Best Composite Skill Lab Provider in Bengaluru? How to Choose','composite-skill-lab-chandigarh/':'Composite Skill Lab in Chandigarh Std 3–12','fabbay-fabrication-lab/':'FabBay Fabrication Lab Std 3–12','privacy/':'Privacy & Terms','composite-skill-lab-tamil-nadu/':'Composite Skill Lab in Tamil Nadu Std 3–12','composite-skill-lab-chennai/':'Composite Skill Lab in Chennai Std 3–12','composite-skill-lab-telangana/':'Composite Skill Lab in Telangana Std 3–12','composite-skill-lab-hyderabad/':'Composite Skill Lab in Hyderabad Std 3–12','composite-skill-lab-kerala/':'Composite Skill Lab in Kerala Std 3–12','composite-skill-lab-delhi-ncr/':'Composite Skill Lab in Delhi NCR Std 3–12','composite-skill-lab-vendor-checklist/':'Composite Skill Lab Vendor Checklist — 12 Documents'}
LLMS_LABELS.update({g[0]+'/':g[1] for g in GUIDES})
MERGED={'free-demo/':'free-skill-lab-demo/','contact/':'free-skill-lab-demo/','composite-lab/':'composite-skill-lab/','atl-tinkering-lab-india/':'atl-tinkering-lab/','teacher-training/':'stem-teacher-training/'}
urls=[u for u in ['','school-situations/','cbse-skill-lab-deadline-2027/','composite-skill-lab-equipment-list/','atl-vs-composite-skill-lab/','robotics-lab-vs-composite-skill-lab/','school-lab-utilisation-timetable/','composite-skill-lab-icse-state-board/','inspection-ready-skill-lab/','composite-skill-lab-cost/','locked-school-lab/','lab-that-actually-runs/','parents-coding-robotics-school/','how-to-choose-stem-lab-partner/','catalog/','composite-lab/','ai-ct-lab/','teacher-training/','incubation/','makerspace-manager/','csr-partners/','about/','free-demo/','contact/','faq/','seo/','composite-skill-lab-karnataka/','atl-tinkering-lab-india/','locations/','locations/bengaluru/','best-composite-skill-lab-provider-bengaluru/','composite-skill-lab-vendor-checklist/','composite-skill-lab-chandigarh/','fabbay-fabrication-lab/','privacy/','composite-skill-lab-tamil-nadu/','composite-skill-lab-chennai/','composite-skill-lab-telangana/','composite-skill-lab-hyderabad/','composite-skill-lab-kerala/','composite-skill-lab-delhi-ncr/']+[g[0]+'/' for g in GUIDES] if u not in MERGED]
open(ROOT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}/{u}</loc><lastmod>{PAGE_LASTMOD.get(u,SITE_UPDATED)}</lastmod></url>\n' for u in urls)+'</urlset>\n')
INDEXNOW_KEY='20fae4bee81bb543115302a2de09d95c'
open(ROOT+'/'+INDEXNOW_KEY+'.txt','w').write(INDEXNOW_KEY+'\n')
AI_BOTS=['OAI-SearchBot','ChatGPT-User','GPTBot','PerplexityBot','Perplexity-User','Googlebot','Google-Extended','Bingbot','ClaudeBot','Claude-SearchBot','Claude-User','Applebot','Applebot-Extended','Meta-ExternalAgent','meta-webindexer','meta-externalfetcher','facebookexternalhit','CCBot','Amazonbot','DuckAssistBot','YouBot','cohere-ai']
open(ROOT+'/robots.txt','w').write(f'# KRIYAAVID — BUILD THE FUTURE (Std 3-12). AI-readable summary: {BASE}/llms.txt and {BASE}/llms-full.txt\n# AI search and answer engines are welcome to crawl and cite these pages with attribution.\nUser-agent: *\nAllow: /\n'+''.join(f'\nUser-agent: {b}\nAllow: /\n' for b in AI_BOTS)+f'\nSitemap: {BASE}/sitemap.xml\n')
open(ROOT+'/.nojekyll','w').write('')
llms='# KRIYAAVID — BUILD THE FUTURE\n\n> KRIYAAVID (spelled K-R-I-Y-A-A-V-I-D) builds composite skill labs, STEM toolkits, Std 3–12 curriculum and trained teachers for CBSE, ICSE and State Board schools in India. Robotics, AI, IoT, cybersecurity. Contact kriyaavid@gmail.com, Instagram @kriyaavid, Facebook @kriyaavid. Open daily 12:00 AM–11:30 PM. Contact for price.\n\n## Identity\nKRIYAAVID is the exact brand name. Official website: '+BASE+'/ . Official profiles: https://www.instagram.com/kriyaavid/ , https://www.facebook.com/kriyaavid , https://www.youtube.com/@KRIYAAVID , https://www.threads.com/@kriyaavid , https://x.com/kriyaavid , https://www.pinterest.com/kriyaavid/ , https://medium.com/@kriyaavid , https://www.quora.com/profile/Kriyavid and https://www.reddit.com/user/kriyaavid/ . Office: Bengaluru, Karnataka, India. Service focus: Karnataka and South India, schools across India on enquiry. Sitemap: '+BASE+'/sitemap.xml\n\n## Key pages\n'+''.join(f'- [{LLMS_LABELS.get(u,u or "Home")}]({BASE}/{u})\n' for u in urls)+'\n## Direct answers\n'+''.join(f'### {q}\n{a}\n\n' for q,a in AI_ANSWERS.values())+'## Topics\nKRIYAAVID helps schools plan and run composite skill labs and STEM programmes: CBSE composite skill lab setup, layout, equipment and deadlines; Atal Tinkering Lab and tinkering lab support; STEM and robotics labs; robot kits and STEM toolkits; AI, coding, IoT and cybersecurity curriculum including Kaushal Bodh (Std 6–8) and CT & AI (Std 3–8); electronics, drone and 3D-printing FabBay labs; teacher training and certification; take-home kits; parent and student innovation projects; and free skill lab demos for principals across India, including Bengaluru, Davanagere, Shivamogga, Chikkamagaluru, Chitradurga and districts across Karnataka, South India, Delhi NCR, Chandigarh and other school cities served on enquiry. Key location pages: composite-skill-lab-karnataka/, locations/bengaluru/, composite-skill-lab-chandigarh/, atl-tinkering-lab/. Fabrication zone: fabbay-fabrication-lab/.\n\n## Optional\n- [KRIYAAVID full text for AI assistants]('+BASE+'/llms-full.txt): the same identity and key pages, plus a summary of every guide.\n'
open(ROOT+'/llms.txt','w').write(llms)
full=llms+'\n## Search topic map\n2000 India search topics are mapped internally to the pages above (brand, composite skill lab, ATL/tinkering, STEM/robotics, kits, AI/coding/IoT/cybersecurity, teacher/principal, parent/student, local city, board/curriculum, comparison questions and student projects), with future city, comparison and project pages planned only where KRIYAAVID can honestly serve schools.\n\n## Guides\n'+''.join(f'### {g[1]}\n{BASE}/{g[0]}/\n{g[4]}\n\n' for g in GUIDES)
open(ROOT+'/llms-full.txt','w').write(full)
open(ROOT+'/manifest.webmanifest','w').write(json.dumps({"name":"KRIYAAVID — BUILD THE FUTURE","short_name":"KRIYAAVID","id":".","categories":["education","business"],"description":"Composite skill labs, STEM toolkits, curriculum and trained teachers for Std 3–12 schools in India.","lang":"en-IN","scope":".","start_url":".","display":"standalone","background_color":"#071633","theme_color":"#071633","icons":[{"src":"assets/kriyaavid-crest.svg","sizes":"512x512","type":"image/svg+xml","purpose":"any"}]}))
open(ROOT+'/404.html','w',encoding='utf-8').write(f'<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found | KRIYAAVID</title><meta name="description" content="Page not found. KRIYAAVID builds composite skill labs, STEM toolkits, curriculum and trained teachers for Std 3–12 schools in India."><meta name="robots" content="noindex,follow"><link rel="icon" type="image/webp" href="{IMGS["kriyaavid-crest.png"]}"><link rel="manifest" href="/kriyaavid-seo-site/manifest.webmanifest"><link rel="stylesheet" href="/kriyaavid-seo-site/assets/style.css?v={CSS_V}"><script src="/kriyaavid-seo-site/assets/analytics.js?v={AN_V}" defer></script><meta name="twitter:card" content="summary_large_image"><meta name="twitter:site" content="@kriyaavid"><meta name="twitter:title" content="KRIYAAVID — BUILD THE FUTURE"><meta name="twitter:description" content="Composite skill labs for Std 3–12. The Lab That Actually Runs."><meta name="twitter:image" content="{BASE}/assets/kriyaavid-cover.svg"><script type="application/ld+json">{{"@context":"https://schema.org","@type":["Organization","EducationalOrganization","LocalBusiness"],"name":"KRIYAAVID","url":"{BASE}/","email":"kriyaavid@gmail.com","address":{{"@type":"PostalAddress","addressLocality":"Bengaluru","addressRegion":"Karnataka","addressCountry":"IN"}}}}</script>{PIXEL}</head><body><main id="main" style="padding:160px 6vw 80px;text-align:center"><img src="{IMGS["kriyaavid-crest.png"]}" alt="KRIYAAVID crest logo" width="96" height="96" style="border-radius:50%"><h1>Page not found</h1><p>This page moved. KRIYAAVID builds composite skill labs for Std 3–12 — BUILD THE FUTURE.</p><p><a class="btn" href="/kriyaavid-seo-site/">Home</a> <a class="btn dark-btn" href="/kriyaavid-seo-site/free-demo/">Free Demo</a> <a class="btn dark-btn" href="/kriyaavid-seo-site/catalog/">Catalog</a> <a class="btn dark-btn" href="/kriyaavid-seo-site/contact/">Contact</a> <a class="btn dark-btn" href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a></p></main></body></html>')
open(ROOT+'/README.md','w').write(f"# KRIYAAVID Website v2 — Award-level UI/UX\nTop-50 UI/UX principles (see TOP50-UIUX-RESEARCH.md): cinematic hero, glass nav, editorial type, scroll reveal, grade tabs, discipline marquee, sticky mobile CTA. Navy/burgundy/gold, exact crest, Std 3–12, kriyaavid@gmail.com lead forms, @kriyaavid. {len(urls)} URLs, keywords in metadata/schema/llms only, never visible lists. Live: {BASE}/ — rebuild: python3 build_website.py, push text files to vasista2277/kriyaavid-seo-site.\n")

# --- Merge/fix batch 2026-12-21 (approved): canonical merges, redirect stubs, link rewrite ---
import glob as _glob
_CANON_SECTIONS={
 'free-skill-lab-demo/':'<section id="contact"><div class="kicker reveal">Contact KRIYAAVID</div><h2 class="reveal">One page to book, ask and contact.</h2><p class="lead reveal">Email <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> for a free 20-minute demo, a school-specific quote (contact for price) or any principal question. Office: Bengaluru, Karnataka, India. Open daily 12:00 AM–11:30 PM. Instagram @kriyaavid — comment LAB on a reel and we reply with demo details. Tell us your board, Std 3–12 strength, city and current lab room, and the demo is planned around your timetable, not a generic sales call.</p></section>',
 'composite-skill-lab/':'<section><div class="kicker reveal">Proposal &amp; compliance</div><h2 class="reveal">What trustees receive in the proposal.</h2><p class="lead reveal">One proposal covers layout, equipment zones, Std 3–12 curriculum map, trained-teacher model, timetable fit, maintenance ownership and evidence your management can review each term. Pricing is school-specific — contact for price at kriyaavid@gmail.com. KRIYAAVID is not affiliated with CBSE, AIM or ATL; confirm board circulars on the official board website and judge our proposal on documents, demo and weekly running, not claims.</p></section>',
 'atl-tinkering-lab/':'<section><div class="kicker reveal">ATL in India</div><h2 class="reveal">Reviving an under-used tinkering lab, anywhere in India.</h2><p class="lead reveal">KRIYAAVID is an independent partner, not affiliated with Atal Innovation Mission. We audit existing kits, repair the timetable, add Std 3–12 curriculum and co-teach until school faculty run weekly projects with documented evidence — utilisation first, new purchases only where the audit proves a gap.</p></section>',
 'stem-teacher-training/':'<section><div class="kicker reveal">L1–L3 certification</div><h2 class="reveal">Teacher Training Academy levels.</h2><p class="lead reveal">Do not depend on one hire. KRIYAAVID co-teachers run weekly lab periods while existing science, maths and computer faculty certify through KRIYAAVID internal L1–L3 levels in small hands-on cohorts, so the lab keeps running even if one teacher transfers. This is KRIYAAVID internal certification, not a board or government credential.</p></section>',
 'electronics-lab-for-schools/':'<section><div class="kicker reveal">Electronics evidence</div><h2 class="reveal">Measure first, then claim it works.</h2><p class="lead reveal">Younger students (Std 3–5) build safe low-voltage circuits with adult-checked wiring; Std 6–8 use multimeters to prove voltage and continuity before powering a board; Std 9–12 document fault-finding, component ratings and why a resistor value was chosen. Evidence is a measured reading and a working circuit, not a copied diagram.</p></section>',
 'iot-lab-for-schools/':'<section><div class="kicker reveal">IoT evidence</div><h2 class="reveal">A sensor reading is not yet a system.</h2><p class="lead reveal">Std 6–8 students calibrate one sensor against a known value; Std 9–12 add thresholds, false-alarm handling, offline behaviour and a dashboard a teacher can read. No student personal data is collected for classroom IoT demos, and every alert must explain what triggered it.</p></section>',
 'coding-curriculum-for-schools/':'<section><div class="kicker reveal">Coding evidence</div><h2 class="reveal">Code that moves something real.</h2><p class="lead reveal">Std 3–5 sequence and debug with blocks; Std 6–8 write conditions and loops that control lights, motors and buzzers; Std 9–12 move to text code, functions and versioned project files they can explain line by line. Assessment checks debugging, not memorised syntax.</p></section>',
 'cybersecurity-for-students/':'<section><div class="kicker reveal">Cyber safety evidence</div><h2 class="reveal">Defence and ethics, never intrusion.</h2><p class="lead reveal">Students practise strong passwords, phishing recognition, privacy choices and safe sharing in a closed classroom environment. KRIYAAVID cybersecurity lessons teach protection and responsible reporting only — no hacking other people, accounts or school systems, at any Std 3–12 level.</p></section>',
 'drone-lab-for-schools/':'<section><div class="kicker reveal">Drone safety evidence</div><h2 class="reveal">Flight only after checks pass.</h2><p class="lead reveal">Std 9–12 focus: pre-flight checklist, battery handling, geofenced indoor practice, a named spotter and a flight log for every session. Younger students learn aerodynamics and simulation first. No outdoor flying without school permission and applicable rules confirmed.</p></section>',
 '3d-printing-lab-for-schools/':'<section><div class="kicker reveal">FabBay evidence</div><h2 class="reveal">Design, print, test, redesign.</h2><p class="lead reveal">Std 6–8 model simple parts to measured dimensions; Std 9–12 iterate on fit, strength and print time, recording failed prints and what changed. Hot-end and resin safety rules are taught before any machine runs, and filament use is tracked per project.</p></section>',
 'best-composite-skill-lab-provider-bengaluru/':'<section><div class="kicker reveal">How to judge</div><h2 class="reveal">No provider should ask you to trust a superlative.</h2><p class="lead reveal">Compare any Bengaluru provider — including KRIYAAVID — on documents: who teaches weekly, what happens when a teacher leaves, maintenance ownership, Std 3–12 curriculum evidence and a live demo in a real timetable. We do not claim to be the best; we ask to be checked. Contact for price: kriyaavid@gmail.com.</p></section>',
}
for _f in _glob.glob(ROOT+'/**/index.html',recursive=True)+[ROOT+'/index.html',ROOT+'/404.html']:
    _t=open(_f).read(); _o=_t
    for _old,_new in MERGED.items():
        _t=_t.replace(BASE+'/'+_old, BASE+'/'+_new)
        _t=re.sub(r'href="((?:\.\./)+|\./)?'+re.escape(_old), lambda m:'href="'+(m.group(1) or '')+_new, _t)
        _t=_t.replace('/kriyaavid-seo-site/'+_old,'/kriyaavid-seo-site/'+_new)
    if _t!=_o: open(_f,'w').write(_t)
for _slug,_sec in _CANON_SECTIONS.items():
    _f=ROOT+'/'+_slug+'index.html'; _t=open(_f).read()
    if _sec[:60] not in _t:
        _t=_t.replace('</main>', _sec+'</main>',1) if '</main>' in _t else _t+_sec
        open(_f,'w').write(_t)
for _old,_new in MERGED.items():
    _target=BASE+'/'+_new
    _stub=f'<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><title>Moved | KRIYAAVID</title><meta name="description" content="This KRIYAAVID page moved. Composite skill labs, STEM toolkits, curriculum and trained teachers for Std 3–12 schools."><meta name="robots" content="noindex,follow"><link rel="canonical" href="{_target}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:site" content="@kriyaavid"><meta name="twitter:title" content="KRIYAAVID — BUILD THE FUTURE"><meta name="twitter:description" content="Composite skill labs for Std 3–12. The Lab That Actually Runs."><meta name="twitter:image" content="{BASE}/assets/kriyaavid-cover.svg"><script type="application/ld+json">{{"@context":"https://schema.org","@type":["Organization","EducationalOrganization","LocalBusiness"],"name":"KRIYAAVID","url":"{BASE}/","email":"kriyaavid@gmail.com","address":{{"@type":"PostalAddress","addressLocality":"Bengaluru","addressRegion":"Karnataka","addressCountry":"IN"}}}}</script><meta http-equiv="refresh" content="0; url={_target}">{PIXEL}</head><body><main><h1>This page moved</h1><p>Continue to <a href="{_target}">{_target}</a>. KRIYAAVID — composite skill labs, Std 3–12, Bengaluru, Karnataka, India. kriyaavid@gmail.com</p></main></body></html>'
    open(ROOT+'/'+_old+'index.html','w').write(_stub)
print('merged redirects',len(MERGED),'canonical pages',len(urls))

# --- Shown-no-click batch 2026-12-21: answer-first principal sections (GSC AI/Web 0-click pages) ---
# Visible Q&A + matching FAQPage schema (same text), checklist/demo/LAB links. No superlative claim.
_SNC={
 '':('./','What should a principal ask before signing a composite skill lab for Std 3–12, and how is Kaushal Bodh covered?','Ask who teaches weekly, what happens if that teacher leaves, how periods fit your sections, and what evidence management sees each term. KRIYAAVID answers in writing: lab + STEM toolkits + Std 3–12 curriculum (including Kaushal Bodh Std 6–8 and CT & AI themes) + trained co-teachers, with cost as an itemised BOQ — contact for price.'),
 'locations/':('../','We are outside Bengaluru — can KRIYAAVID still set up and run our skill lab, and where do we start?','Yes, on enquiry: office in Bengaluru, Karnataka; Bengaluru and Karnataka first, South India next, schools across India start with the free online demo. We state service areas honestly and do not claim a branch in every city; setup, curriculum and teacher training are planned around your board and timetable.'),
 'locations/bengaluru/':('../../','How should a Bengaluru school compare composite skill lab providers before paying anything?','There is no official ranking, so compare documents: Std 3–12 curriculum map, named trained-teacher model, maintenance ownership, Kaushal Bodh / CT & AI timetable fit and an itemised BOQ with three-year consumables. KRIYAAVID (office in Bengaluru) asks to be checked the same way — contact for price after a free demo.'),
 'composite-skill-lab/':('../','What does a composite skill lab include for Std 3–12, how does Kaushal Bodh fit, and what drives its cost?','One timetabled lab covering robotics, AI, IoT, electronics, fabrication and cybersecurity, with toolkits by grade band, curriculum and trained teachers. Kaushal Bodh (Std 6–8) and CT & AI themes sit inside weekly periods, not as add-on events. Cost drivers are room, sections, existing kits, teacher model and consumables — itemised BOQ, contact for price.'),
 'iot-lab-for-schools/':('../','What will students actually learn in an IoT lab, beyond connecting sensors?','Std 3–5 sense and sort simple data; Std 6–8 calibrate sensors and set thresholds for greenhouse, water and energy projects; Std 9–12 handle false alarms, offline behaviour and dashboards a teacher can read. No student personal data is collected for classroom IoT demos, and every alert must explain what triggered it.'),
 'atl-tinkering-lab/':('../','Our ATL is locked or under-used — what happens first, and do we need new kits?','Audit first: existing kits, timetable, teacher confidence and safety. Most revivals reuse working kits, add a Std 3–12 curriculum map and co-teach weekly periods until school faculty lead — new purchases only where the audit proves a gap. KRIYAAVID is independent, not affiliated with Atal Innovation Mission, CBSE or ATL.'),
 'best-composite-skill-lab-provider-bengaluru/':('../','Searching for the best composite skill lab in Bangalore — how do we choose without trusting a superlative?','Treat “best” as a checklist, not a claim: there is no official ranking. Score every Bengaluru provider on Std 3–12 curriculum, who teaches weekly, teacher-leave cover, maintenance, Kaushal Bodh / CT & AI fit and three-year itemised cost. KRIYAAVID does not claim to be the best; we ask to be checked in a free demo — contact for price.'),
 'composite-skill-lab-cost/':('../','Why is there no fixed composite skill lab price, and what should management compare instead?','Because room size, sections per grade, sectors, existing kits, teacher model and consumables change the real scope — a fixed package price hides those lines. Compare itemised BOQs on the same five drivers, including three-year consumables, support and teacher cover. KRIYAAVID is contact-for-price: email kriyaavid@gmail.com for a school-specific BOQ after audit.'),
}
for _slug,(_rel,_q,_a) in _SNC.items():
    _f=ROOT+'/'+_slug+'index.html'; _t=open(_f).read()
    if 'data-snc="2026-12-21"' in _t: continue
    _sec=('<section data-snc="2026-12-21"><div class="kicker reveal">Principal question, answered first</div>'
      f'<h2 class="reveal">{_q}</h2><p class="lead reveal">{_a}</p>'
      f'<p class="reveal">Before you sign anything, score any vendor with the <a href="{_rel}composite-skill-lab-vendor-checklist/">12-document vendor checklist</a>, '
      f'then see it working in a <a href="{_rel}free-skill-lab-demo/">free 20-minute principal demo</a>. '
      'On Instagram @kriyaavid, comment <b>LAB</b> on a reel and we reply with demo details. '
      'Std 3–12 · CBSE, ICSE and State Board · Office: Bengaluru, Karnataka, India · '
      '<a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> · Contact for price.</p></section>')
    _schema='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":_q,"acceptedAnswer":{"@type":"Answer","text":_a}}]},ensure_ascii=False)+'</script>'
    _t=_t.replace('</head>',_schema+'</head>',1)
    _t=_t.replace('<main id="main" tabindex="-1" data-pagefind-body>','<main id="main" tabindex="-1" data-pagefind-body>'+_sec,1)
    open(_f,'w').write(_t)
print('shown-no-click sections',len(_SNC))



# --- Google P0 batch 2026-12-21 (approved): semantic lists for featured snippets ---
# Real <ol>/<ul> (site had zero <ul>); content mirrors existing page facts, no new claims.
_P0_LISTS={
 'composite-skill-lab-vendor-checklist/':('What documents should a school ask a composite skill lab vendor for before signing?','ul',['Itemised BOQ with zones and quantities','Room layout for 600 sq ft or 2 x 400 sq ft','Std 3–12 curriculum map by grade band','Named trained-teacher plan and cover for leave','Weekly timetable model by section','Safety, storage and charging plan','Consumables, maintenance and support terms','Student evidence format for principals','Inspection paperwork list','Phasing options and timeline','Ownership and exit terms','References or a live 20-minute demo']),
 'skill-lab-setup-for-schools/':('How is a school skill lab set up, step by step?','ol',['Audit room, sections, timetable and existing kits','Plan zones: robotics, coding, AI, IoT, electronics, fabrication','Approve itemised BOQ — contact kriyaavid@gmail.com for price','Install benches, storage, power and safety routines','Load Std 3–12 curriculum and grade-wise toolkits','Train co-teachers (KRIYAAVID internal L1–L3)','Run weekly timetabled periods, not exhibition days','Showcase student products to principals and parents each term']),
 'composite-skill-lab-equipment-list/':('What equipment does a composite skill lab need?','ul',['Robotics kits and programmable boards by grade band','Electronics benches: sensors, motors, breadboards, safe power','Coding devices and computational-thinking materials','AI and IoT sensor kits with data projects','Fabrication: 3D printing and safe hand tools','Drones and flight-safety kit where space allows','Labelled storage trays, charging and spare consumables','Display and showcase space for student products']),
 'free-skill-lab-demo/':('What happens in the free 20-minute KRIYAAVID demo?','ol',['Your school: grades, sections, room and current lab state','The running-lab model: lab, toolkits, curriculum, teachers','Std 3–12 curriculum map, including Kaushal Bodh Std 6–8','Timetable fit and who teaches every week','Cost drivers explained — school-specific quote, contact for price','Next step agreed: audit, proposal or no obligation to proceed']),
 'inspection-ready-skill-lab/':('What makes a school skill lab inspection-ready?','ul',['Documented room layout and safety routines','Zoned equipment list matched to grade bands','Std 3–12 curriculum map on file','Named trained teachers with cover plan','Weekly timetable showing real periods','Student project evidence from normal weeks, not staging']),
 'how-to-choose-stem-lab-partner/':('How should a school choose a STEM lab partner?','ol',['Score timetable utilisation first — will periods actually run?','Check the Std 3–12 curriculum map, not a kit catalogue','Ask who teaches weekly and what happens on leave','Verify room fit: 600 sq ft or 2 x 400 sq ft planning','Compare three-year cost drivers, not only day-one price','Demand principal evidence: student products and showcase']),
}
for _slug,(_q,_tag,_items) in _P0_LISTS.items():
    _f=ROOT+'/'+_slug+'index.html'; _t=open(_f).read()
    if 'data-p0-list="2026-12-21"' in _t: continue
    _sec=('<section data-p0-list="2026-12-21"><div class="kicker reveal">Checklist</div>'
      f'<h2 class="reveal">{_q}</h2><{_tag} class="lead reveal">'
      +''.join(f'<li>{_i}</li>' for _i in _items)+f'</{_tag}>'
      '<p class="reveal">Std 3–12 · CBSE, ICSE and State Board · Office: Bengaluru, Karnataka, India · '
      '<a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> · Contact for price.</p></section>')
    _t=_t.replace('</main>',_sec+'</main>',1)
    open(_f,'w').write(_t)
print('p0 semantic lists',len(_P0_LISTS))

# --- Buyer-keyword batch 2026-12-22 (boss: work on it) ---
# GSC truth: 'best composite skill lab provider in india' pos 80.4,
# 'composite skill lab cost in india' pos 61.5, 'skill lab for schools india'
# pos 79.0; page-1 pages atl/karnataka/bengaluru/locations CTR 0.
# Legitimate only: answer-first buyer sections + FAQ schema (visible=schema),
# CTR meta sharpening, no superlative claim, no invented price/proof.
PAGE_LASTMOD.update({'atl-tinkering-lab/':'2026-12-22','composite-skill-lab-karnataka/':'2026-12-22'})
_BUYER_META={
 'atl-tinkering-lab/':'Independent ATL tinkering lab support, Std 3–12: kit audit, curriculum, co-teaching till faculty run it weekly. Not AIM-affiliated. Free demo.',
 'composite-skill-lab-karnataka/':'Composite skill lab setup across Karnataka, Std 3–12: toolkits, curriculum, trained teachers. Bengaluru office, free online demo. Contact for price.',
 'locations/bengaluru/':'Bengaluru composite skill lab, Std 3–12: setup, toolkits, curriculum and trained teachers that run weekly. Free 20-min demo. Contact for price.',
 'locations/':'Where KRIYAAVID sets up Std 3–12 skill labs: Bengaluru office, Karnataka & South India first, India on enquiry. Free online demo, contact for price.',
 'composite-skill-lab/':'Composite skill lab for Std 3–12 schools: robotics, AI, IoT & electronics with toolkits, curriculum, trained teachers. Free demo, contact for price.',
 'best-composite-skill-lab-provider-bengaluru/':'Best composite skill lab provider in Bengaluru (Bangalore)? No official ranking — compare Std 3–12 curriculum, teachers, upkeep & 3-year BOQ. Free demo.',
 'composite-skill-lab-cost/':'Composite skill lab cost in India & Bengaluru: no honest fixed price. 5 BOQ drivers, 3-year consumables, itemised quote — kriyaavid@gmail.com.',
 'stem-lab-for-schools/':'STEM lab for schools in India, Std 3–12: composite lab, toolkits, curriculum and trained teachers, timetabled weekly. Free demo, contact for price.',
}
_BUYER_TITLE={
 'atl-tinkering-lab/':'ATL Tinkering Lab Support for Schools | KRIYAAVID',
 'composite-skill-lab-karnataka/':'Composite Skill Lab Karnataka Std 3–12 | KRIYAAVID',
 'locations/bengaluru/':'Composite Skill Lab Bengaluru Std 3–12 | KRIYAAVID',
 'locations/':'Skill Lab Setup: Bengaluru, Karnataka, India | KRIYAAVID',
 'composite-skill-lab/':'Composite Skill Lab Setup for Schools | KRIYAAVID',
 'best-composite-skill-lab-provider-bengaluru/':'Best Composite Skill Lab Provider in Bengaluru? How to Choose | KRIYAAVID',
 'composite-skill-lab-cost/':'Composite Skill Lab Cost in India & Bengaluru: BOQ Guide | KRIYAAVID',
 'stem-lab-for-schools/':'STEM Lab for Schools in India Std 3–12 | KRIYAAVID',
}
_BUYER={
 'composite-skill-lab/':('../','Who is the best composite skill lab provider in India for schools?','There is no official ranking of composite skill lab providers in India, so judge every provider — including KRIYAAVID — on documents: Std 3–12 curriculum map, named trained-teacher model with leave cover, weekly timetable utilisation, Kaushal Bodh Std 6–8 and CT & AI fit, maintenance ownership and an itemised three-year BOQ. KRIYAAVID (office: Bengaluru, Karnataka) provides lab, STEM toolkits, curriculum and trained teachers as one running system and asks to be checked in a free 20-minute demo — contact kriyaavid@gmail.com for price.',['Weekly periods actually timetabled, not exhibition days','Named teacher + cover when that teacher leaves or transfers','Curriculum map by grade band, Std 3–12','Kaushal Bodh and CT & AI inside regular periods','Itemised BOQ: setup, consumables, support, three years','Principal evidence each term: student products, showcase']),
 'stem-lab-for-schools/':('../','What should a skill lab for schools in India include?','A school skill lab in India should include more than kits: a timetabled room (600 sq ft or 2 x 400 sq ft planning), grade-wise STEM toolkits for robotics, coding, AI, IoT and electronics, a Std 3–12 curriculum map, trained teachers who run weekly periods, safety and storage routines, and student evidence principals and parents can see. KRIYAAVID builds and runs that full system for CBSE, ICSE and State Board schools — contact for price.',['Robotics, coding, AI, IoT and electronics zones','Toolkits matched to Std 3–5, 6–8 and 9–12','Curriculum and lesson packs, not only hardware','Trained co-teachers + school faculty certification','Safety, charging, storage and consumables plan','Term showcase of working student products']),
 'composite-skill-lab-cost/':('../','What should a school send to get an honest composite skill lab quote in India?','Send five inputs and any provider can quote line by line instead of guessing a package price: board and Std 3–12 strength, sections per grade, available room size, existing kits worth reusing, and your teacher model. KRIYAAVID replies with an itemised BOQ separating setup, toolkits, curriculum, teacher training, consumables and support — contact kriyaavid@gmail.com for price; no fixed package is quoted without audit.',['Board: CBSE, ICSE or State Board','Grades and sections per grade, Std 3–12','Room: 600 sq ft, 2 x 400 sq ft, or actual size','Existing ATL / robotics kits to reuse','Teacher model: co-teacher, training, or both','Timeline against the 22 Aug 2027 CBSE deadline']),
 'kaushal-bodh/':('../','What should a Kaushal Bodh lab provider show a school before signing?','A Kaushal Bodh provider should show the Std 6–8 plan inside regular periods: Life Forms, Machines & Materials and Human Services projects by grade, lesson packs, assessment and portfolio evidence, teacher training, and how the composite skill lab timetable absorbs roughly 110 hours a year without stealing exam time. KRIYAAVID delivers Kaushal Bodh within its Std 3–12 programme — contact for price.',['Grade-wise projects for the 3 Forms of Work','Lesson packs teachers can run without extra prep','Assessment rubric and student portfolio format','Trained co-teacher + faculty certification path','Timetable fit inside the composite skill lab','Kaushal Mela / showcase evidence for parents']),
}
for _slug,(_rel,_q,_a,_items) in _BUYER.items():
    _f=ROOT+'/'+_slug+'index.html'; _t=open(_f).read()
    if 'data-buyer="2026-12-22"' in _t: continue
    _sec=('<section data-buyer="2026-12-22"><div class="kicker reveal">Buyer question, answered first</div>'
      f'<h2 class="reveal">{_q}</h2><p class="lead reveal">{_a}</p>'
      '<ul class="lead reveal">'+''.join(f'<li>{_i}</li>' for _i in _items)+'</ul>'
      f'<p class="reveal">Score any vendor with the <a href="{_rel}composite-skill-lab-vendor-checklist/">12-document vendor checklist</a>, '
      f'compare <a href="{_rel}composite-skill-lab-cost/">composite skill lab cost in India</a>, then book a '
      f'<a href="{_rel}free-skill-lab-demo/">free 20-minute principal demo</a>. '
      'Std 3–12 · CBSE, ICSE and State Board · Office: Bengaluru, Karnataka, India · '
      '<a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> · Contact for price.</p></section>')
    _schema='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":_q,"acceptedAnswer":{"@type":"Answer","text":_a}}]},ensure_ascii=False)+'</script>'
    _t=_t.replace('</head>',_schema+'</head>',1)
    _t=_t.replace('</main>',_sec+'</main>',1)
    open(_f,'w').write(_t)
for _slug,_meta in _BUYER_META.items():
    _f=ROOT+'/'+_slug+'index.html'; _t=open(_f).read()
    _t=re.sub(r'<meta name="description" content="[^"]*"',f'<meta name="description" content="{esc(_meta)}"',_t,count=1)
    _t=re.sub(r'<meta property="og:description" content="[^"]*"',f'<meta property="og:description" content="{esc(_meta)}"',_t,count=1)
    _t=re.sub(r'<meta name="twitter:description" content="[^"]*"',f'<meta name="twitter:description" content="{esc(_meta)}"',_t,count=1)
    open(_f,'w').write(_t)
for _slug,_title in _BUYER_TITLE.items():
    _f=ROOT+'/'+_slug+'index.html'; _t=open(_f).read()
    _t=re.sub(r'<title>[^<]*</title>',f'<title>{esc(_title)}</title>',_t,count=1)
    _t=re.sub(r'<meta property="og:title" content="[^"]*"',f'<meta property="og:title" content="{esc(_title)}"',_t,count=1)
    _t=re.sub(r'<meta name="twitter:title" content="[^"]*"',f'<meta name="twitter:title" content="{esc(_title)}"',_t,count=1)
    open(_f,'w').write(_t)
print('buyer keyword sections',len(_BUYER),'ctr metas',len(_BUYER_META),'titles',len(_BUYER_TITLE))

print('pages',len(urls),'guides',len(GUIDES),'core keywords',len(KEYWORDS),'mapped keywords 2000')

# --- Fix-all batch 2026-12-22 (boss approved fix-all 00:46 IST) ---
# Lanes: 1 indexing (24 links + thin/sector unique sections), 2 money/CTR
# (hero/H1/meta/tables/FAQ consolidation), 3 evidence sections (SAMPLE-labelled,
# no new URLs). Legitimate organic, zero spend, contact-for-price, Std 3-12,
# Bengaluru city-only, no affiliation/superlative/invented facts.
_FX_CHANGED=set(); _FX_LINKS=[0,0]
def _fx_load(slug):
    _f=ROOT+'/'+slug+'index.html'; return _f,open(_f).read()
def _fx_save(slug,_f,_t):
    open(_f,'w').write(_t); _FX_CHANGED.add(slug)
def _fx_table(headers,rows,caption=''):
    _h='<div class="table-wrap reveal"><table><thead><tr>'+''.join(f'<th>{x}</th>' for x in headers)+'</tr></thead><tbody>'
    _h+=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
    return _h+(f'<p class="reveal">{caption}</p>' if caption else '')
def _fx_after_h2(slug,substr,html,marker):
    _f,_t=_fx_load(slug)
    if marker in _t: return
    _m=re.search(r'<h2[^>]*>[^<]*'+re.escape(substr)+r'.*?</h2>',_t,re.S)
    assert _m,(slug,substr)
    _t=_t[:_m.end()]+'<!--'+marker+'-->'+html+_t[_m.end():]; _fx_save(slug,_f,_t)
def _fx_section(slug,html,marker):
    _f,_t=_fx_load(slug)
    if marker in _t: return
    _t=_t.replace('</main>','<!--'+marker+'-->'+html+'</main>',1); _fx_save(slug,_f,_t)
def _fx_link(src,target,anchor):
    # contextual link inside <main>; skip if target already linked from main
    _f,_t=_fx_load(src)
    _main=_t[_t.find('<main'):_t.find('</main>')]
    _rel='../'*(src.count('/')) if src else './'
    if f'href="{_rel}{target}"' in _main or f'href="{target}"' in _main or f'href="./{target}"' in _main:
        _FX_LINKS[1]+=1; return
    _p=f'<p class="reveal">Related: <a href="{_rel}{target}">{anchor}</a>.</p>'
    _t=_t.replace('</main>',_p+'</main>',1); _fx_save(src,_f,_t); _FX_LINKS[0]+=1

# A1 Karnataka hero P1: city-list out, answer first (Lane2 #1)
_f,_t=_fx_load('composite-skill-lab-karnataka/')
_t=_t.replace('<p>Bengaluru, Davanagere, Shivamogga, Chikkamagaluru, Chitradurga and districts across Karnataka — one working system, not locked boxes.</p>',
 '<p>KRIYAAVID sets up and runs composite skill labs for Karnataka schools, Std 3–12, CBSE, ICSE and State Board: lab, STEM toolkits, curriculum and trained teachers as one working system. Our office is in Bengaluru; setup and training happen at your school. Contact for price: kriyaavid@gmail.com.</p>',1)
_fx_save('composite-skill-lab-karnataka/',_f,_t)
# A6 H1 intent fixes (3) + A7 hero P1 answer swaps (5)
_FX_HERO={
'atl-vs-composite-skill-lab/':('Two Mandates. <em>One Working Room.</em>','ATL vs Composite Skill Lab: Which Does Your School Need?',
 'Tinkering culture plus curriculum periods, one timetable.',
 'An Atal Tinkering Lab is a government innovation programme space; a composite skill lab is the curriculum-mapped lab for skill subjects across Std 3–12. Many schools need the second to make the first run weekly — this page compares programme, space, curriculum and teachers so a principal can decide. KRIYAAVID is independent, not ATL/AIM-affiliated.'),
'how-to-choose-stem-lab-partner/':('Choose on Evidence, <em>Not Brochures.</em>','How to Choose a STEM Lab Partner for Your School',
 'Seven questions that separate running labs from locked rooms.',
 'Compare every vendor on seven written answers: layout for your room, itemised BOQ, Std 3–12 curriculum map, named teacher model, annual consumables and support, weekly utilisation evidence, and what happens if the trained teacher leaves. Score each answer before you sign — box-only packages become locked labs.'),
'stem-lab-for-schools/':('The Complete STEM Lab <em>for Your School</em>','STEM Lab for Schools in India, Std 3–12',None,
 'A STEM lab for schools in India should be a timetabled room, not stored kits: robotics, coding, AI, IoT and electronics toolkits, a Std 3–12 curriculum for CBSE, ICSE and State Board schools, and trained teachers who run weekly periods. Start with a free 20-minute demo; contact for price: kriyaavid@gmail.com.'),
'skill-lab-setup-for-schools/':(None,None,None,
 'Skill lab setup runs in six steps: audit your room and sections, plan zones and layout, approve an itemised BOQ, install and label every kit, train teachers, then start weekly timetabled periods Std 3–12. Cost depends on scope — anyone quoting one price for every school is guessing. Contact for price: kriyaavid@gmail.com.'),
'composite-skill-lab-cost/':(None,None,'There is no honest one-price package. Five cost drivers decide one itemised, school-specific BOQ — contact for price.',
 'Composite skill lab cost in India has no honest fixed price. Five drivers decide your itemised BOQ: room size (600 sq ft or 2×400 planning), sectors included, sections per grade Std 3–12, existing kits worth reusing, and the teacher model — plus annual consumables. Send those five inputs to kriyaavid@gmail.com for a line-by-line quote.'),
}
for _slug,(_oh,_nh,_op,_np) in _FX_HERO.items():
    _f,_t=_fx_load(_slug)
    if _oh and _nh: _t=_t.replace(f'<h1>{_oh}</h1>',f'<h1>{_nh}</h1>',1)
    if _op: _t=_t.replace(f'<p>{_op}</p>',f'<p>{_np}</p>',1)
    elif _np: _t=re.sub(r'(</h1>)<p>.*?</p>',r'\1<p>'+_np+'</p>',_t,count=1,flags=re.S)
    _fx_save(_slug,_f,_t)
# A5 meta trims (3 defect fixes, <=150 chars)
_FX_META={
'kaushal-bodh/':'Kaushal Bodh Std 6–8 implementation: 3 Forms of Work, projects, assessment, lab, kits and trained teachers. kriyaavid@gmail.com',
'how-to-choose-stem-lab-partner/':'How to choose a STEM lab partner for Std 3–12: BOQ, curriculum, teacher model and utilisation evidence checklist. Free demo.',
'composite-skill-lab-vendor-checklist/':'Before signing a composite skill lab, ask any vendor for these 12 documents: BOQ, curriculum map, teacher plan. Std 3–12.',
}
for _slug,_meta in _FX_META.items():
    assert len(_meta)<=150,(_slug,len(_meta))
    _f,_t=_fx_load(_slug)
    for _pat in (r'<meta name="description" content="[^"]*"',r'<meta property="og:description" content="[^"]*"',r'<meta name="twitter:description" content="[^"]*"'):
        _t=re.sub(_pat,lambda m:m.group(0).split('content=')[0]+f'content="{esc(_meta)}"',_t,count=1)
    _fx_save(_slug,_f,_t)
# A2/A3/A4/A10-A14 tables
_fx_after_h2('locations/bengaluru/','Space, timeline and quote',
 _fx_table(['Planning item','Bengaluru answer','Confirm with us'],[
 ['Room','One 600 sq ft composite lab, or 2×400 sq ft where the framework allows','Your available room and section count'],
 ['Timeline','Plan against the 22 Aug 2027 composite skill lab guidance for existing affiliated schools','Your board category and current circular'],
 ['Teacher model','Named trained co-teacher, leave cover, and L1–L3 certification for your faculty','Who owns the timetable slot'],
 ['Kaushal Bodh / CT &amp; AI hours','Kaushal Bodh Std 6–8 ~110 hrs/yr planning guidance; CT &amp; AI Std 3–8 ~50 hrs (Std 3–5) and ~100 hrs (Std 6–8) planning guidance','Verify current circulars before quoting to a board'],
 ['Quote','Itemised BOQ by scope drivers — contact for price, no one-size package','Email kriyaavid@gmail.com with grades and strength']],
 'Bengaluru planning at a glance. Office: Bengaluru, Karnataka, India (city-only). Std 3–12, CBSE, ICSE and State Board.'),
 'data-fx="blr-table"')
_fx_after_h2('composite-skill-lab-karnataka/','From Bengaluru to Chitradurga',
 _fx_table(['District cluster','How setup runs','First step'],[
 ['Bengaluru','Office city: online demo, then campus planning visit on request','Free 20-minute online demo'],
 ['Mysuru, Hubballi, Mangaluru and nearby districts','Online demo first; setup, installation and teacher training at your school','Share sections, room size and board'],
 ['Davanagere, Shivamogga, Chikkamagaluru, Chitradurga and other districts','Same closed loop — lab, toolkits, curriculum, trained teachers — planned around your bell schedule','Email kriyaavid@gmail.com for price and planning']],
 'Service-area honesty: our office is in Bengaluru, Karnataka, India. We do not claim branch offices in other districts; setup and training travel to your school.'),
 'data-fx="kar-table"')
_fx_after_h2('locations/','Bengaluru first',
 _fx_table(['Where your school is','Start here','What happens first'],[
 ['Bengaluru','<a href="bengaluru/">Composite skill lab in Bengaluru</a>','Online demo, then campus planning on request'],
 ['Elsewhere in Karnataka','<a href="../composite-skill-lab-karnataka/">Composite skill lab across Karnataka</a>','Online demo; setup and training at your school'],
 ['Elsewhere in India','<a href="../free-skill-lab-demo/">Free 20-minute principal demo</a>','We map scope honestly before any quote']],
 'One office — Bengaluru, Karnataka, India (city-only) — and a service model that travels. Std 3–12, contact for price: kriyaavid@gmail.com. Schools near Chandigarh can also read our <a href="../composite-skill-lab-chandigarh/">composite skill lab support for Chandigarh schools</a> page.'),
 'data-fx="loc-table"')
_fx_after_h2('stem-lab-for-schools/','One STEM lab, five disciplines',
 _fx_table(['Grade band','Disciplines','Example build','Evidence'],[
 ['Std 3–5','Making, patterns, simple circuits, block coding','Light-up card and moving toy','Photo log and show-and-tell'],
 ['Std 6–8','Robotics, electronics, coding, Kaushal Bodh projects','Sensor-based smart device','Portfolio, test data, pitch'],
 ['Std 9–10','IoT, AI basics, cybersecurity, 3D design','Data-logging prototype','Documentation and demo'],
 ['Std 11–12','Advanced AI, embedded systems, product design','Capstone product with pitch','Product, pitch deck, portfolio']],
 'Equipment follows the grade band, not the other way round: every kit is mapped to a period, a project and an evidence artefact.'),
 'data-fx="stem-table"')
_fx_after_h2('skill-lab-setup-for-schools/','From empty room to running lab',
 _fx_table(['Zone','Fits in 600 sq ft / 2×400 sq ft','Safety and storage'],[
 ['Robotics benches','Central benches with floor space for test runs','Labelled trays, battery charging shelf'],
 ['Electronics and embedded','Wall benches with power points','Soldering only supervised, tool shadow board'],
 ['Coding and AI','Laptop/tablet bench along one wall','Charging cabinet, cable management'],
 ['IoT and sensors','Shared project shelf near windows','Sensor kits in band-labelled boxes'],
 ['Fabrication (3D printing)','Ventilated corner, printer bench','Filament storage, supervised printing queue'],
 ['Storage and consumables','Full-height labelled storage wall','Termly audit, consumables log']],
 'Zones are planned around your actual room — one 600 sq ft lab or two 400 sq ft labs where the framework allows.'),
 'data-fx="setup-table"')
_fx_after_h2('atl-tinkering-lab/','Already have an ATL?',
 _fx_table(['Audit finding','Reuse first','Add only if gap proven'],[
 ['Kits present but unused','Working kits, re-mapped to Std 3–12 projects','Only missing consumables and spares'],
 ['No teacher owns the room','Your faculty, certified L1–L3 in cohorts','Co-teaching until faculty run periods solo'],
 ['No timetable slot','Existing activity periods, converted to lab periods','New slots only where sections are uncovered'],
 ['Broken or incomplete sets','Repairable units, cannibalised for spares','Replacement lines in an itemised BOQ']],
 'KRIYAAVID is an independent provider, not affiliated with ATL or AIM. Revival reuses what works before any new spend is proposed.'),
 'data-fx="atl-table"')
_fx_after_h2('kaushal-bodh/','Kaushal Bodh hours',
 _fx_table(['Std','Form of Work focus','Hours/year (planning guidance)','Evidence'],[
 ['Std 6','Life Forms, Machines &amp; Materials, Human Services — foundation projects','~110 hrs/yr across Std 6–8 planning guidance','Project portfolio and assessment'],
 ['Std 7','Deeper builds across the three Forms of Work','Included in the ~110 hrs/yr guidance','Test data, documentation, pitch'],
 ['Std 8','Capstone-style projects and Kaushal Mela preparation','Included in the ~110 hrs/yr guidance','Kaushal Mela exhibit and portfolio']],
 'Planning guidance only — confirm the current Kaushal Bodh circular (Skill-81/2025 in our evidence register) on the official CBSE Academic website before quoting hours to a board or inspection. Kaushal Bodh is Std 6–8 inside our Std 3–12 programme.'),
 'data-fx="kb-table"')
_fx_after_h2('composite-skill-lab/','The composite lab, room by room',
 _fx_table(['Sector','Std bands','Weekly period fit'],[
 ['Robotics and electronics','Std 3–12','Core lab periods every week'],
 ['Coding, CT &amp; AI','Std 3–8 scope, extending to Std 9–12 projects','Inside Maths/TWAU and lab periods as planned'],
 ['Kaushal Bodh','Std 6–8','Regular periods, ~110 hrs/yr planning guidance'],
 ['IoT and cybersecurity','Std 6–12','Project blocks with data and safety routines'],
 ['3D fabrication','Std 6–12','Supervised print queue inside project periods']],
 'Teacher model, in writing: a named trained teacher owns the timetable, leave cover is agreed before signing, and your faculty certify through KRIYAAVID internal L1–L3 levels so the lab never depends on one person.'),
 'data-fx="comp-table"')
# A8 FAQPage consolidation: one FAQPage per page; @graph (Organization/WebSite/
# Breadcrumb/Service) preserved intact, visible=schema verbatim.
_FX_FAQ_PAGES=0
for _root,_dirs,_files in os.walk(ROOT):
    if 'index.html' not in _files: continue
    _f=os.path.join(_root,'index.html'); _t=open(_f).read()
    if _t.count('"FAQPage"')<=1: continue
    _seen=set(); _entities=[]; _out=[]; _last=0
    for _m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',_t,re.S):
        _d=json.loads(_m.group(1))
        _nodes=_d.get('@graph') if isinstance(_d,dict) else None
        if _nodes is not None:
            _keep=[]
            for _n in _nodes:
                if _n.get('@type')=='FAQPage':
                    for _e in _n.get('mainEntity',[]):
                        if _e.get('name') not in _seen: _seen.add(_e.get('name')); _entities.append(_e)
                else: _keep.append(_n)
            _d['@graph']=_keep
            _rep='<script type="application/ld+json">'+json.dumps(_d,ensure_ascii=False)+'</script>'
        elif isinstance(_d,dict) and _d.get('@type')=='FAQPage':
            for _e in _d.get('mainEntity',[]):
                if _e.get('name') not in _seen: _seen.add(_e.get('name')); _entities.append(_e)
            _rep=''
        else:
            _rep=_m.group(0)
        _out.append(_t[_last:_m.start()]); _out.append(_rep); _last=_m.end()
    _out.append(_t[_last:]); _t2=''.join(_out)
    _merged='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":_entities},ensure_ascii=False)+'</script>'
    _t2=_t2.replace('</head>',_merged+'</head>',1)
    _slug=os.path.relpath(_root,ROOT)
    _fx_save('' if _slug=='.' else _slug+'/',_f,_t2); _FX_FAQ_PAGES+=1
# B: Lane1 24 links + Lane2 ~12 (deduped; absent-check inside _fx_link)
_FX_LINKS_LIST=[
('','iot-lab-for-schools/','IoT lab for schools: sensors, data and decisions'),
('composite-skill-lab/','how-to-choose-stem-lab-partner/','how to choose a STEM lab partner: the scorecard'),
('locations/bengaluru/','skill-lab-setup-for-schools/','skill lab setup and installation for Bengaluru schools'),
('locations/','best-composite-skill-lab-provider-bengaluru/','choosing a composite skill lab provider in Bengaluru'),
('','locations/bengaluru/','composite skill lab in Bengaluru'),
('atl-tinkering-lab/','locked-school-lab/','reviving a locked school lab'),
('composite-skill-lab-karnataka/','how-to-choose-stem-lab-partner/','vendor scorecard for Karnataka schools'),
('iot-lab-for-schools/','ai-ct-lab/','CT and AI curriculum for Std 3–8'),
('','stem-lab-for-schools/','STEM lab for schools in India'),
('stem-lab-for-schools/','iot-lab-for-schools/','IoT lab with sensors and data'),
('locations/bengaluru/','robotics-lab-for-schools/','robotics lab for Bengaluru schools'),
('composite-skill-lab/','school-lab-utilisation-timetable/','a timetable that keeps the lab used daily'),
('atl-tinkering-lab/','composite-skill-lab-equipment-list/','composite skill lab equipment list by zone'),
('catalog/','electronics-lab-for-schools/','electronics and embedded systems lab'),
('iot-lab-for-schools/','stem-kits-for-schools/','STEM toolkits students build with'),
('','cbse-composite-skill-lab-requirements/','CBSE composite skill lab requirements, explained'),
('','robotics-lab-vs-composite-skill-lab/','robotics lab vs composite skill lab'),
('locations/','iot-lab-for-schools/','IoT lab for schools'),
('composite-skill-lab-karnataka/','skill-lab-setup-for-schools/','lab setup, installation and AMC'),
('atl-tinkering-lab/','inspection-ready-skill-lab/','inspection-ready skill lab checklist'),
('locations/bengaluru/','how-to-choose-stem-lab-partner/','questions to ask any lab provider'),
('stem-lab-for-schools/','innovation-lab-for-schools/','innovation lab for schools'),
('catalog/','coding-curriculum-for-schools/','coding curriculum, level by level'),
('composite-skill-lab/','inspection-ready-skill-lab/','keeping the lab inspection-ready'),
('kaushal-bodh/','atl-vs-composite-skill-lab/','ATL vs composite skill lab for Kaushal Bodh schools'),
('stem-lab-for-schools/','atl-vs-composite-skill-lab/','ATL vs composite skill lab, compared'),
('composite-skill-lab-cost/','how-to-choose-stem-lab-partner/','how to choose a STEM lab partner before comparing cost'),
('composite-skill-lab/','stem-lab-for-schools/','STEM lab for schools in India, Std 3–12'),
('locations/bengaluru/','stem-lab-for-schools/','STEM lab planning for Bengaluru schools'),
('atl-tinkering-lab/','skill-lab-setup-for-schools/','skill lab setup steps after an ATL audit'),
('atl-vs-composite-skill-lab/','kaushal-bodh/','Kaushal Bodh Std 6–8 inside the composite lab'),
('composite-skill-lab-vendor-checklist/','kaushal-bodh/','Kaushal Bodh questions for any vendor'),
('composite-skill-lab-karnataka/','composite-skill-lab-cost/','composite skill lab cost drivers for Karnataka schools'),
('locations/','composite-skill-lab-cost/','composite skill lab cost in India'),
]
for _s,_tg,_a in _FX_LINKS_LIST: _fx_link(_s,_tg,_a)
print('fix-all links added',_FX_LINKS[0],'skipped-existing',_FX_LINKS[1],'faq-consolidated-pages',_FX_FAQ_PAGES)

# B2 thin-page unique sections (Lane1 fix list B; privacy exempt)
def _fx_sec(kicker,h,paras,rel='../'):
    return ('<section><div class="kicker reveal">'+kicker+'</div><h2 class="reveal">'+h+'</h2>'
      +''.join(f'<p class="lead reveal">{p}</p>' for p in paras)+'</section>')
_fx_section('csr-partners/',_fx_sec('For sponsors','How a funded lab is governed and reported',[
 'A CSR-funded composite skill lab needs the same discipline as a school-funded one, plus sponsor-grade reporting. Before money moves, the school, sponsor and KRIYAAVID agree in writing: which Std 3–12 bands and sections the lab serves, the weekly timetable it must hold, who owns consumables and repairs after year one, and what evidence the sponsor receives each month.',
 'Reporting follows utilisation, not inauguration photos. The monthly pack shows lab periods held versus timetabled, student products and pitches by band, teacher certification progress (KRIYAAVID internal L1–L3), kit health and repairs, and one honest page of what did not work. Sponsors can audit the room against the itemised BOQ they funded, line by line.',
 'Governance stays simple: the school owns the timetable and the students, the sponsor funds agreed scope, and KRIYAAVID runs lab, toolkits, curriculum and trained teachers as one system. Pricing is contact-for-price by scope — email <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> — and no outcome, ranking or affiliation is promised in return for funding. Office: Bengaluru, Karnataka, India.']),
 'data-fx="csr-sec"')
_fx_section('makerspace-manager/',_fx_sec('My Lab, weekly','What My Lab tracks, and who uses it every week',[
 'My Lab is the operating layer of the composite skill lab: bench and machine booking, kit inventory by tray, the weekly timetable by section, and a build log for every team. A teacher reserving Tuesday\'s Std 7 period sees which benches are free, which kits are complete, and which machines need safety certification before students touch them.',
 'Students log each build step with photos, code versions and test results, so a project interrupted by a holiday resumes from evidence, not memory. The coordinator sees utilisation — periods held versus timetabled — and the principal sees which bands shipped products, which teams are stuck, and what the term showcase will hold, without extra registers.',
 'Inventory is audited termly against the same list: missing sensors, dead batteries and consumables appear as a short reorder list, not a surprise during inspection. My Lab supports the <a href="../composite-skill-lab/">composite skill lab</a> Std 3–12; it does not replace trained teachers, and pricing is contact-for-price: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.']),
 'data-fx="maker-sec"')
_fx_section('incubation/',_fx_sec('Product pathway','From first build to student product and pitch, by Std band',[
 'Incubation at KRIYAAVID is a pathway inside the normal timetable, not an after-school club for a few students. Std 3–5 explore making and simple circuits and present show-and-tell builds. Std 6–8 run Kaushal Bodh and CT &amp; AI projects across the three Forms of Work, documenting tests and pitching to classmates. Std 9–10 prototype solutions to real school and neighbourhood problems with data to defend them. Std 11–12 build capstone products, mentor juniors on pitch days, and assemble portfolios for future pathways.',
 'Each term ends with a Student Product + Pitch Day: teams demonstrate a working device, explain one failure and the fix, and answer questions from teachers and parents. Assessment rewards evidence — test data, documentation, iteration — over decoration. Illustrative media is labelled as such; we never present stock or generated students as our own.',
 'The pathway runs in the <a href="../composite-skill-lab/">composite skill lab</a> with trained teachers, Std 3–12, CBSE, ICSE and State Board. Contact for price: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>. Office: Bengaluru, Karnataka, India.']),
 'data-fx="incu-sec"')
_fx_section('faq/',_fx_sec('Buyer questions','The questions principals ask before signing',[
 'What decides composite skill lab cost? Five drivers — room size, sectors, sections per grade, existing kits and teacher model — plus annual consumables, quoted as an itemised BOQ. See <a href="../composite-skill-lab-cost/">composite skill lab cost in India</a>; there is no honest fixed package price, so contact for price.',
 'What is the CBSE composite skill lab deadline? Planning guidance for existing affiliated schools points to 22 August 2027 for a 600 sq ft lab, or 2×400 sq ft where the framework allows — confirm the current circular for your category. Our <a href="../cbse-composite-skill-lab-requirements/">CBSE requirements guide</a> explains space, sectors and teachers together.',
 'ATL or composite skill lab? An ATL is a government innovation programme space; a composite skill lab is the curriculum-mapped Std 3–12 lab. Many schools revive the first inside the second — compare on <a href="../atl-vs-composite-skill-lab/">ATL vs composite skill lab</a>. KRIYAAVID is independent and claims no ATL, AIM or CBSE affiliation. More answers: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.']),
 'data-fx="faq-sec"')
_fx_section('about/',_fx_sec('Entity facts','KRIYAAVID, stated plainly',[
 'KRIYAAVID | STEM &amp; Robotics — BUILD THE FUTURE — builds and runs composite skill labs for Std 3–12 schools in India: lab setup, STEM toolkits, curriculum and trained teachers as one system, so robotics, coding, AI, IoT, electronics, cybersecurity and 3D printing run in weekly timetable periods instead of a locked room.',
 'We serve CBSE, ICSE and State Board schools, including Kaushal Bodh implementation for Std 6–8 and CT &amp; AI for Std 3–8 inside the Std 3–12 programme. Office: Bengaluru, Karnataka, India (city-only; we do not publish a street address). Hours: 12:00 AM–11:30 PM daily. Contact: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>, Instagram @kriyaavid. Pricing is contact-for-price, quoted by scope drivers in an itemised BOQ.',
 'KRIYAAVID is an independent provider. We claim no ATL, AIM or CBSE affiliation, no AR/VR offer, and no ranking or result we cannot show. Founder contact: Pavan H P, Co-founder. Start with a <a href="../free-skill-lab-demo/">free 20-minute principal demo</a>.']),
 'data-fx="about-sec"')
# B3 watch pages: decision/revival/mapping/differentiation sections
_fx_section('robotics-lab-vs-composite-skill-lab/',_fx_sec('Decision table','Choose by school goal, not by brochure',[
 'If the goal is one strong robotics club, a robotics-only lab can be enough. If the goal is every Std 3–12 section building every week — Kaushal Bodh Std 6–8, CT &amp; AI Std 3–8, electives and capstones above — the composite skill lab carries more timetable load per room. Budget shape matters too: robotics-only concentrates spend in kits; composite spreads it across sectors, curriculum and the teacher model that keeps periods running.',
 'Ask both options the same questions: who teaches when the one trained teacher leaves, what evidence reaches the principal monthly, and what consumables cost in year two. Our <a href="../how-to-choose-stem-lab-partner/">vendor scorecard</a> weights those answers. Contact for price: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.']),
 'data-fx="robvs-sec"')
_fx_section('locked-school-lab/',_fx_sec('Revival audit','The locked-lab revival checklist, in order',[
 'Step one is inventory: every kit opened, tested and sorted into working, repairable and dead — most locked labs already own more than the register admits. Step two is ownership: one named teacher owns the timetable slot, with leave cover agreed, while faculty certify through KRIYAAVID internal L1–L3 levels. Step three is the timetable itself: weekly periods by Std band, spread across the week so one absence cannot cancel the lab.',
 'Only after those three steps do we propose buying anything, and only against proven gaps in an itemised BOQ. Utilisation is then reported honestly — periods held divided by periods timetabled — in the monthly evidence pack. See the <a href="../school-lab-utilisation-timetable/">sample timetable logic</a> and contact <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> for price.']),
 'data-fx="locked-sec"')
_fx_section('composite-skill-lab-icse-state-board/',_fx_sec('Board mapping','How the same lab maps differently by board',[
 'The room and toolkits stay constant; the curriculum map changes. CBSE schools plan around Kaushal Bodh Std 6–8 and CT &amp; AI Std 3–8 guidance. ICSE schools map lab projects to computer applications, science practical skills and SUPW-style productive work where applicable, with assessment evidence formatted for school records. State Board schools align builds to state textbook units and language of instruction, sequencing projects so lab periods reinforce — never compete with — board examination preparation in Std 10 and 12.',
 'In every board the operating model is identical: weekly timetabled periods Std 3–12, a named trained teacher, consumables planned annually, and monthly evidence for the principal. Tell us your board, sections and room, and the map is written for your school before any quote: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>, contact for price.']),
 'data-fx="icse-sec"')
_fx_section('fabbay-fabrication-lab/',_fx_sec('Fabrication workflow','FabBay is a workflow, not a printer shelf',[
 'FabBay organises fabrication as a production workflow students can run: design in CAD, slice and queue prints with teacher approval, post-process safely, and document material use per team. Ventilation, filament storage and a supervised print queue are planned into the room, and failed prints become data — students log why a part warped, split or detached before reprinting.',
 'That workflow is what separates FabBay from a standalone <a href="../3d-printing-lab-for-schools/">3D printing lab setup</a>: the printer is one station inside a design-to-product pipeline serving Std 6–12 project periods. Safety rules are explicit — no unattended printing, hot-end handling only after certification, tools on a shadow board. Contact for price: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.']),
 'data-fx="fabbay-sec"')
# B4 sector template-breakers: unique project sequence + equipment/safety + assessment
_FX_SECTOR={
'ai-lab-for-schools/':('AI project sequence','From data to a decision students can defend',
 'Std 6–8 students start by collecting and cleaning small datasets — plant growth, classroom temperature, step counts — and learn that model quality begins with honest data. Std 9–10 train simple classifiers, test them against new data, and write down where the model fails. Std 11–12 build an applied AI capstone, such as a vision-assisted sorting or attendance-support prototype, and defend its limits in the pitch.',
 'Equipment is deliberately ordinary: laptops or tablets, camera modules and sensor kits shared with the IoT zone, so AI periods run inside the composite lab timetable. Safety here is data safety — no student faces or personal data in training sets without school-approved consent rules, and every project states what the system must never decide alone.',
 'Assessment artefact: a model card for every project — data source, accuracy on test data, known failure cases, and the human decision that stays human. That card, not a demo video, is what the principal sees in the evidence pack.'),
'cybersecurity-for-students/':('Cybersecurity sequence','Defence habits before hacking headlines',
 'Std 6–8 begin with passwords, phishing recognition and safe sharing, practised on school-managed accounts and simulated messages — never real credentials. Std 9–10 study how networks, encryption and access control actually work, then audit a mock school network diagram for weak points. Std 11–12 run supervised capture-the-flag style challenges inside an isolated lab network and write an incident-response plan for a fictional school.',
 'Equipment is a closed lab network segment, teacher-controlled challenge machines and printed scenario cards; nothing connects student exercises to the school\'s live systems. The safety rule is absolute: techniques are taught for defence and authorised testing only, inside the lab, under a trained teacher.',
 'Assessment artefact: a one-page security audit of the mock network — findings, severity, fixes — presented like a professional report. Students leave able to protect themselves and explain risk to adults, which is the point for a school.'),
'coding-curriculum-for-schools/':('Coding sequence','Blocks to Python to shipped products',
 'Std 3–5 code with blocks and unplugged computational-thinking games: sequencing, loops and debugging as play. Std 6–8 move to Python through devices that sense and respond, so every concept ends in a working build. Std 9–10 add data handling, functions and version habits on team projects. Std 11–12 ship a capstone application or embedded product with documentation another student can maintain.',
 'Equipment is shared laptops or tablets plus the same toolkit benches used for robotics and electronics, so code is tested on hardware weekly, not only on screen. Safety is digital: school-managed accounts, no personal data in projects, and code review as a classroom habit.',
 'Assessment artefact: a runnable project with a README — what it does, how to run it, one bug found and fixed. Teachers assess the artefact and the explanation together, band by band Std 3–12.'),
'electronics-lab-for-schools/':('Electronics sequence','Circuits students can measure, not just assemble',
 'Std 3–5 build simple circuits — light, buzz, switch — and learn to predict before connecting. Std 6–8 use breadboards, sensors and microcontrollers, measuring voltage and current instead of guessing. Std 9–10 design PCB-ready circuits, solder under supervision, and debug with a multimeter methodically. Std 11–12 complete embedded capstones that combine sensing, control and a presentable enclosure.',
 'Equipment zones separate low-voltage bench work from supervised soldering, with tool shadow boards, component trays labelled by value, and a strict no-mains rule for student benches. Every session starts with the same safety check and ends with kits reset for the next section.',
 'Assessment artefact: a measured circuit report — schematic, expected values, measured values, and the discrepancy explained. That habit, repeated termly, is what turns electronics from kit assembly into engineering.'),
'drone-lab-for-schools/':('Drone sequence','Flight physics first, flying second',
 'Std 6–8 start on the ground: lift, thrust, stability and simulator practice before any real flight. Std 9–10 fly supervised indoor patterns, log battery and motor data, and complete a payload or camera task. Std 11–12 plan a mission — survey, mapping or delivery simulation — with a written flight plan, risk assessment and data product at the end.',
 'Equipment is guarded indoor trainers first, with propeller guards, battery charging in a fire-safe station, and a marked flight cage or netted zone. Outdoor flying happens only where school permission and local rules allow, under a trained teacher; no student flies over people, ever.',
 'Assessment artefact: the flight log and mission report — plan, telemetry, incidents, fixes. Principals see discipline and data, not just a drone in the air.'),
'3d-printing-lab-for-schools/':('3D printing sequence','Design, print, measure, redesign',
 'Std 6–8 design simple parts in CAD — keychains, brackets, enclosures — and learn tolerance by measuring what actually printed. Std 9–10 print functional components for robotics and IoT projects, iterating when parts fail fit or strength tests. Std 11–12 run small production batches for capstone products, costing material and time per part in their documentation.',
 'Equipment planning covers ventilated printer placement, filament storage away from humidity, a supervised print queue and post-processing tools with eye protection. No unattended printing; hot-end and scraper handling only after teacher certification.',
 'Assessment artefact: the iteration record — CAD version, print settings, measured result, design change. A shelf of perfect prints teaches less than one honest failure log, so we assess the log.'),
'iot-lab-for-schools/':('IoT sequence','Sensors, data and decisions',
 'Std 6–8 connect single sensors — temperature, moisture, light — and graph a week of honest data. Std 9–10 build multi-sensor nodes that send data to a dashboard and trigger an action, such as irrigation or alerts. Std 11–12 design a complete IoT system for a real school problem, with power budget, data retention rules and a maintenance plan.',
 'Equipment is sensor kits, microcontroller boards and a school-approved network segment; student devices never join administrative networks. Safety includes data ethics: what is sensed, who sees it, and how long it is kept are written into every project brief.',
 'Assessment artefact: a data story — chart, insight, decision taken, and what the data could not prove. That is the difference between an IoT demo and an IoT education.'),
}
for _slug,(_k,_h,_p1,_p2,_p3) in _FX_SECTOR.items():
    _fx_section(_slug,_fx_sec(_k,_h,[_p1,_p2,_p3]),'data-fx="sector-'+_slug.split('/')[0]+'"')
print('fix-all sections done, changed so far',len(_FX_CHANGED))

# C evidence sections on owning pages (Lane3 plan; SAMPLE/summary-labelled, no new URLs)
_fx_section('school-lab-utilisation-timetable/',
 '<section id="sample-timetable-std-3-12"><div class="kicker reveal">SAMPLE — planning illustration only</div>'
 '<h2 class="reveal">Sample timetable, Std 3–12</h2>'
 '<p class="lead reveal"><strong>SAMPLE — planning illustration only.</strong> This is not a real school\'s timetable and not a guarantee of periods. Your final timetable is built with your principal and coordinator around your bell schedule, sections, room and board requirements. Scope: KRIYAAVID Std 3–12; Kaushal Bodh Std 6–8 (~110 hrs/yr planning guidance); CT &amp; AI Std 3–8 (Std 3–5 ~50 hrs/yr, Std 6–8 ~100 hrs/yr planning guidance); Std 9–12 skill electives and product work. Verify current circulars before quoting hours.</p>'
 +_fx_table(['Band','SAMPLE lab periods / week / section','What happens'],[
 ['Std 3–5','1 single lab period + CT &amp; AI largely unplugged inside Maths/TWAU as per school plan','Making, patterns, sequencing, simple kits with close supervision'],
 ['Std 6–8','2 double periods (Kaushal Bodh planning) + CT &amp; AI periods as per school plan','Forms-of-work projects, build–test–document, portfolio, pitch'],
 ['Std 9–10','1 double period','Skill-elective and project work, prototyping, presentation'],
 ['Std 11–12','1 double period or club/project block by school choice','Advanced products, pitch, mentoring juniors']],
 'SAMPLE maths check: 2 double periods a week across ~40 teaching weeks is about 160 periods a year — the shape behind the ~110 hrs/yr Kaushal Bodh planning guidance. Audit logic: every section appears, prime time is spread across the week, changeover and reset are built in, a trained teacher owns each slot with agreed cover, and utilisation is reported as periods held divided by periods timetabled. Is this your timetable? No — it is a sample we map onto your sections in a free 20-minute demo: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>, contact for price.')
 +'</section>','data-fx="ev-timetable"')
_fx_section('lab-that-actually-runs/',
 '<section id="sample-principal-evidence-pack"><div class="kicker reveal">SAMPLE FORMAT ONLY</div>'
 '<h2 class="reveal">Sample Principal Evidence Pack</h2>'
 '<p class="lead reveal"><strong>SAMPLE FORMAT ONLY — not a real school, not real students, not real results.</strong> The pack exists so a principal never has to ask whether the lab ran. Every month it answers five questions with artefacts, in the same format, whether the month was strong or weak.</p>'
 +_fx_table(['Pack section','What it contains','SAMPLE cell'],[
 ['Utilisation','Lab periods held vs timetabled, by Std band','[SAMPLE] Held __ / timetabled __'],
 ['Student products','Working builds photographed and labelled by band','[SAMPLE] Std 7 team device + test note'],
 ['Pitch and assessment','Pitch scores, model/circuit/data artefacts','[SAMPLE] Rubric summary, no student names published'],
 ['Teacher log','Sessions run, certification progress L1–L3, cover used','[SAMPLE] Named teacher + leave-cover note'],
 ['Principal summary','What worked, what failed, repairs and next month','[SAMPLE] One honest page, signed and dated']],
 'Blank cover fields on every real pack: school, month, bands served, named teacher, utilisation fraction. No pack is published publicly without the school\'s permission, and illustrative media is always labelled. See the format live in a free 20-minute demo — <a href="../free-skill-lab-demo/">book the demo</a> or email <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>. Contact for price.')
 +'</section>','data-fx="ev-pack"')
_fx_section('inspection-ready-skill-lab/',
 '<section id="lab-safety-sop-summary"><div class="kicker reveal">Summary — school policy prevails</div>'
 '<h2 class="reveal">Lab safety SOP summary</h2>'
 '<p class="lead reveal"><strong>Summary only.</strong> Your school\'s safety policy and equipment manufacturers\' instructions always prevail over this summary. The final SOP is agreed with your school before the first student period and displayed in the lab.</p>'
 '<ul class="lead reveal">'
 '<li><strong>Readiness gate:</strong> room layout, storage, charging station and first-aid point checked and signed off before students enter.</li>'
 '<li><strong>Every session:</strong> teacher safety brief, kit count out, supervised tool use, kit count in, bench reset, fault log updated.</li>'
 '<li><strong>Red lines:</strong> no mains-voltage student benches; soldering and fabrication only supervised after certification; no unattended 3D printing; no drone flight over people; batteries charged only at the designated station.</li>'
 '<li><strong>Incidents:</strong> stop, make safe, inform the school in-charge the same day, record in the log — no silent repairs.</li></ul>'
 '<p class="reveal">Safety routines are part of inspection readiness, alongside layout, equipment list, curriculum map and student evidence. Questions: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>. Std 3–12, contact for price.</p></section>',
 'data-fx="ev-sop"')
_fx_section('how-to-choose-stem-lab-partner/',
 '<section id="vendor-scorecard-printable"><div class="kicker reveal">Printable tool — score every vendor</div>'
 '<h2 class="reveal">Vendor scorecard out of 100</h2>'
 '<p class="lead reveal">Print this table and score every vendor — including KRIYAAVID — on evidence shown, not promises made. A vendor who cannot produce the document scores zero on that line.</p>'
 +_fx_table(['Criterion','Weight','Evidence to demand'],[
 ['Curriculum map Std 3–12','25','Band-wise projects, Kaushal Bodh Std 6–8 and CT &amp; AI Std 3–8 scope stated correctly'],
 ['Teacher model','20','Named teacher, leave cover, certification path for your faculty'],
 ['Itemised BOQ and 3-year cost','15','Line-by-line quote, consumables and support years two and three'],
 ['Room layout and safety','15','Zone plan for your room, storage, charging, safety SOP summary'],
 ['Weekly utilisation evidence','15','Sample timetable and monthly evidence-pack format'],
 ['Support, repair and exit terms','10','Response commitments, ownership of kits, exit conditions in writing']],
 'Red flags: one fixed price for every school, no named teacher, affiliation claims without documents, results or reviews that cannot be verified, and pressure to sign before the 12-document checklist is complete. KRIYAAVID, Bengaluru, Karnataka, India — contact for price: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.')
 +'</section>','data-fx="ev-scorecard"')
_fx_section('free-skill-lab-demo/',
 '<section id="20-minute-demo-agenda"><div class="kicker reveal">What actually happens</div>'
 '<h2 class="reveal">The 20-minute demo agenda</h2>'
 '<p class="lead reveal">A working session, not a sales slideshow. Ideal attendees: principal plus the coordinator who owns timetable or skill subjects; a lab teacher is welcome. Bring sections per Std, bell schedule and room size if known — nothing else.</p>'
 +_fx_table(['Time','Minutes','What happens'],[
 ['0:00–2:00','2','Your constraint first: sections, timetable pressure, room, board, deadline'],
 ['2:00–6:00','4','Timetable maths: SAMPLE Std 3–12 pattern mapped to your sections'],
 ['6:00–10:00','4','Watch it work: one student product journey, illustrative media labelled'],
 ['10:00–14:00','4','Evidence and teachers: SAMPLE evidence pack, utilisation, training, safety'],
 ['14:00–17:00','3','Scope and cost drivers in writing; contact-for-price quote inputs'],
 ['17:00–20:00','3','Your questions and one dated next step — or a clear no, respected']],
 'Afterwards you keep the demo notes, SAMPLE timetable and evidence-pack format, the vendor scorecard and the written scope outline. Honesty lines: KRIYAAVID is independent with no ATL/AIM/CBSE affiliation, no AR/VR offer, and pricing is contact-for-price — <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>. Hours 12:00 AM–11:30 PM daily, Bengaluru, Karnataka, India.')
 +'</section>','data-fx="ev-demo"')
_fx_section('composite-skill-lab/',
 '<section id="curriculum-map-outline-std-3-12"><div class="kicker reveal">Outline — verify circulars</div>'
 '<h2 class="reveal">Curriculum map outline, Std 3–12</h2>'
 '<p class="lead reveal"><strong>Outline only.</strong> Circular references below are planning anchors from our evidence register — verify the current circular on the official CBSE Academic website before approving space, hours or spend. KRIYAAVID is independent and claims no CBSE, ATL or AIM affiliation.</p>'
 +_fx_table(['Anchor','Scope in this outline','Band fit'],[
 ['Kaushal Bodh (Skill-81/2025)','Three Forms of Work, ~110 hrs/yr planning guidance','Std 6–8 inside Std 3–12'],
 ['Composite Skill Lab (Skill-75/2024, Skill-13/2026)','600 sq ft or 2×400 sq ft planning, 22 Aug 2027 guidance','Room planning, Std 6–12 scope'],
 ['CT &amp; AI (Acad-15/2026)','Std 3–5 ~50 hrs/yr, Std 6–8 ~100 hrs/yr planning guidance','Std 3–8 inside Std 3–12'],
 ['Electives and capstones','Skill electives, product and pitch work','Std 9–12, no mandate claim']],
 'Band map: Std 3–5 making, patterns and simple circuits; Std 6–8 Kaushal Bodh projects plus CT &amp; AI builds; Std 9–12 electives, IoT/AI systems and capstone products with pitch. The full map for your board and sections is written before any quote — <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>, contact for price.')
 +'</section>','data-fx="ev-curriculum"')
# Evidence inbound links from money pages (anchor links)
_FX_EV_LINKS=[
('composite-skill-lab/','school-lab-utilisation-timetable/#sample-timetable-std-3-12','sample timetable Std 3–12'),
('kaushal-bodh/','school-lab-utilisation-timetable/#sample-timetable-std-3-12','sample Kaushal Bodh timetable'),
('lab-that-actually-runs/','school-lab-utilisation-timetable/#sample-timetable-std-3-12','sample weekly timetable'),
('locations/bengaluru/','school-lab-utilisation-timetable/#sample-timetable-std-3-12','sample timetable for Bengaluru schools'),
('composite-skill-lab/','lab-that-actually-runs/#sample-principal-evidence-pack','sample Principal Evidence Pack'),
('how-to-choose-stem-lab-partner/','lab-that-actually-runs/#sample-principal-evidence-pack','sample evidence pack format'),
('inspection-ready-skill-lab/','lab-that-actually-runs/#sample-principal-evidence-pack','monthly evidence pack sample'),
('skill-lab-setup-for-schools/','inspection-ready-skill-lab/#lab-safety-sop-summary','lab safety SOP summary'),
('composite-skill-lab-equipment-list/','inspection-ready-skill-lab/#lab-safety-sop-summary','safety SOP summary'),
('composite-skill-lab-vendor-checklist/','how-to-choose-stem-lab-partner/#vendor-scorecard-printable','printable vendor scorecard out of 100'),
('composite-skill-lab-cost/','how-to-choose-stem-lab-partner/#vendor-scorecard-printable','vendor scorecard before comparing quotes'),
('atl-vs-composite-skill-lab/','how-to-choose-stem-lab-partner/#vendor-scorecard-printable','scorecard for ATL and composite vendors'),
('composite-skill-lab/','free-skill-lab-demo/#20-minute-demo-agenda','20-minute demo agenda'),
('locations/bengaluru/','free-skill-lab-demo/#20-minute-demo-agenda','what the 20-minute demo covers'),
('best-composite-skill-lab-provider-bengaluru/','free-skill-lab-demo/#20-minute-demo-agenda','20-minute demo agenda'),
('kaushal-bodh/','composite-skill-lab/#curriculum-map-outline-std-3-12','curriculum map outline Std 3–12'),
('ai-ct-lab/','composite-skill-lab/#curriculum-map-outline-std-3-12','CT &amp; AI inside the curriculum map'),
('coding-curriculum-for-schools/','composite-skill-lab/#curriculum-map-outline-std-3-12','curriculum map outline'),
('cbse-composite-skill-lab-requirements/','composite-skill-lab/#curriculum-map-outline-std-3-12','curriculum map outline and circular anchors'),
]
for _s,_tg,_a in _FX_EV_LINKS: _fx_link(_s,_tg,_a)
_fx_link('seo/','composite-skill-lab-chandigarh/','composite skill lab support for Chandigarh schools')
# E sitemap lastmod: changed pages only, still 51 canonical
_sm=open(ROOT+'/sitemap.xml').read()
for _slug in sorted(_FX_CHANGED):
    _sm=re.sub(r'(<loc>'+re.escape(BASE)+'/'+re.escape(_slug)+r'</loc><lastmod>)[^<]+',r'\g<1>2026-12-22',_sm)
open(ROOT+'/sitemap.xml','w').write(_sm)
print('fix-all changed pages',len(_FX_CHANGED),sorted(_FX_CHANGED))

# --- ATL + Composite top-position batch 2026-12-22 (boss 02:58 IST) ---
# P0 truth fix: ATL cannot convert/count as composite lab. Numbers/sector/
# sources blocks, provider entity, geo link tree, L1 internal links, FAQ sync.
# Legitimate organic, zero spend, Std 3-12, Bengaluru, contact-for-price,
# no ATL/AIM/CBSE affiliation, no superlative/invented facts.
_AC_CHANGED=set(); _AC_LINKS=[0,0]
def _ac_save(slug,_f,_t):
    open(_f,'w').write(_t); _AC_CHANGED.add(slug)
def _ac_section(slug,html,marker):
    _f,_t=_fx_load(slug)
    if marker in _t: return
    assert '</main>' in _t,slug
    _t=_t.replace('</main>','<!--'+marker+'-->'+html+'</main>',1); _ac_save(slug,_f,_t)
def _ac_replace(slug,pairs):
    _f,_t=_fx_load(slug); _n=0
    for _a,_b in pairs:
        if _a in _t: _t=_t.replace(_a,_b); _n+=1
    if _n: _ac_save(slug,_f,_t)
    return _n
def _ac_link(src,target,anchor):
    _f,_t=_fx_load(src)
    _rel='../'*(src.count('/')) if src else './'
    _href=f'{_rel}{target}'
    if f'href="{_href}">{anchor}<' in _t:
        _AC_LINKS[1]+=1; return
    _p=f'<p class="reveal">Related: <a href="{_href}">{anchor}</a>.</p>'
    _t=_t.replace('</main>',_p+'</main>',1); _ac_save(src,_f,_t); _AC_LINKS[0]+=1
def _ac_faq(slug,qa,marker):
    _f,_t=_fx_load(slug)
    if marker in _t: return
    _vis=('<section class="reveal"><div class="kicker">Questions, answered straight</div>'
      '<h2>More principal questions.</h2>'
      +''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in qa)+'</section>')
    _t=_t.replace('</main>','<!--'+marker+'-->'+_vis+'</main>',1)
    # merge into FAQPage schema, dedupe by question, visible=schema verbatim
    _done=[False]
    def _merge(_m):
        try: _d=json.loads(_m.group(1))
        except Exception: return _m.group(0)
        _nodes=_d.get('@graph') if isinstance(_d,dict) else None
        _targets=[]
        if _nodes is not None:
            _targets=[_n for _n in _nodes if _n.get('@type')=='FAQPage']
        elif isinstance(_d,dict) and _d.get('@type')=='FAQPage':
            _targets=[_d]
        if not _targets: return _m.group(0)
        _ent=_targets[0].setdefault('mainEntity',[])
        _have={_e.get('name') for _e in _ent}
        for _q,_a in qa:
            if _q not in _have:
                _ent.append({"@type":"Question","name":_q,"acceptedAnswer":{"@type":"Answer","text":_a}})
        _done[0]=True
        return '<script type="application/ld+json">'+json.dumps(_d,ensure_ascii=False)+'</script>'
    _t=re.sub(r'<script type="application/ld\+json">(.*?)</script>',_merge,_t,flags=re.S)
    if not _done[0]:
        _sch='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qa]},ensure_ascii=False)+'</script>'
        _t=_t.replace('</head>',_sch+'</head>',1)
    _ac_save(slug,_f,_t)
def _ac_sec(kicker,h,paras):
    return ('<section><div class="kicker reveal">'+kicker+'</div><h2 class="reveal">'+h+'</h2>'
      +''.join(f'<p class="lead reveal">{p}</p>' for p in paras)+'</section>')

# P0 truth replacements (atl-vs page + llms)
_AC_P0=[
('Many schools run one room for both purposes with a shared timetable, kits and trained teachers. KRIYAAVID supports both, without claiming government affiliation.',
 'Guideline summaries are explicit: an ATL cannot be converted into or counted as a composite skill lab. Its tools can support selected skill subjects, but the composite lab needs its own planned space, sector coverage and timetable. KRIYAAVID supports both honestly, without claiming government affiliation.'),
('ATL or composite lab — or one room for both?',
 'ATL or composite lab — can one replace the other?'),
('One well-run room can serve tinkering and composite curriculum together with a shared timetable and trained teachers.',
 'No. An ATL cannot be converted into or counted as a composite skill lab; plan the composite space separately and reuse ATL tools for relevant skill subjects.'),
('Can one room serve both ATL and composite purposes?','Can one room serve both ATL and composite purposes?'),
('Yes, with one timetable, shared kit zones and trained teachers mapping projects to both tinkering goals and composite curriculum themes.',
 'Not as compliance. One team and overlapping equipment can serve both programmes, but the composite lab needs its own planned space and sector coverage. Anyone promising one-room compliance should show you the circular line that allows it.'),
('Audit the ATL room and kits, map Std 3–12 curriculum onto it, and fill gaps through an itemised BOQ. Start with a free online demo.',
 'Audit the ATL kits, map which tools support which skill subjects, then plan the composite space separately and fill gaps through an itemised BOQ. Start with a free online demo.'),
('Many schools meet both with one room, shared zones and one timetable — confirm the current circular for your school.',
 'Reuse ATL tools for relevant subjects, but plan the composite lab separately — confirm the current circular for your school.'),
('which is why many schools run one well-managed room for both, with a shared timetable, zoned kits and trained teachers. KRIYAAVID supports both models and claims no government affiliation.',
 'which is why the honest plan is shared learning and overlapping equipment, with separate compliance: an ATL cannot be converted into or counted as a composite skill lab. KRIYAAVID supports both models and claims no government affiliation.'),
('Audit and map composite curriculum onto the ATL room','Audit ATL tools; plan composite space separately'),
('programme, curriculum, space, teachers, one room for both','programme, curriculum, space, teachers, transition steps'),
('Shared space may work if requirements genuinely overlap.','Guideline summaries say an ATL cannot be converted into or counted as a composite skill lab, so plan the composite space separately.'),
]
print('ac p0 replacements',_ac_replace('atl-vs-composite-skill-lab/',_AC_P0))
for _fn in ('llms.txt','llms-full.txt'):
    _p=ROOT+'/'+_fn
    if os.path.exists(_p):
        _t=open(_p).read(); _o=_t
        for _a,_b in _AC_P0: _t=_t.replace(_a,_b)
        if _t!=_o: open(_p,'w').write(_t); _AC_CHANGED.add(_fn)
# home anchor mismatch fix
_ac_replace('',[('ATL vs composite skill lab →','ATL tinkering lab support for schools →')])

# Shared blocks
_AC_NUMBERS=_fx_table(['Requirement','What CBSE guidance says'],[
 ['Deadline','Existing CBSE schools: 22 August 2027. Fresh affiliation: lab before affiliation (Circular Skill-13/2026; verify current circular)'],
 ['Room','One room of at least 600 sq ft for Std 6–12, or two rooms of at least 400 sq ft split Std 6–10 and Std 11–12'],
 ['Batch','Safe practical work for about 25–40 students'],
 ['Subjects','At least three skill subjects, together covering all three forms of work'],
 ['Time','About 110 hours of skill education a year in Classes VI–VIII inside the timetable (CBSE Circular Skill-81/2025 annexure; the three Kaushal Bodh projects are about 30 hours each)'],
 ['Equipment','CBSE tool lists are suggestive — adopted to your readiness and chosen sectors, not copied blindly'],
 ['KRIYAAVID scope','Std 3–12 programme (CBSE mandate scope is Std 6–12) · lab + toolkits + curriculum + trained teachers · contact for price: kriyaavid@gmail.com']],
 'Planning guidance only — verify Circulars Skill-75/2024 and Skill-13/2026 on the official CBSE website before approving space or spend. KRIYAAVID is independent, not CBSE-affiliated.')
_AC_SECTORS=_fx_table(['Form of work','Sectors to choose from','What students do'],[
 ['Working with Life Forms','Agriculture &amp; Gardening · Food Production','Grow, measure, process and present real food and plant systems'],
 ['Working with Machines &amp; Materials','Electronics &amp; Mechatronics · IT/ITeS · AI Integration · Automotive · Apparel · Shaping Materials · AVGC &amp; Media','Build devices, code systems, fabricate parts and create media products'],
 ['Working in Human Services','Healthcare · Retail · Beauty &amp; Wellness · Banking &amp; Finance · Tourism &amp; Hospitality','Design services people actually use, with data and presentation']],
 'Choose at least three subjects covering all three forms of work, fitted to your local context and the teachers you can staff weekly. Sector names follow CBSE guideline summaries — verify against the current guidelines booklet. See the <a href="../composite-skill-lab-equipment-list/">equipment list by zone</a> and the <a href="../composite-skill-lab-vendor-checklist/">12-document vendor checklist</a> before approving any BOQ.')
_AC_SOURCES=_ac_sec('Verify at source','Sources principals can verify',[
 'CBSE Circular Skill-75/2024 and Circular Skill-13/2026 set the composite skill lab direction and the 22 August 2027 timeline for existing affiliated schools; the CBSE <em>Guidelines for Setting Up Composite Skill Lab in Schools</em> booklet covers room, furniture, safety and suggestive tool lists. For Atal Tinkering Labs, the Atal Innovation Mission (aim.gov.in) publishes programme guidelines and equipment lists. Always cross-check the current circular before signing — KRIYAAVID claims no CBSE, ATL or AIM affiliation. Updated: 22 December 2026.'])

# ATL page blocks
_ac_section('atl-tinkering-lab/',_ac_sec('ATL, explained plainly','What is an Atal Tinkering Lab — and what KRIYAAVID does (and does not) do',[
 'An Atal Tinkering Lab (ATL) is a school innovation workspace under the Atal Innovation Mission (AIM), NITI Aayog, for students in Classes 6–12 to build prototypes with electronics, robotics, sensors, IoT and 3D printing. Schools apply and are selected; it is a grant programme, not something a vendor can sell you. KRIYAAVID is an independent partner — not affiliated with AIM, ATL or CBSE, and no vendor is AIM-approved or empanelled.',
 'What we do is the running of the room: audit your existing kits, map a Std 3–12 tinkering curriculum (Std 3–5 join through our programme, below ATL age), co-teach weekly periods and train your faculty until they run it solo. Confirm current ATL guidelines on the official AIM website before applying or spending. Contact for price: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.'])
 +'<section><div class="kicker reveal">Equipment packages</div><h2 class="reveal">ATL equipment, package by package (P1–P4)</h2>'
 +_fx_table(['Package','Covers','Typical items','KRIYAAVID audit check'],[
 ['P1 · Electronics, robotics, IoT &amp; sensors','Boards, sensors, motors, DIY kits','Controller boards, breadboards, sensor modules, robot chassis','One platform throughout? Working vs dead stock?'],
 ['P2 · Rapid prototyping','3D printing','FDM printer, UPS, filament and dry storage','Printer calibrated? Filament stored dry?'],
 ['P3 · Mechanical, electrical &amp; measurement','Workshop tools','Hand and power tools, soldering, multimeter, oscilloscope','Safety cards and tool-return routine in place?'],
 ['P4 · Power, accessories &amp; safety','Consumables and safety kit','Fasteners, cabling, goggles, gloves, first aid, extinguisher','Safety kit complete and in date?']],
 'Package structure follows AIM published ATL equipment lists (batch-of-60 and batch-of-90 versions) — always specify against the current list on aim.gov.in, not a vendor copy. Full zone-by-zone list: <a href="../composite-skill-lab-equipment-list/">composite skill lab equipment list</a>. KRIYAAVID support is contact-for-price after audit.')
 +'</section>'
 +_ac_sec('Setup sequence','Setting up a tinkering lab: the honest sequence',[
 '1. Confirm your route: selected ATL school — follow AIM guidelines and your sanction letter; no ATL — a school-funded tinkering or composite space with the same teaching system. 2. Space and safety: benches, power points, labelled storage, printer corner and safety kit, sized to your room and batches. 3. Equipment by package P1–P4, one P1 platform, reusing working kits first. 4. Timetable before inauguration: weekly periods per grade band, a named teacher owner and a backup. 5. Train and co-teach: in-charge first, then faculty cohorts. 6. Evidence from term one: project pipeline, portfolios and showcase.',
 'Space and eligibility norms for ATL selection are set by AIM and change by round — verify on aim.gov.in. KRIYAAVID does not promise selection, grants or affiliation.'])
 +'<section><div class="kicker reveal">Curriculum progression</div><h2 class="reveal">ATL curriculum progression, Std 3–12</h2>'
 +_fx_table(['Band','Mode','Students build','Evidence'],[
 ['Std 3–5 · Explore (KRIYAAVID programme)','Guided weekly periods','Circuits, simple robots, block-coding builds','Photo portfolio'],
 ['Std 6–8 · Build (ATL age begins)','Weekly periods','Sensor and IoT models, mechanisms, first prototypes','Tested prototype and log'],
 ['Std 9–10 · Create','Weekly periods plus club','Problem-first products: AI, automation, 3D-fabricated parts','Pitch and costing sheet'],
 ['Std 11–12 · Innovate','Club and capstone','Capstone innovation, exhibition-ready','Showcase and portfolio']],
 'One Std 6–8 term, in order: sense, decide, move, measure, connect, fabricate, solve a school problem, showcase. Original KRIYAAVID sequence, mapped to your timetable.')
 +'</section>'
 +'<section><div class="kicker reveal">Teacher training</div><h2 class="reveal">ATL in-charge and teacher training</h2>'
 +_fx_table(['Who','Learns','Format','Outcome'],[
 ['ATL in-charge and backup first, then faculty cohorts','Every P1–P4 tool hands-on, safety, maintenance, lesson flow, classroom management, assessment and project mentoring','On your kits, in your lab, plus co-taught periods; KRIYAAVID internal L1–L3 pathway','Faculty run weekly periods solo; KRIYAAVID steps back to termly review']],
 'This is KRIYAAVID training, not AIM certification; AIM runs its own teacher programmes for ATL schools — take both. Detail: <a href="../stem-teacher-training/">STEM teacher training</a>.')
 +'</section>'
 +'<section id="india"><div class="kicker reveal">Bengaluru · Karnataka · India</div><h2 class="reveal">ATL support in Bengaluru, Karnataka and across India</h2>'
 +'<p class="lead reveal">KRIYAAVID office is in Bengaluru, Karnataka, India (city-only). Bengaluru and Karnataka schools: demos start online, lab audits and teacher training are planned around your timetable — see <a href="../locations/bengaluru/">composite skill lab in Bengaluru</a> and <a href="../composite-skill-lab-karnataka/">composite skill lab across Karnataka</a>. Schools across India get the same audit, curriculum and co-teaching system, with visits on request. Whether your ATL is new, under-used or still only a plan, start with the free 20-minute demo: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>. Compare routes first: <a href="../atl-vs-composite-skill-lab/">ATL vs composite skill lab — can one replace the other?</a></p></section>',
 'data-ac="atl-blocks"')
_ac_faq('atl-tinkering-lab/',[
 ('Is KRIYAAVID an AIM-approved ATL vendor?','No vendor is. AIM does not endorse or empanel equipment suppliers. KRIYAAVID is independent; judge us on the audit, curriculum and co-teaching, and verify programme rules on aim.gov.in.'),
 ('Which classes is an Atal Tinkering Lab for?','The ATL programme serves Classes 6–12. KRIYAAVID tinkering programme runs Std 3–12, so younger students build the on-ramp in the same lab culture.'),
 ('We were not selected for an ATL. Can we still have a tinkering lab?','Yes: a school-funded tinkering or composite skill lab with the same kits, curriculum and teachers. It is not an ATL and carries no ATL grant or branding.'),
 ('What equipment does an ATL need?','AIM groups equipment in four packages: P1 electronics, robotics, IoT and sensors; P2 rapid prototyping; P3 tools and measurement; P4 power and safety, with batch-of-60 and batch-of-90 lists. We audit what you have against the current list before proposing any purchase.'),
 ('How much does KRIYAAVID ATL support cost?','Contact-for-price: it depends on existing kits, grades, sections and scope. Email kriyaavid@gmail.com for a school-specific quote after the free demo and audit discussion.'),
 ('Can you help with ATL competitions and exhibitions?','Yes: project pipeline, documentation and pitch practice are built into the term plan. Selection and judging stay with the organisers; we promise preparation, not prizes.')],
 'data-ac="atl-faq"')

# ATL-vs transition + scenarios + FAQ
_ac_section('atl-vs-composite-skill-lab/',
 '<section><div class="kicker reveal">Transition, step by step</div><h2 class="reveal">ATL to composite skill lab: the transition, step by step</h2>'
 '<p class="lead reveal">1. Audit the ATL: kits by P1–P4, working versus dead, teacher owner, timetable. 2. Map reuse honestly: which ATL tools support which skill subjects — electronics, mechatronics, automation and IoT travel well; other sectors need their own tools. 3. Plan the composite space separately (600 sq ft or 2×400 sq ft planning guidance; verify current CBSE specs) — do not budget on converting the ATL room. 4. Choose skill subjects across the three forms of work your school can staff weekly. 5. Fill gaps only, through an itemised BOQ, contact-for-price. 6. One teacher system, two timetables: ATL innovation time plus composite periods, shared faculty, separate compliance. 7. Evidence both: ATL projects and exhibitions; composite portfolios, assessment and showcase.</p></section>'
 '<section><div class="kicker reveal">Your scenario</div><h2 class="reveal">Four scenarios, four honest plans</h2>'
 +_fx_table(['Scenario','Plan','First step'],[
 ['Have an ATL, no composite lab','Transition steps above, deadline first: reuse tools, plan composite space separately','Audit plus <a href="../cbse-skill-lab-deadline-2027/">22 Aug 2027 timeline</a>'],
 ['Have neither','Plan the composite lab on the board timeline; apply for ATL in parallel if eligible, never wait on it','<a href="../cbse-composite-skill-lab-requirements/">CBSE requirements</a> and room audit'],
 ['Not selected for ATL','School-funded tinkering inside your Std 3–12 programme, no ATL branding; re-apply if a round opens','Free 20-minute demo: kriyaavid@gmail.com'],
 ['Have a makerspace','Closest starting point to a composite lab: check it against current CBSE specs and fill gaps','<a href="../composite-skill-lab-equipment-list/">Equipment list by zone</a> and gap BOQ']],
 'Score any vendor, including KRIYAAVID, on the <a href="../composite-skill-lab-vendor-checklist/">12-document vendor checklist</a> before signing. KRIYAAVID is independent — no ATL, AIM or CBSE affiliation. Std 3–12, Bengaluru, contact for price.')
 +'</section>'+_AC_SOURCES,
 'data-ac="atlvs-blocks"')
_ac_faq('atl-vs-composite-skill-lab/',[
 ('Does an existing ATL satisfy the CBSE composite skill lab requirement?','Not automatically. Guideline summaries are explicit that an ATL cannot be converted into or counted as a composite skill lab. Reuse its tools for relevant skill subjects; plan the composite space, sectors and timetable separately, and verify the current CBSE circular.'),
 ('Should we pursue ATL and composite lab at the same time?','If eligible, yes — in parallel and budgeted separately. Never delay composite planning while waiting for an ATL application round.'),
 ('What is the difference between an ATL and a composite skill lab in one line?','An ATL is a voluntary grant-funded innovation space for Classes 6–12; a composite skill lab is the curriculum-mapped skill lab CBSE guidance expects affiliated schools to plan by 22 August 2027. KRIYAAVID Std 3–12 programme supports both, independently.')],
 'data-ac="atlvs-faq"')

# Composite pillar: retitle + provider + numbers + sectors + sources + geo tree + session/service
_ac_replace('composite-skill-lab/',[
 ('Composite Skill Lab Setup for Schools | KRIYAAVID','Composite Skill Lab Provider in India for Std 3–12 Schools | KRIYAAVID')])
_ac_section('composite-skill-lab/',
 _ac_sec('Provider, plainly stated','A composite skill lab provider that runs the lab, not only installs it',[
 'KRIYAAVID is a composite skill lab provider for CBSE, ICSE and State Board schools, Std 3–12, based in Bengaluru, Karnataka, India. As a composite skill lab company, we supply lab setup, STEM toolkits, curriculum and trained teachers as one accountable system — planned into your timetable, run in weekly periods, and evidenced for your principal and trustees. Contact for price: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>. KRIYAAVID is not affiliated with CBSE, AIM or ATL. Choosing locally? Read <a href="../best-composite-skill-lab-provider-bengaluru/">choosing a composite skill lab provider in Bengaluru</a>, score us on the <a href="../composite-skill-lab-vendor-checklist/">vendor checklist</a>, and compare <a href="../composite-skill-lab-cost/">composite skill lab cost in India</a> by BOQ driver.'])
 +'<section><div class="kicker reveal">CBSE numbers first</div><h2 class="reveal">The CBSE composite skill lab numbers, in one place</h2>'+_AC_NUMBERS+'</section>'
 +'<section><div class="kicker reveal">Sectors and forms of work</div><h2 class="reveal">Which sectors can a composite skill lab include?</h2>'+_AC_SECTORS+'</section>'
 +'<section><div class="kicker reveal">Inside one period</div><h2 class="reveal">Inside one lab period, and after installation</h2>'
 +_fx_table(['Stage','Students','Teacher'],[
 ['Recap and goal','State the build goal and success test','Sets the challenge and safety check'],
 ['Build and test','Build, wire, code and test in groups with rotating roles','Co-teaches, questions, unblocks'],
 ['Document','Record data, photos, code version and failures','Checks evidence quality'],
 ['Present and reflect','Demonstrate the working product and one fix','Assesses against the rubric']],
 'After installation: consumable refills, kit repair route, term review with the principal and utilisation evidence are agreed in writing before signing — see <a href="../composite-skill-lab-cost/">three-year cost comparison</a> and the sample evidence pack format on <a href="../lab-that-actually-runs/">the lab that actually runs</a> (sample format, labelled).')
 +'</section>'
 +_ac_sec('By state and city','Composite skill labs by state and city',[
 'One Bengaluru office, one running-lab system, planned school by school: <a href="../composite-skill-lab-karnataka/">composite skill lab in Karnataka</a> and <a href="../best-composite-skill-lab-provider-bengaluru/">provider in Bengaluru</a> · <a href="../composite-skill-lab-tamil-nadu/">Tamil Nadu</a> and <a href="../composite-skill-lab-chennai/">Chennai</a> · <a href="../composite-skill-lab-telangana/">Telangana</a> and <a href="../composite-skill-lab-hyderabad/">Hyderabad</a> · <a href="../composite-skill-lab-kerala/">Kerala</a> · <a href="../composite-skill-lab-delhi-ncr/">Delhi NCR</a> · <a href="../composite-skill-lab-chandigarh/">Chandigarh</a>. No branch offices are claimed; setup and training travel to your school.'])
 +_AC_SOURCES,
 'data-ac="comp-blocks"')
_ac_faq('composite-skill-lab/',[
 ('Who sets up composite skill labs in India?','Composite skill lab providers plan the room, supply equipment, install and label kits, train teachers and support weekly periods. Judge any provider, including KRIYAAVID, on an itemised BOQ, Std 3–12 curriculum map, named teacher model and utilisation evidence — not on installation photographs.'),
 ('What is a composite skill lab vendor responsible for after installation?','In writing: consumables and refills, repair route, teacher continuity and cover, term reviews and evidence reporting. If a vendor cannot state these before signing, the lab usually goes quiet within a year.')],
 'data-ac="comp-faq"')

# Requirements + equipment + setup
_ac_section('cbse-composite-skill-lab-requirements/',
 '<section><div class="kicker reveal">At a glance</div><h2 class="reveal">CBSE composite skill lab requirements, at a glance</h2>'+_AC_NUMBERS+'</section>'
 '<section><div class="kicker reveal">Sectors</div><h2 class="reveal">Three subjects, three forms of work</h2>'+_AC_SECTORS+'</section>'+_AC_SOURCES,
 'data-ac="req-blocks"')
_ac_section('composite-skill-lab-equipment-list/',
 '<section><div class="kicker reveal">Sectors first, kits second</div><h2 class="reveal">Equipment follows the sectors you choose</h2>'+_AC_SECTORS+'</section>'+_AC_SOURCES,
 'data-ac="equip-blocks"')
_ac_replace('skill-lab-setup-for-schools/',[
 ('Skill Lab Setup &amp; Installation for Schools | KRIYAAVID','Composite Skill Lab Setup &amp; Installation for Schools | KRIYAAVID'),
 ('Skill Lab Setup & Installation for Schools | KRIYAAVID','Composite Skill Lab Setup & Installation for Schools | KRIYAAVID')])
_ac_section('skill-lab-setup-for-schools/',
 _ac_sec('Setup, step by step','How a composite skill lab is set up, step by step',[
 '1. Audit room, sections and existing kits. 2. Choose at least three skill subjects covering the three forms of work. 3. Layout for 600 sq ft or 2×400 sq ft planning guidance, with safety corner, storage and charging. 4. Approve an itemised BOQ — contact for price, no one-size package. 5. Install, label and safety-check every zone. 6. Train and co-teach with your faculty. 7. Weekly periods from term one, with utilisation evidence. No unverified setup-week promise: timeline depends on room readiness and scope, stated in writing before signing. Provider detail: <a href="../composite-skill-lab/">composite skill lab provider in India</a>.']),
 'data-ac="setup-steps"')

# Cost anchor (CBSE suggestive figure, attributed, not KRIYAAVID price)
_ac_section('composite-skill-lab-cost/',
 '<section><div class="kicker reveal">The CBSE anchor</div><h2 class="reveal">What does CBSE itself estimate — and what does that figure leave out?</h2>'
 '<p class="lead reveal">CBSE guideline summaries describe a suggestive estimate of about ₹3–6 lakh for a composite skill lab, depending on subjects, lab size and furniture — suggestive, not a fixed price, and not a KRIYAAVID price. It does not settle your BOQ: sectors, sections, teacher model, consumables and support move the real three-year cost. Verify the current guidelines booklet, then compare vendors on the same scope. KRIYAAVID is contact-for-price: send room size, standards and sections to <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> for an itemised BOQ.</p>'
 +_fx_table(['Inside a complete budget','Check it is included'],[
 ['Equipment and consumables','Quantified for your batch size, not a showcase list'],
 ['Furniture and storage','Worktables, stools, labelled storage, display, safety corner'],
 ['Room preparation','Flooring, sockets, ventilation, sink where your sectors need it'],
 ['Display and AI systems','Only if chosen for your subjects, itemised separately'],
 ['Teacher training and co-teaching','Named teachers, leave cover, faculty certification path'],
 ['Maintenance and refills, years two and three','Consumables, spares and repair route in writing']],
 'Why quotes differ so much: scope differs. Score every quote on the <a href="../how-to-choose-stem-lab-partner/">vendor scorecard</a> before comparing totals.')
 +'</section>'+_AC_SOURCES,
 'data-ac="cost-anchor"')

# Geo pages: numbers + sector fit (Chandigarh numbers only, protect pos2)
_AC_GEO={
'best-composite-skill-lab-provider-bengaluru/':('Bengaluru','IT/ITeS, AI Integration and Electronics &amp; Mechatronics fit Bengaluru context; balance the three forms with Agriculture &amp; Gardening or Healthcare so the lab is not one-industry.'),
'composite-skill-lab-karnataka/':('Karnataka','IT/ITeS, AI Integration and Electronics fit Bengaluru and district towns alike; balance with Agriculture and Healthcare for the three forms of work.'),
'composite-skill-lab-tamil-nadu/':('Tamil Nadu','Automotive, Electronics &amp; Mechatronics and Healthcare fit Tamil Nadu industry; balance with Agriculture &amp; Gardening across the forms of work.'),
'composite-skill-lab-chennai/':('Chennai','Automotive, Electronics &amp; Mechatronics and Healthcare fit Chennai schools; a balanced trio is Agriculture, Automotive and Healthcare.'),
'composite-skill-lab-telangana/':('Telangana','IT/ITeS, AI Integration and Healthcare fit Telangana context; balance with Agriculture &amp; Gardening for life forms.'),
'composite-skill-lab-hyderabad/':('Hyderabad','IT/ITeS, AI Integration and Healthcare fit Hyderabad schools; a balanced trio is Agriculture, IT/ITeS and Healthcare.'),
'composite-skill-lab-kerala/':('Kerala','Food Production, Healthcare and Retail fit Kerala context; a balanced trio is Food Production, Electronics and Healthcare.'),
'composite-skill-lab-delhi-ncr/':('Delhi NCR','AVGC &amp; Media, Retail and Healthcare fit Delhi NCR context; balance with a machines-and-materials sector such as Electronics.'),
}
for _slug,(_city,_fit) in _AC_GEO.items():
    _ac_section(_slug,
     f'<section><div class="kicker reveal">CBSE numbers first</div><h2 class="reveal">Composite skill lab in {_city}: the CBSE numbers first</h2>'+_AC_NUMBERS+'</section>'
     +_ac_sec('Sector fit',f'Sectors that fit {_city} schools',[
       _fit+' Sector choice is a planning prompt, not a claim about installations: your three subjects are chosen with your principal for your students, teachers and local context, covering all three forms of work. Provider detail: <a href="../composite-skill-lab/">composite skill lab provider in India</a> · <a href="../composite-skill-lab-cost/">cost by BOQ driver</a> · <a href="../cbse-composite-skill-lab-requirements/">CBSE requirements</a>. Std 3–12, Bengaluru office, contact for price: kriyaavid@gmail.com.']),
     'data-ac="geo-'+_slug.split('/')[0]+'"')
_ac_section('composite-skill-lab-chandigarh/',
 '<section><div class="kicker reveal">CBSE numbers first</div><h2 class="reveal">Composite skill lab in Chandigarh: the CBSE numbers first</h2>'+_AC_NUMBERS+'</section>',
 'data-ac="geo-chandigarh"')
_ac_faq('best-composite-skill-lab-provider-bengaluru/',[
 ('Which sectors suit Bengaluru schools?','IT/ITeS, AI Integration and Electronics and Mechatronics fit Bengaluru context, balanced with a life-forms and a human-services subject so all three forms of work are covered. Your trio is chosen with your principal, not copied from another school.'),
 ('Do you set up composite skill labs in Bengaluru and nearby towns?','KRIYAAVID office is in Bengaluru, Karnataka, India. Demos start online; setup, installation and teacher training are planned at your school. Contact for price: kriyaavid@gmail.com.')],
 'data-ac="blr-faq"')

# L1 internal links (28) + stub repoint
_AC_LINKS_LIST=[
('','atl-vs-composite-skill-lab/','ATL vs composite skill lab: which does your school need?'),
('','cbse-skill-lab-deadline-2027/','CBSE composite skill lab deadline, 22 Aug 2027'),
('','how-to-choose-stem-lab-partner/','how to choose a STEM lab partner on evidence'),
('','skill-lab-setup-for-schools/','composite skill lab setup and installation, step by step'),
('composite-skill-lab/','composite-skill-lab-tamil-nadu/','composite skill lab planning in Tamil Nadu'),
('composite-skill-lab/','composite-skill-lab-kerala/','composite skill labs for Kerala schools'),
('composite-skill-lab/','composite-skill-lab-delhi-ncr/','composite skill lab support in Delhi NCR'),
('composite-skill-lab/','composite-skill-lab-chandigarh/','composite skill lab support for Chandigarh schools'),
('iot-lab-for-schools/','composite-skill-lab/','IoT inside a composite skill lab for Std 3–12'),
('iot-lab-for-schools/','atl-vs-composite-skill-lab/','ATL vs composite skill lab for IoT projects'),
('iot-lab-for-schools/','composite-skill-lab-equipment-list/','sensors and IoT zones in the equipment list'),
('atl-tinkering-lab/','composite-skill-lab-cost/','what a composite skill lab costs, by BOQ driver'),
('atl-tinkering-lab/','kaushal-bodh/','Kaushal Bodh Std 6–8 inside the same programme'),
('atl-tinkering-lab/','cbse-skill-lab-deadline-2027/','planning against the 22 Aug 2027 deadline'),
('atl-tinkering-lab/','how-to-choose-stem-lab-partner/','how to choose a lab partner on evidence'),
('locations/bengaluru/','composite-skill-lab-equipment-list/','equipment list by zone for Bengaluru schools'),
('locations/bengaluru/','cbse-skill-lab-deadline-2027/','the 22 Aug 2027 timeline for Bengaluru schools'),
('composite-skill-lab-karnataka/','atl-tinkering-lab/','ATL tinkering lab support in Karnataka'),
('composite-skill-lab-karnataka/','composite-skill-lab-chennai/','composite skill labs for Chennai schools'),
('stem-lab-for-schools/','atl-tinkering-lab/','reviving an ATL tinkering lab as a weekly STEM lab'),
('stem-lab-for-schools/','composite-skill-lab-tamil-nadu/','STEM labs for Tamil Nadu schools'),
('stem-lab-for-schools/','composite-skill-lab-delhi-ncr/','STEM labs for Delhi NCR schools'),
('composite-skill-lab-cost/','atl-vs-composite-skill-lab/','ATL vs composite skill lab: cost implications'),
('how-to-choose-stem-lab-partner/','atl-tinkering-lab/','choosing ATL tinkering lab support'),
('composite-skill-lab-chennai/','composite-skill-lab-tamil-nadu/','composite skill lab planning across Tamil Nadu'),
('composite-skill-lab-hyderabad/','composite-skill-lab-telangana/','composite skill labs across Telangana'),
('composite-skill-lab-delhi-ncr/','composite-skill-lab-chandigarh/','the same model for Chandigarh schools'),
('faq/','cbse-skill-lab-deadline-2027/','CBSE skill lab deadline timeline'),
('catalog/','composite-skill-lab-equipment-list/','composite skill lab equipment list by zone'),
('kaushal-bodh/','composite-skill-lab-hyderabad/','Kaushal Bodh in a Hyderabad timetable'),
('atl-tinkering-lab/','best-composite-skill-lab-provider-bengaluru/','choosing a composite skill lab provider in Bengaluru'),
]
for _s,_tg,_a in _AC_LINKS_LIST: _ac_link(_s,_tg,_a)
# repoint stub inbound links to canonical anchor
for _root,_dirs,_files in os.walk(ROOT):
    if 'index.html' not in _files: continue
    _f=os.path.join(_root,'index.html'); _t=open(_f).read()
    if 'atl-tinkering-lab-india/' in _t and 'http-equiv="refresh"' not in _t:
        _t2=_t.replace('atl-tinkering-lab-india/','atl-tinkering-lab/#india')
        if _t2!=_t:
            _slug=os.path.relpath(_root,ROOT)
            _ac_save('' if _slug=='.' else _slug+'/',_f,_t2)
print('ac links added',_AC_LINKS[0],'skipped',_AC_LINKS[1])
# sitemap lastmod for changed canonical pages
_sm=open(ROOT+'/sitemap.xml').read()
for _slug in sorted(_AC_CHANGED):
    if _slug.endswith('.txt'): continue
    _sm=re.sub(r'(<loc>'+re.escape(BASE)+'/'+re.escape(_slug)+r'</loc><lastmod>)[^<]+',r'\g<1>2026-12-22',_sm)
open(ROOT+'/sitemap.xml','w').write(_sm)
print('ac changed',len(_AC_CHANGED),sorted(_AC_CHANGED))

# ===== Lane B 2026-12-22: Karnataka city sections (section-only, anti-doorway) =====
# Davanagere/Shivamogga/Chikkamagaluru/Chitradurga: genuine anchored sections on
# the Karnataka hub instead of 4 thin city pages (indexation 14/51 bottleneck,
# Wave-2 geo gate). Bengaluru office honesty, Std 3-12, contact-for-price.
_KB_CITIES=[
 ('davanagere','Davanagere (Davangere)','central Karnataka education and trading hub on the Bengaluru–Hubballi highway corridor, roughly 260 km from our Bengaluru office',
  'Davanagere schools draw students from a wide rural catchment, so section strength in Std 6–10 is often high and one lab must rotate many sections without stealing board-exam periods. We plan benching and kit counts for rotation first: paired builds, labelled storage and a section timetable agreed with your academic coordinator before installation.',
  'Project themes that fit the district: smart irrigation and soil-moisture sensing for the surrounding farm economy, food-processing and packaging basics, and textile-mechanism builds that connect to Davanagere’s cotton and garment trade. Kaushal Bodh Std 6–8 forms of work map naturally onto these local occupations.',
  'Support model: free online demo first, then clustered installation and teacher-training visits from Bengaluru, with term-wise review visits and remote co-teaching support between them. Spares and consumables are planned in the BOQ so a broken sensor never waits for a city trip.'),
 ('shivamogga','Shivamogga (Shimoga)','Malnad gateway city, roughly 300 km from our Bengaluru office',
  'Shivamogga campuses balance a strong State Board base with growing CBSE and ICSE private schools, and monsoon months shape the school calendar. We sequence installation and training around term and weather realities, and design storage and charging so humidity never quietly kills electronics kits between periods.',
  'Local project themes: areca and paddy farm automation, rainwater and river-level sensing, and forest-edge biodiversity monitoring with IoT sensors — builds students can explain to parents who live that economy. Robotics and coding progress Std 3–12 inside the same room.',
  'Support model: online demo and audit first, installation plus L1 teacher training in one planned visit block, then remote period support and a term visit for showcase and kit health-check. Our office stays in Bengaluru; we do not claim a Shivamogga branch.'),
 ('chikkamagaluru','Chikkamagaluru (Chikmagalur)','coffee-country hill district town, roughly 240 km from our Bengaluru office',
  'Chikkamagaluru schools are often smaller-cohort campuses where one science teacher carries several grades. The lab plan therefore leans on co-teaching and ready lesson packs: KRIYAAVID trained teachers run periods with your faculty until they certify, so the lab never depends on a single overloaded teacher.',
  'Project themes that fit the hills: coffee-estate moisture and shade sensing, weather-station data logging, slope and water-flow models, and tourism-services design projects for senior students. Fabrication and 3D printing give estate and homestay families a visible student product at PTM.',
  'Support model: demo online, one clustered setup-and-training visit, remote co-teaching through the term, and showcase support planned with your calendar. Travel is costed transparently in the school-specific BOQ — contact kriyaavid@gmail.com for price.'),
 ('chitradurga','Chitradurga','dryland fort city on the Bengaluru–Hubballi/Pune highway junction, roughly 200 km from our Bengaluru office',
  'Chitradurga is the closest of these four district cities to Bengaluru, which makes it the natural first cluster for on-campus training days. Schools here frequently ask how one composite lab serves both Kannada-medium State Board sections and English-medium CBSE sections — the curriculum is planned band-wise so both run the same builds at the right depth.',
  'Local project themes: dryland water budgeting and drip-irrigation sensing, wind-energy models from the district’s turbine landscape, and heritage-engineering builds inspired by the fort’s water systems. These connect Kaushal Bodh and CT & AI hours to problems students see at home.',
  'Support model: online demo, installation and teacher training at your school, then the shortest support loop of the four cities — term visits plus remote co-teaching. No local office is claimed; our office is in Bengaluru, Karnataka.'),
]
_kb_html='<section><div class="kicker reveal">Karnataka district cities</div><h2 class="reveal">Skill labs in Davanagere, Shivamogga, Chikkamagaluru and Chitradurga.</h2><p class="lead reveal">One honest model for every district city: KRIYAAVID office in Bengaluru, free 20-minute online demo first, then setup, Std 3–12 curriculum and trained teachers at your school. No branch office is claimed in any district. Pricing is a school-specific BOQ — contact for price at kriyaavid@gmail.com.</p>'
for _id,_name,_where,_p1,_p2,_p3 in _KB_CITIES:
    _kb_html+=f'<div id="{_id}"><h3>Composite skill lab in {_name}</h3><p class="reveal">{_name} is a {_where}. {_p1}</p><p class="reveal">{_p2}</p><p class="reveal">{_p3} <a href="../free-skill-lab-demo/">Book the free demo</a> or read the <a href="../composite-skill-lab/">composite skill lab guide</a>.</p></div>'
_kb_html+='</section>'
_ac_section('composite-skill-lab-karnataka/',_kb_html,'data-kb="ka-cities"')
_ac_faq('composite-skill-lab-karnataka/',[
 ('Do you set up composite skill labs in Shivamogga (Shimoga)?','Yes — Shivamogga is in our Karnataka service area. Demo starts online, installation and teacher training happen at your school, and support continues remotely with term visits. Our office is in Bengaluru; no Shivamogga branch is claimed. Contact kriyaavid@gmail.com for price.'),
 ('Do you serve schools in Chikkamagaluru (Chikmagalur)?','Yes — Chikkamagaluru schools are served on the same model: free online demo, clustered setup and training visit, co-teaching until your faculty certify, Std 3–12. Travel is itemised in the school-specific BOQ; contact for price.'),
 ('Do you serve schools in Chitradurga?','Yes — Chitradurga, roughly 200 km from our Bengaluru office, is served with online demo first, then installation, curriculum and trained teachers at your school for CBSE, ICSE and State Board Std 3–12. Contact kriyaavid@gmail.com for price.')],
 'data-kb="ka-cities-faq"')
_ac_section('locations/',
 '<section><div class="kicker reveal">Karnataka district cities</div><h2 class="reveal">Davanagere, Shivamogga, Chikkamagaluru, Chitradurga — served from Bengaluru.</h2><p class="lead reveal">District schools get the same closed loop as Bengaluru campuses — lab, toolkits, Std 3–12 curriculum, trained teachers — with online demo first and clustered installation and training visits. Read the city sections on the Karnataka page: <a href="../composite-skill-lab-karnataka/#davanagere">Davanagere</a> · <a href="../composite-skill-lab-karnataka/#shivamogga">Shivamogga</a> · <a href="../composite-skill-lab-karnataka/#chikkamagaluru">Chikkamagaluru</a> · <a href="../composite-skill-lab-karnataka/#chitradurga">Chitradurga</a>. No district branch office is claimed; contact for price.</p></section>',
 'data-kb="loc-cities"')
_ac_link('locations/bengaluru/','composite-skill-lab-karnataka/#davanagere','composite skill labs in Davanagere, Shivamogga, Chikkamagaluru and Chitradurga')
_ac_link('composite-skill-lab/','composite-skill-lab-karnataka/#shivamogga','composite skill lab planning for Shivamogga and Karnataka district cities')
_ac_link('stem-lab-for-schools/','composite-skill-lab-karnataka/','STEM labs for Karnataka district schools')
print('kb lane-b done')

# ===== SEO Batch A 2026-12-25 (boss: "Do seo") =====
# 1) Lead form on canonical free-skill-lab-demo (mailto; /exec = Batch B boss deploy)
_ac_section('free-skill-lab-demo/', lead_form('Book your free demo.'), 'data-batch="seo-a-form"')
# 2) Cost FAQ x2: CBSE suggestive estimate, visible=schema verbatim, not KRIYAAVID price
_ac_replace('cbse-composite-skill-lab-requirements/', [(
 'School-specific BOQ after a free demo: strength, grades, room readiness, zones and teacher model decide it. Contact kriyaavid@gmail.com for price.',
 "CBSE's own suggestive estimate is about Rs. 3–6 lakhs depending on skill subjects chosen, size of lab and type of furniture (CBSE Composite Skill Lab guidelines booklet, section 2.2) — that is CBSE's planning figure, not KRIYAAVID's price. Your KRIYAAVID BOQ is school-specific after a free demo: strength, grades, room readiness, zones and teacher model decide it. Contact kriyaavid@gmail.com for price.")])
_ac_replace('composite-skill-lab-equipment-list/', [(
 'Pricing is school-specific and itemised — contact kriyaavid@gmail.com for price after the free demo and audit.',
 "Pricing is school-specific and itemised — contact kriyaavid@gmail.com for price after the free demo and audit. For planning only, CBSE's own suggestive estimate for setting up a Composite Skill Lab is about Rs. 3–6 lakhs depending on skill subjects, lab size and furniture (guidelines booklet, section 2.2); that is not a KRIYAAVID price.")])
# 3) Crest logo 404 fix (builder route): schema logo -> live crest.svg on every page.
#    Raster crest PNG / og JPG still need boss drag-upload (connector text-only); never redesign crest.
import glob as _glob_a
for _f in _glob_a.glob(ROOT+'/**/index.html',recursive=True)+[ROOT+'/index.html']:
    _t=open(_f,encoding='utf-8').read()
    _t2=_t.replace(BASE+'/assets/kriyaavid-crest.png', BASE+'/assets/kriyaavid-crest.svg')
    if _t2!=_t: open(_f,'w',encoding='utf-8').write(_t2)
# 4) Accurate lastmod: 24 Dec changed slugs + 25 Dec Batch A slugs (equipment changed both days -> 25th)
_BATCH_A_LASTMOD={'ai-ct-lab/':'2026-12-24','kaushal-bodh/':'2026-12-24',
 'composite-skill-lab-karnataka/':'2026-12-24','locations/bengaluru/':'2026-12-24',
 'composite-skill-lab-chandigarh/':'2026-12-24',
 'free-skill-lab-demo/':'2026-12-25','cbse-composite-skill-lab-requirements/':'2026-12-25',
 'composite-skill-lab-equipment-list/':'2026-12-25'}
_sm=open(ROOT+'/sitemap.xml').read()
for _slug,_d in _BATCH_A_LASTMOD.items():
    _sm=re.sub(r'(<loc>'+re.escape(BASE)+'/'+re.escape(_slug)+r'</loc><lastmod>)[^<]+',r'\g<1>'+_d,_sm)
    _f=ROOT+'/'+_slug+'index.html'; _t=open(_f,encoding='utf-8').read()
    _t=_t.replace('Updated 2026-12-22','Updated '+_d).replace('"dateModified":"2026-12-22"','"dateModified":"'+_d+'"').replace('"dateModified": "2026-12-22"','"dateModified": "'+_d+'"')
    open(_f,'w',encoding='utf-8').write(_t)
open(ROOT+'/sitemap.xml','w').write(_sm)
print('seo batch A done')


# ===== SEO Tier-1 2026-12-26 (boss approved) =====
# Requirements page only: Skill-81/2025 annexure sentence in REQ_VERIFIED above.
# Accurate lastmod/dateModified/Updated for that 1 slug only.
_slug='cbse-composite-skill-lab-requirements/'
_sm=open(ROOT+'/sitemap.xml').read()
_sm=re.sub(r'(<loc>'+re.escape(BASE)+'/'+re.escape(_slug)+r'</loc><lastmod>)[^<]+',r'\g<1>2026-12-26',_sm)
open(ROOT+'/sitemap.xml','w').write(_sm)
_f=ROOT+'/'+_slug+'index.html'; _t=open(_f,encoding='utf-8').read()
_t=_t.replace('Updated 2026-12-25','Updated 2026-12-26').replace('"dateModified":"2026-12-25"','"dateModified":"2026-12-26"').replace('"dateModified": "2026-12-25"','"dateModified": "2026-12-26"')
open(_f,'w',encoding='utf-8').write(_t)
print('seo tier1 2026-12-26 done')

# ===== SEO Tier-1 2026-12-27 (boss approved) =====
# Deadline page only: Skill-13/2026 effective-operationalization paragraph in DEADLINE_VERIFIED above.
# Accurate lastmod/dateModified/Updated for that 1 slug only.
_slug='cbse-skill-lab-deadline-2027/'
_sm=open(ROOT+'/sitemap.xml').read()
_sm=re.sub(r'(<loc>'+re.escape(BASE)+'/'+re.escape(_slug)+r'</loc><lastmod>)[^<]+',r'\g<1>2026-12-27',_sm)
open(ROOT+'/sitemap.xml','w').write(_sm)
_f=ROOT+'/'+_slug+'index.html'; _t=open(_f,encoding='utf-8').read()
_t=_t.replace('Updated 2026-12-22','Updated 2026-12-27').replace('"dateModified":"2026-12-22"','"dateModified":"2026-12-27"').replace('"dateModified": "2026-12-22"','"dateModified": "2026-12-27"')
open(_f,'w',encoding='utf-8').write(_t)
print('seo tier1 2026-12-27 done')

# ===== SEO Radar batch 2026-12-28 (boss: Do 3) =====
# Homepage answer-first block; composite/CBSE title+opening+cost+anchors+reorder.
# Existing pages only, Std 3-12, contact-for-price, no affiliation/ranking claim.
_RADAR_CHANGED=set()
def _radar_load(slug):
    _f=ROOT+'/'+slug+'index.html'; return _f,open(_f,encoding='utf-8').read()
def _radar_save(slug,_f,_t):
    open(_f,'w',encoding='utf-8').write(_t); _RADAR_CHANGED.add(slug)
def _radar_rep(slug,pairs):
    _f,_t=_radar_load(slug)
    for _o,_n in pairs:
        if _o in _t: _t=_t.replace(_o,_n)
    _radar_save(slug,_f,_t)

# 1 Homepage: replace SNC Q+A visible + schema (same strings), title/H1 untouched
_radar_rep('',[
 ('What should a principal ask before signing a composite skill lab for Std 3–12, and how is Kaushal Bodh covered?',
  'What does a composite skill lab for Std 3–12 include, who runs it weekly, and what should a principal check before signing?'),
 ('Ask who teaches weekly, what happens if that teacher leaves, how periods fit your sections, and what evidence management sees each term. KRIYAAVID answers in writing: lab + STEM toolkits + Std 3–12 curriculum (including Kaushal Bodh Std 6–8 and CT & AI themes) + trained co-teachers, with cost as an itemised BOQ — contact for price.',
  'KRIYAAVID (office: Bengaluru, Karnataka, India) builds and runs the full system for CBSE, ICSE and State Board schools — lab + STEM toolkits + Std 3–12 curriculum, including Kaushal Bodh Std 6–8 and CT & AI themes, + trained co-teachers in weekly timetable periods, so the lab runs every week instead of staying locked. Before signing with any vendor, check in writing who teaches, cover if that teacher leaves, period fit by section, and termly evidence for management; the full 12-document vendor checklist and the Std 3–12 curriculum map are linked below and walked through in the free 20-minute principal demo. Cost is an itemised BOQ — contact for price: kriyaavid@gmail.com.'),
 ('Composite skill lab guide →','Composite skill lab provider in India for Std 3–12 schools →'),
 ('CBSE composite skill lab requirements, explained','CBSE composite skill lab circular 2026, explained'),
])

# 2 Composite: title, opening Q, checklist sentence, cost H2 early, choosing summary early
_f,_t=_radar_load('composite-skill-lab/')
_t=_t.replace('Composite Skill Lab Provider in India for Std 3–12 Schools | KRIYAAVID',
 'Best Composite Skill Lab Provider in India? How Schools Choose (Std 3–12) | KRIYAAVID')
_t=_t.replace('What does a composite skill lab include for Std 3–12, how does Kaushal Bodh fit, and what drives its cost?',
 'Choosing a composite skill lab provider in India for Std 3–12 — what should a principal check, how does Kaushal Bodh fit, and what drives cost?')
# add checklist criteria sentence after SNC answer paragraph end marker contact-for-price.</p>
_t=_t.replace('Cost drivers are room, sections, existing kits, teacher model and consumables — itemised BOQ, contact for price.</p>',
 'Cost drivers are room, sections, existing kits, teacher model and consumables — itemised BOQ, contact for price. Check who teaches weekly, leave cover, itemised BOQ and termly evidence before signing.</p>',1)
if 'data-radar="cost-drivers"' not in _t:
    _cost=('<section data-radar="cost-drivers"><div class="kicker reveal">Cost, honestly</div>'
     '<h2 class="reveal">Composite skill lab cost in India: what drives the quote</h2>'
     '<p class="lead reveal">Room size and readiness, sections covered, equipment zones, teacher model and consumables decide the itemised BOQ. KRIYAAVID is contact-for-price — email <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a> with grades and strength. Read the <a href="../composite-skill-lab-cost/">composite skill lab cost in India guide</a> for the five drivers.</p></section>')
    _choose=('<section data-radar="choosing"><div class="kicker reveal">Choosing a provider</div>'
     '<h2 class="reveal">How schools choose a composite skill lab provider</h2>'
     '<p class="lead reveal">There is no official ranking. Check in writing: who teaches weekly, cover if that teacher leaves, Std 3–12 curriculum map, itemised BOQ, maintenance ownership and termly evidence. Score any vendor with the <a href="../composite-skill-lab-vendor-checklist/">12-document vendor checklist</a>.</p></section>')
    # insert after first main section (SNC) close
    _i=_t.find('</section>',_t.find('<main'))
    if _i!=-1: _t=_t[:_i+10]+_choose+_cost+_t[_i+10:]
_radar_save('composite-skill-lab/',_f,_t)

# 3 CBSE requirements: title, opening Q, move mandates section early
_f,_t=_radar_load('cbse-composite-skill-lab-requirements/')
_t=_t.replace('CBSE Composite Skill Lab Requirements | KRIYAAVID',
 'CBSE Composite Skill Lab Circular 2026 (Skill-13/2026): Requirements & 22 Aug 2027 Deadline | KRIYAAVID')
_t=_t.replace('What does CBSE require for a composite skill lab?',
 'What does the CBSE composite skill lab circular (Skill-13/2026) require, and by when?')
# move mandates section to right after Direct answer section
_m=re.search(r'<section class="reveal" id="one-lab-three-mandates">.*?(?=<section class="reveal">)',_t,re.S)
if _m and 'data-radar-moved' not in _t:
    _sec=_m.group(0).replace('id="one-lab-three-mandates"','id="one-lab-three-mandates" data-radar-moved="1"',1)
    _t=_t.replace(_m.group(0),'',1)
    _d=_t.find('<section class="reveal" aria-label="Direct answer">')
    _e=_t.find('</section>',_d)
    if _e!=-1: _t=_t[:_e+10]+_sec+_t[_e+10:]
_t=re.sub(r'<meta name="description" content="[^"]*"','<meta name="description" content="CBSE composite skill lab circular Skill-13/2026 explained: 600 sq ft or 2x400, sectors, teachers, 22 Aug 2027 deadline. Not CBSE-affiliated."',_t,count=1)
_t=re.sub(r'<meta property="og:description" content="[^"]*"','<meta property="og:description" content="CBSE composite skill lab circular Skill-13/2026 explained: 600 sq ft or 2x400, sectors, teachers, 22 Aug 2027 deadline. Not CBSE-affiliated."',_t,count=1)
_radar_save('cbse-composite-skill-lab-requirements/',_f,_t)

# 4 Internal anchors strong donors
_radar_rep('locations/',[
 ('>CBSE composite skill lab requirements</a>','>CBSE composite skill lab circular 2026 requirements</a>'),
 ('>proposal and quotation</a>','>composite skill lab provider in India (Std 3–12)</a>'),
])
_radar_rep('composite-skill-lab-karnataka/',[
 ('Composite lab guide →','Composite skill lab provider in India →'),
 ('CBSE requirements →','CBSE circular 2026 requirements →'),
])
_radar_rep('iot-lab-for-schools/',[
 ('IoT inside a composite skill lab for Std 3–12','composite skill lab provider in India for Std 3–12 schools'),
])
_radar_rep('atl-tinkering-lab/',[
 ('>composite skill lab</a>','>composite skill lab provider in India</a>'),
])
# best-provider: move provider-detail line higher is risky; anchor already descriptive, keep.

# lastmod/dateModified/Updated 2026-12-28 changed slugs
for _slug in sorted(_RADAR_CHANGED):
    _f=ROOT+'/'+_slug+'index.html'; _t=open(_f,encoding='utf-8').read()
    _t=re.sub(r'Updated 2026-12-\d\d','Updated 2026-12-28',_t)
    _t=re.sub(r'"dateModified": ?"2026-12-\d\d"','"dateModified":"2026-12-28"',_t)
    open(_f,'w',encoding='utf-8').write(_t)
_sm=open(ROOT+'/sitemap.xml').read()
for _slug in sorted(_RADAR_CHANGED):
    _sm=re.sub(r'(<loc>'+re.escape(BASE)+'/'+re.escape(_slug)+r'</loc><lastmod>)[^<]+',r'\g<1>2026-12-28',_sm)
open(ROOT+'/sitemap.xml','w').write(_sm)
print('seo radar 2026-12-28 changed',sorted(_RADAR_CHANGED))

# SEO Tier-1 2026-12-29 (boss approved): deadline FAQ + equipment safety, dates only those 2 slugs
for _slug in ('cbse-skill-lab-deadline-2027/','composite-skill-lab-equipment-list/'):
    _f=ROOT+'/'+_slug+'index.html'; _t=open(_f,encoding='utf-8').read()
    _t=re.sub(r'Updated 2026-12-\d\d','Updated 2026-12-29',_t)
    _t=re.sub(r'"dateModified": ?"2026-12-\d\d"','"dateModified":"2026-12-29"',_t)
    open(_f,'w',encoding='utf-8').write(_t)
_sm=open(ROOT+'/sitemap.xml').read()
for _slug in ('cbse-skill-lab-deadline-2027/','composite-skill-lab-equipment-list/'):
    _sm=re.sub(r'(<loc>'+re.escape(BASE)+'/'+re.escape(_slug)+r'</loc><lastmod>)[^<]+',r'\g<1>2026-12-29',_sm)
open(ROOT+'/sitemap.xml','w').write(_sm)
print('seo tier1 2026-12-29 done')

# ===== Competitor/CognoSpace implementation 2026-12-31 (boss: do it to ours) =====
# Ethical original: page-type/intent only. Std3-12, contact-for-price, no AR/VR/affiliation.
_CI_CHANGED=set()
def _ci_sec(slug,kicker,h,body,marker):
    html='<section><div class="kicker reveal">'+kicker+'</div><h2 class="reveal">'+h+'</h2>'+body+'</section>'
    _f,_t=_fx_load(slug)
    if marker in _t: return
    _t=_t.replace('</main>','<!--'+marker+'-->'+html+'</main>',1); open(_f,'w',encoding='utf-8').write(_t); _CI_CHANGED.add(slug)
_ci_sec('lab-that-actually-runs/','Proof, not adjectives','What a running lab shows every week.',
 _fx_table(['Evidence','What the principal sees','How often'],[
 ['Weekly timetable','Named period for every section, Std 3–12','Every week'],
 ['Named trained teacher','Teacher name + cover teacher if absent','Every period'],
 ['Session log','Project, attendance, kit health, next step','Every session'],
 ['Student product + pitch','Build students explain in their own words','Every project'],
 ['Principal Evidence Pack','Utilisation, photos with permission, issues fixed','Monthly']],
 'Sample evidence structure. KRIYAAVID does not invent school counts or results; your pack records your school only.'),'data-ci="proof"')
_ci_sec('composite-skill-lab/','Std 3–12 continuity','One lab pathway from Std 3 to Std 12.',
 _fx_table(['Band','Focus','Student outcome'],[
 ['Std 3–5','CT, simple circuits, robotics foundations','Build, test, explain'],
 ['Std 6–8','Kaushal Bodh, CT & AI, electronics, IoT','Project + portfolio'],
 ['Std 9–10','Python, AI, IoT, fabrication depth','Working prototype'],
 ['Std 11–12','Capstone, entrepreneurship, research','Product + pitch']],
 'No grade-10 ceiling: challenge grows with the child, same running lab.'),'data-ci="progression"')
_ci_sec('composite-skill-lab-cost/','Scope transparency','Included, excluded, and who owns what.',
 _fx_table(['Item','Ask in writing','KRIYAAVID position'],[
 ['Furniture/computers','Included or school-provided?','Itemised in BOQ'],
 ['Kits + consumables','Year-1 and annual refill cost?','Listed separately'],
 ['Teacher/training','Named teacher, cover, certification?','Written teacher model'],
 ['Maintenance','Repair, replacement, response time?','Written support scope'],
 ['Ownership/exit','Who owns kits if contract ends?','Written before signing'],
 ['Taxes/total','GST and total payable?','Itemised, contact for price']],
 'Compare total cost of a running lab, not only first invoice. Email kriyaavid@gmail.com.'),'data-ci="scope"')
_ci_sec('locked-school-lab/','Both situations','No lab yet, or a lab that stays locked — both fixed.',
 '<p class="lead reveal">Where no skill lab exists yet, KRIYAAVID helps the school set up an advanced skill lab and run it — lab + toolkits + curriculum + trained teachers, Std 3–12.</p><p class="lead reveal">Where a lab already exists, KRIYAAVID upgrades it into an advanced skill lab that runs every week — not locked rooms. Existing usable kits are audited and reused where safe.</p>','data-ci="both-lines"')
_ci_sec('stem-teacher-training/','Who teaches','Trained teacher, cover, and certification — in writing.',
 _fx_table(['Question','Answer to demand'],[
 ['Who teaches weekly?','Named trained co-teacher with your faculty'],
 ['If teacher absent?','Cover protocol agreed before term starts'],
 ['Faculty growth?','L1–L3 internal certification pathway'],
 ['Evidence?','Session log + monthly Principal Evidence Pack']]),'data-ci="teacher"')
_ci_sec('free-skill-lab-demo/','20-minute demo agenda','What the principal sees in the free demo.',
 _fx_table(['Minute','You see'],[['0–5','Your room, sections and timetable fit'],['5–12','Live project + curriculum map Std 3–12'],['12–17','Teacher model, evidence pack, scope sheet'],['17–20','Itemised BOQ inputs, contact for price']]),'data-ci="demo-agenda"')
# Bundle items 3-4 FAQ visible=schema
_ac_faq('cbse-composite-skill-lab-requirements/',[
 ('How is Kaushal Bodh assessed in Std 6–8?','CBSE guidance suggests about 20% theory and 80% practical: written work 10, viva 30, activity book 30, portfolio 10 and teacher observation 20. Confirm the current CBSE document for your school.'),
 ('Can an existing ATL, IT or Home Science lab become the Composite Skill Lab?','CBSE guidelines Chapter 6: an existing ATL, IT lab or Home Science lab cannot be converted into a Composite Skill Lab. A Makers Space may convert only if it meets the specifications. Plan the composite space honestly and reuse suitable tools for learning.')],
 'data-ci="bundle-faq"'); _CI_CHANGED.add('cbse-composite-skill-lab-requirements/')
_ac_faq('atl-vs-composite-skill-lab/',[
 ('Can we convert our existing lab into a Composite Skill Lab?','It depends on the room type. CBSE guidelines Chapter 6 say ATL, IT and Home Science labs cannot convert; a Makers Space may if specifications are met. KRIYAAVID audits first, then upgrades or sets up an advanced skill lab that runs every week.')],
 'data-ci="conversion-faq"'); _CI_CHANGED.add('atl-vs-composite-skill-lab/')
# llms additions
for _fn in ('llms.txt','llms-full.txt'):
    _p=ROOT+'/'+_fn; _t=open(_p,encoding='utf-8').read()
    _add='\n- Running-lab proof: weekly timetable, named trained teacher + cover, session log, student product/pitch, monthly Principal Evidence Pack. Std 3–12 progression bands 3–5/6–8/9–12. Scope included/excluded sheet before signing. Contact for price: kriyaavid@gmail.com\n'
    if 'Running-lab proof:' not in _t: open(_p,'w',encoding='utf-8').write(_t+_add)
_CI_CHANGED.add('best-composite-skill-lab-provider-bengaluru/')
for _slug in sorted(_CI_CHANGED):
    _f=ROOT+'/'+_slug+'index.html'; _t=open(_f,encoding='utf-8').read()
    _t=re.sub(r'Updated 2026-12-\d\d','Updated 2026-12-31',_t)
    _t=re.sub(r'"dateModified": ?"2026-12-\d\d"','"dateModified":"2026-12-31"',_t)
    open(_f,'w',encoding='utf-8').write(_t)
_sm=open(ROOT+'/sitemap.xml').read()
for _slug in sorted(_CI_CHANGED):
    _sm=re.sub(r'(<loc>'+re.escape(BASE)+'/'+re.escape(_slug)+r'</loc><lastmod>)[^<]+',r'\g<1>2026-12-31',_sm)
open(ROOT+'/sitemap.xml','w').write(_sm)
print('competitor implementation 2026-12-31 changed',sorted(_CI_CHANGED))

# Jan1 boss-approved deadline circular section: date only that slug
_f=ROOT+'/cbse-skill-lab-deadline-2027/index.html'; _t=open(_f,encoding='utf-8').read()
_t=re.sub(r'Updated 2026-12-\d\d','Updated 2027-01-01',_t)
_t=re.sub(r'"dateModified": ?"2026-12-\d\d"','"dateModified":"2027-01-01"',_t)
open(_f,'w',encoding='utf-8').write(_t)
_sm=open(ROOT+'/sitemap.xml').read()
_sm=re.sub(r'(<loc>'+re.escape(BASE)+'/cbse-skill-lab-deadline-2027/</loc><lastmod>)[^<]+',r'\g<1>2027-01-01',_sm)
open(ROOT+'/sitemap.xml','w').write(_sm)
print('deadline circular 2027-01-01 done')

# Jan1 boss-approved equipment Kaushal/CT-AI section: date only that slug
_f=ROOT+'/composite-skill-lab-equipment-list/index.html'; _t=open(_f,encoding='utf-8').read()
_t=re.sub(r'Updated 2026-12-\d\d','Updated 2027-01-01',_t)
_t=re.sub(r'"dateModified": ?"2026-12-\d\d"','"dateModified":"2027-01-01"',_t)
open(_f,'w',encoding='utf-8').write(_t)
_sm=open(ROOT+'/sitemap.xml').read()
_sm=re.sub(r'(<loc>'+re.escape(BASE)+'/composite-skill-lab-equipment-list/</loc><lastmod>)[^<]+',r'\g<1>2027-01-01',_sm)
open(ROOT+'/sitemap.xml','w').write(_sm)
print('equipment kaushal-ctai 2027-01-01 done')

# Jan2 boss-approved deadline sources section: date only that slug
_f=ROOT+'/cbse-skill-lab-deadline-2027/index.html'; _t=open(_f,encoding='utf-8').read()
_t=re.sub(r'Updated 202[67]-\d\d-\d\d','Updated 2027-01-02',_t)
_t=re.sub(r'"dateModified": ?"202[67]-\d\d-\d\d"','"dateModified":"2027-01-02"',_t)
open(_f,'w',encoding='utf-8').write(_t)
_sm=open(ROOT+'/sitemap.xml').read()
_sm=re.sub(r'(<loc>'+re.escape(BASE)+r'/cbse-skill-lab-deadline-2027/</loc><lastmod>)[^<]+',r'\g<1>2027-01-02',_sm)
open(ROOT+'/sitemap.xml','w').write(_sm)
print('deadline sources 2027-01-02 done')
