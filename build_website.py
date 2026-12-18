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
SITE_UPDATED='2026-12-19'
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

NAV=[('Catalog','catalog/'),('Proposal & Quote','composite-lab/'),('Teachers','teacher-training/'),('Guides','seo/'),('Contact','contact/')]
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
'free-demo/':("How does a principal book a free KRIYAAVID demo?","Email kriyaavid@gmail.com or comment LAB on Instagram @kriyaavid to book a free 20-minute online demo of the composite skill lab, Std 3–12 curriculum map and trained-teacher model. Open daily 12:00 AM–11:30 PM; pricing is school-specific, contact for price."),
}
def answer_html(slug,desc=''):
    if not slug: return ''
    d=AI_ANSWERS.get(slug)
    q,a=d if d else ('What should a principal know first?',desc)
    src=''
    if any(k in slug for k in ('cbse','composite','kaushal','atl','skill-lab','inspection','locked','cost','equipment')):
        src='<p>Sources: CBSE Circular Skill-75/2024 (23 Aug 2024) and Circular Skill-13/2026 (20 Mar 2026), CBSE Composite Skill Lab guidelines — confirm the current circular on the official CBSE Academic website before approving space or spend.</p>'
    return f'<section class="reveal" aria-label="Direct answer"><div class="kicker">Direct answer</div><h2>{q}</h2><p class="lead">{a}</p>{src}<p>By Pavan H P, Co-founder, KRIYAAVID · Updated 19 December 2026 · Office: Bengaluru, Karnataka, India · <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a></p></section>'

RELATED={'cbse-composite-skill-lab-requirements/':[('cbse-skill-lab-deadline-2027/','the term-by-term timeline to August 2027')],
'composite-skill-lab/':[('composite-skill-lab-equipment-list/','equipment list by zone')],
'atl-tinkering-lab-india/':[('atl-vs-composite-skill-lab/','ATL vs composite skill lab, compared honestly')],
'robotics-lab-for-schools/':[('robotics-lab-vs-composite-skill-lab/','robotics-only or composite? the decision table')],
'skill-lab-setup-for-schools/':[('school-lab-utilisation-timetable/','how periods rotate by grade band')],
'composite-skill-lab-karnataka/':[('composite-skill-lab-icse-state-board/','for ICSE and State Board schools')],
'locations/bengaluru/':[('composite-skill-lab-icse-state-board/','ICSE and State Board planning in Bengaluru')],
'free-demo/':[('how-to-choose-stem-lab-partner/','how to choose a STEM lab partner')],
'catalog/':[('parents-coding-robotics-school/','what parents should ask about coding and robotics')],
'ai-lab-for-schools/':[('iot-lab-for-schools/','devices that sense and report back')],
'coding-curriculum-for-schools/':[('cybersecurity-for-students/','digital safety alongside coding')],
'innovation-lab-for-schools/':[('drone-lab-for-schools/','drones as the showcase layer')],
'composite-lab/':[('locked-school-lab/','reviving a locked or unused lab')],
'lab-that-actually-runs/':[('how-to-choose-stem-lab-partner/','how to choose a STEM lab partner'),('locked-school-lab/','reviving a locked or unused lab')]}
def related_html(slug,rel,body):
    items=[(t,a) for t,a in RELATED.get(slug,[]) if t not in body]
    if not items: return ''
    links=' · '.join(f'<a href="{rel}{t}">{a}</a>' for t,a in items)
    return f'<section><div class="kicker reveal">Keep planning</div><p class="lead reveal">Next, read {links}.</p></section>'
def page(slug,title,desc,body,hero_h=None,hero_p=None,hero_img='new-hero-composite-lab.jpg',hero_cap='Students build. Not just study.',keywords=None,faq=None,service=True):
    keywords=keywords or ['KRIYAAVID','composite skill lab','STEM lab for schools','robotics lab','ATL tinkering lab','STEM toolkits','trained teachers','Std 3-12']
    depth=(slug.strip('/').count('/')+1) if slug else 0; rel=('../'*depth) if depth else './'
    full_title=title if 'KRIYAAVID' in title else title+' | KRIYAAVID'
    # Visible breadcrumb mirrors BreadcrumbList schema exactly (hub -> guide/money page).
    _GUIDE_SLUGS={'composite-skill-lab','stem-lab-for-schools','robotics-lab-for-schools','atl-tinkering-lab','robot-kit-for-schools','stem-kits-for-schools','ai-lab-for-schools','iot-lab-for-schools','coding-curriculum-for-schools','kaushal-bodh','innovation-lab-for-schools','3d-printing-lab-for-schools','cybersecurity-for-students','stem-teacher-training','electronics-lab-for-schools','drone-lab-for-schools','take-home-stem-kits','skill-lab-setup-for-schools','stem-education-india','free-skill-lab-demo','cbse-composite-skill-lab-requirements'}
    _CRUMB_LABEL={'catalog/':'Project Catalog','composite-lab/':'Composite Skill Lab Proposal & Compliance','ai-ct-lab/':'AI & CT Lab','teacher-training/':'Teacher Training','incubation/':'Incubation','makerspace-manager/':'Makerspace Manager','csr-partners/':'CSR & Partners','about/':'About','free-demo/':'Free Demo','contact/':'Contact','faq/':'FAQ','seo/':'Guides','composite-skill-lab-karnataka/':'Karnataka','atl-tinkering-lab-india/':'ATL in India','locations/':'Locations','locations/bengaluru/':'Bengaluru','composite-skill-lab-chandigarh/':'Chandigarh','fabbay-fabrication-lab/':'FabBay Fabrication Lab'}
    _label=_CRUMB_LABEL.get(slug,title)
    crumbs=[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"}]
    _parent=None
    if slug.rstrip('/') in _GUIDE_SLUGS: _parent=('Guides','seo/')
    elif slug in ('locations/bengaluru/','composite-skill-lab-karnataka/','atl-tinkering-lab-india/','composite-skill-lab-chandigarh/'): _parent=('Locations','locations/')
    if _parent: crumbs.append({"@type":"ListItem","position":2,"name":_parent[0],"item":BASE+"/"+_parent[1]})
    if slug: crumbs.append({"@type":"ListItem","position":len(crumbs)+1,"name":_label,"item":f"{BASE}/{slug}"})
    crumb_html=''
    if slug:
        _items=[f'<li><a href="{rel}">Home</a></li>']
        if _parent: _items.append(f'<li><a href="{rel}{_parent[1]}">{_parent[0]}</a></li>')
        _items.append(f'<li aria-current="page">{esc(_label)}</li>')
        crumb_html='<nav class="crumbs" aria-label="Breadcrumb"><ol>'+''.join(_items)+'</ol></nav>'
    nav=''.join(f'<a href="{rel}{u}"'+(' aria-current="page"' if slug==u else '')+f'>{n}</a>' for n,u in NAV)+f'<a class="cta" href="{rel}free-demo/"'+(' aria-current="page"' if slug=='free-demo/' else '')+'>Free Demo</a>'
    graph=[{"@type":["Organization","EducationalOrganization"],"@id":BASE+"/#organization","name":"KRIYAAVID","alternateName":"Kriyaavid","slogan":"BUILD THE FUTURE","email":"kriyaavid@gmail.com","url":BASE+"/","logo":{"@type":"ImageObject","url":BASE+"/assets/kriyaavid-crest.png"},"description":"KRIYAAVID (spelled K-R-I-Y-A-A-V-I-D), with its office in Bengaluru, Karnataka, builds composite skill labs, STEM toolkits, curriculum and trained teachers for Std 3–12 schools in India.","location":{"@type":"Place","name":"KRIYAAVID Office, Bengaluru","address":{"@type":"PostalAddress","addressLocality":"Bengaluru","addressRegion":"Karnataka","addressCountry":"IN"}},"disambiguatingDescription":"KRIYAAVID, spelled K-R-I-Y-A-A-V-I-D, BUILD THE FUTURE, is a composite skill lab, STEM toolkit, curriculum and trained-teacher provider for Std 3-12 schools in India, office in Bengaluru, Karnataka; free demos online for schools across India.","knowsAbout":["Composite skill labs","CBSE composite skill lab","Atal Tinkering Lab support","STEM labs for schools","Robotics labs","Robot kits","AI labs for schools","IoT labs","Coding and computational thinking","Kaushal Bodh","Cybersecurity education","STEM teacher training"],"contactPoint":{"@type":"ContactPoint","email":"kriyaavid@gmail.com","contactType":"sales","areaServed":"IN","availableLanguage":["en","hi","kn"]},"sameAs":["https://www.instagram.com/kriyaavid/","https://www.facebook.com/kriyaavid","https://www.youtube.com/@KRIYAAVID","https://www.threads.com/@kriyaavid","https://x.com/kriyaavid","https://www.pinterest.com/kriyaavid/","https://medium.com/@kriyaavid","https://www.quora.com/profile/Kriyavid","https://www.reddit.com/user/kriyaavid/"],"openingHours":"Mo-Su 00:00-23:30","openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:30"}],"founder":{"@type":"Person","name":"Pavan H P","jobTitle":"Co-founder"},"areaServed":[{"@type":"City","name":"Bengaluru"},{"@type":"State","name":"Karnataka"},{"@type":"Country","name":"India"}]},
           {"@type":"WebSite","@id":BASE+"/#website","name":"KRIYAAVID","alternateName":"Kriyaavid","url":BASE+"/","inLanguage":"en-IN","publisher":{"@id":BASE+"/#organization"}},
           {"@type":"WebPage","@id":f"{BASE}/{slug}#webpage","name":full_title,"dateModified":SITE_UPDATED,"description":desc,"keywords":", ".join(keywords or []),"url":f"{BASE}/{slug}","inLanguage":"en-IN","isPartOf":{"@id":BASE+"/#website"},"about":{"@id":BASE+"/#organization"},"author":{"@type":"Person","name":"Pavan H P","jobTitle":"Co-founder, KRIYAAVID"},"abstract":(AI_ANSWERS.get(slug,('',desc))[1])},
           {"@type":"BreadcrumbList","@id":f"{BASE}/{slug}#breadcrumb","itemListElement":crumbs}]
    if service: graph.insert(3,{"@type":"Service","@id":f"{BASE}/{slug}#service","url":f"{BASE}/{slug}","name":title,"serviceType":title,"keywords":", ".join(keywords or []),"provider":{"@id":BASE+"/#organization"},"areaServed":[{"@type":"State","name":"Karnataka"},{"@type":"Country","name":"India"}],"audience":{"@type":"EducationalAudience","educationalRole":"principal"}})
    if slug=='catalog/': graph.append({"@type":"ItemList","name":"KRIYAAVID 13 STEM project kits Std 3-12","numberOfItems":13,"itemListElement":[{"@type":"ListItem","position":i+1,"name":n} for i,n in enumerate(['Fridge Door-Open Smart Alarm','Programmable LED Dot-Matrix Clock','Solar Motion Street Light','Pomodoro Focus Desk Timer','Maze-Solving Line Follower','Smart Drip Irrigation Monitor','Weight-Sense Smart Pantry','Classroom Air-Quality Sentinel','Smart Household Energy Meter','Borewell Water-Level GSM Monitor','Gesture-Controlled Robotic Arm','Voice Assistant for Elders','Delivery Robot'])]})
    if faq: graph.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]})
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
</div><figure class="hero-photo"><img src="{IMGS[hero_img]}" alt="{esc(hero_cap)}"{img_attrs(hero_img)} fetchpriority="high">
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
    body=re.sub(r'(<img data-img="[^"]+" src=")[^"]+(")',r'\g<1>data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7\g<2>',body)
    bundle,bundle_v=img_bundle(slug,needed)
    prefetch='' if slug=='free-demo/' else f'<link rel="prefetch" href="{rel}free-demo/">'
    kw_meta=f'<meta name="keywords" content="{esc(", ".join(keywords))}">' if keywords else ''
    verify='<meta name="google-site-verification" content="73xBOlEW2d31prcPwJn0dgYMV2UYkFQA8pM4TerFn-Q">' if not slug else ''
    doc=f"""<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{verify}
<title>{esc(full_title)}</title><meta name="description" content="{esc(desc)}">{kw_meta}
<meta name="robots" content="index,follow,max-image-preview:large"><link rel="canonical" href="{BASE}/{slug}">
<meta property="og:type" content="website"><meta property="og:site_name" content="KRIYAAVID"><meta property="og:locale" content="en_IN"><meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{BASE}/{slug}"><meta property="og:image" content="{BASE}/assets/kriyaavid-cover.jpg"><meta property="og:image:width" content="1640"><meta property="og:image:height" content="924"><meta property="og:image:alt" content="KRIYAAVID — BUILD THE FUTURE, composite skill labs for Std 3-12">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(full_title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{BASE}/assets/kriyaavid-cover.jpg"><meta name="theme-color" content="#071633">
<meta name="referrer" content="strict-origin-when-cross-origin"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data: https://www.google-analytics.com https://www.googletagmanager.com; style-src 'self' 'unsafe-inline'; script-src 'self' https://www.googletagmanager.com; font-src 'self' data:; connect-src 'self' https://www.google-analytics.com https://region1.google-analytics.com https://analytics.google.com https://script.google.com https://script.googleusercontent.com; base-uri 'self'; form-action 'self' mailto: https://script.google.com">
<link rel="icon" type="image/webp" href="{IMGS['kriyaavid-crest.png']}"><link rel="apple-touch-icon" href="{rel}assets/kriyaavid-crest.png"><link rel="manifest" href="{rel}manifest.webmanifest">
<link rel="alternate" type="text/plain" title="KRIYAAVID llms.txt" href="{BASE}/llms.txt">
<link rel="dns-prefetch" href="https://www.googletagmanager.com"><link rel="stylesheet" href="{rel}assets/style.css?v={CSS_V}"><script src="{rel}assets/analytics.js?v={AN_V}" defer></script><noscript><style>.reveal{{opacity:1;transform:none}}</style></noscript>
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False,separators=(',',':'))}</script></head><body>
<a class="skip" href="#main">Skip to content</a>
<header><a href="{rel}" aria-label="KRIYAAVID home"><img class="crest" src="{IMGS['kriyaavid-crest.png']}" alt="KRIYAAVID crest logo" width="52" height="52"></a>
<a class="brand" href="{rel}">KRIYAAVID<small>BUILD THE FUTURE</small></a>
<button class="burger" aria-expanded="false" aria-controls="main-nav" aria-label="Open menu">☰</button><nav id="main-nav" aria-label="Main">{nav}</nav></header>
{hero}<main id="main" tabindex="-1">{crumb_html}{answer_html(slug,desc)}{body}{related_html(slug,rel,body)}{situation_html(slug,rel)}</main>
<footer><div class="cols">
<div><h3>KRIYAAVID</h3><p>The Complete School Innovation Ecosystem for Std 3–12. Composite skill labs, STEM toolkits, curriculum and trained teachers — robotics, AI, IoT and cybersecurity for CBSE, ICSE and State Board schools in India.</p><p><b>BUILD THE FUTURE</b></p></div>
<div><h3>Explore</h3><p><a href="{rel}catalog/">Project Catalog</a></p><p><a href="{rel}composite-lab/">Proposal &amp; Compliance</a></p><p><a href="{rel}teacher-training/">Teacher Training</a></p><p><a href="{rel}about/">About KRIYAAVID</a></p><p><a href="{rel}faq/">FAQ</a></p><p><a href="{rel}contact/">Contact</a></p><p><a href="{rel}privacy/">Privacy &amp; Terms</a></p></div>
<div><h3>Guides</h3><p><a href="{rel}composite-skill-lab/">Composite Skill Lab</a></p><p><a href="{rel}cbse-composite-skill-lab-requirements/">CBSE Lab Requirements</a></p><p><a href="{rel}composite-skill-lab-karnataka/">Composite Lab in Karnataka</a></p><p><a href="{rel}locations/bengaluru/">Bengaluru Schools</a></p><p><a href="{rel}atl-tinkering-lab/">ATL Tinkering Lab</a></p><p><a href="{rel}seo/">All guides</a></p></div>
<div><h3>Contact</h3><p><a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a></p><p><a href="https://www.instagram.com/kriyaavid/" target="_blank" rel="noopener noreferrer">Instagram @kriyaavid</a></p><p><a href="https://www.facebook.com/kriyaavid" target="_blank" rel="noopener noreferrer">Facebook @kriyaavid</a></p><p><a href="https://www.youtube.com/@KRIYAAVID" target="_blank" rel="noopener noreferrer">YouTube @KRIYAAVID</a></p><p><a href="https://www.threads.com/@kriyaavid" target="_blank" rel="noopener noreferrer">Threads @kriyaavid</a></p><p><a href="https://x.com/kriyaavid" target="_blank" rel="noopener noreferrer">X @kriyaavid</a></p><p><a href="https://www.pinterest.com/kriyaavid/" target="_blank" rel="noopener noreferrer">Pinterest @kriyaavid</a></p><p><a href="https://medium.com/@kriyaavid" target="_blank" rel="noopener noreferrer">Medium @kriyaavid</a></p><p><a href="https://www.quora.com/profile/Kriyavid" target="_blank" rel="noopener noreferrer">Quora @Kriyavid</a></p><p><a href="https://www.reddit.com/user/kriyaavid/" target="_blank" rel="noopener noreferrer">Reddit u/kriyaavid</a></p><p>Office: Bengaluru, Karnataka, India</p><p>Open daily 12:00 AM–11:30 PM</p><p>Contact for price — school-specific quotes.</p><p><a href="https://g.page/r/Cbtujj6_QVneEBM/review" target="_blank" rel="noopener noreferrer">Review KRIYAAVID on Google</a> — genuine customers only, please.</p></div></div>
<div class="fine">Share this page: <a href="https://wa.me/?text={full_title}%20{BASE}/{slug}" target="_blank" rel="noopener noreferrer">WhatsApp</a> · <a href="https://www.facebook.com/sharer/sharer.php?u={BASE}/{slug}" target="_blank" rel="noopener noreferrer">Facebook</a> · <a href="https://twitter.com/intent/tweet?text={full_title}&amp;url={BASE}/{slug}" target="_blank" rel="noopener noreferrer">X</a> · <a href="https://pinterest.com/pin/create/button/?url={BASE}/{slug}&amp;description={full_title}" target="_blank" rel="noopener noreferrer">Pinterest</a><br>This site uses Google Analytics to understand visits. Photography is illustrative of KRIYAAVID lab programmes. Board requirements: confirm the current circular for your board. © KRIYAAVID — BUILD THE FUTURE.</div></footer>
<div class="sticky-cta"><a class="a" href="{rel}free-demo/">Free Demo</a><a class="b" href="mailto:kriyaavid@gmail.com">Email Us</a></div>
<script src="{rel}assets/app.js?v={JS_V}" data-img-bundle="{rel}assets/img/{bundle}?v={bundle_v}" defer></script>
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
('How does it link to Kaushal Bodh / CT & AI?','Games and lesson packs map to Kaushal Bodh (Std 6–8) and the CT & AI curriculum (Std 3–8) inside the timetable. Confirm your board’s current circular.'),('Which classes are CT & AI for?','CBSE Computational Thinking & AI runs Classes 3–8 from session 2026-27. KRIYAAVID maps games and builds to it, then extends Std 9–12 into Python, AI projects and capstones inside our Std 3–12 programme. Confirm the latest CBSE circular.'),('Can parents try the games at home?','Yes — the browser games need no install or account, so families can see the thinking skills students then apply to real devices in school periods.'),('How many CT & AI hours should we timetable?','Planning guidance referencing Acad-18/2026: about 50 hours a year for Std 3–5 and about 100 hours a year for Std 6–8, mapped into regular periods with lesson packs and trained co-teachers, then extended into Std 9–12 AI projects inside our Std 3–12 programme. Confirm the latest CBSE circular.'),('What is Acad-18/2026?','The CBSE academic reference schools use when planning Computational Thinking & AI periods for Std 3–8. KRIYAAVID lesson packs map games and device builds to those themes; confirm the current circular for your school.')],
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
('Teacher training','KRIYAAVID L1–L3 internal certification and co-teaching, so no lab ever opens with an untrained teacher.','<a href="stem-teacher-training/">In-school STEM teacher training →</a>')])}
<p class="reveal" style="margin-top:26px"><a class="btn dark-btn" href="seo/">Browse all guides →</a></p></section>
{cta_dark('./')}
"""
page('','Composite Skill Labs & STEM Toolkits Std 3–12',
'KRIYAAVID builds composite skill labs for Std 3–12 — lab, STEM toolkits, curriculum and trained teachers in one loop. Free 20-min demo: kriyaavid@gmail.com',
home,'A composite skill lab your students <em>actually use</em> — every week.',
'Lab, STEM toolkits, Std 3–12 curriculum and trained teachers as one system for CBSE, ICSE and State Board schools. Office in Bengaluru; free demo online, anywhere in India.',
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
<section><div class="kicker reveal">CT & AI curriculum</div><h2 class="reveal">Three pillars, Std 3–12.</h2>"""+cards([(t,d,'') for t,d in [('Algorithmic logic','Sequencing, loops, conditionals and debugging games.'),('Pattern & data','Patterns, sorting, binary and data-detective games.'),('Decomposition','Break big problems into buildable steps.'),('AI that sees','Vision and classification demos with real devices.'),('AI that senses','Sensor data, prediction and feedback loops.'),('Lesson packs','Board-mapped packs for every game, Std 3–12.')]])+'</section>'+'<section><div class="kicker reveal">From games to devices</div><h2 class="reveal">Play first. Then build<br>what the game taught.</h2><p class="lead reveal">A pattern game becomes a coded LED clock. Robot steps become a line follower that has to survive a real floor. Binary cards become sensor data students can read and act on. That bridge — screen logic to working device — is where computational thinking stops being a worksheet.</p><p class="reveal">The full pathway sits in the <a href="../coding-curriculum-for-schools/">coding and computational thinking curriculum</a>, applied projects in the <a href="../ai-lab-for-schools/">AI lab guide</a>, and board-theme mapping in <a href="../kaushal-bodh/">Kaushal Bodh (Std 6–8)</a> — CT &amp; AI board curriculum Std 3–8, extended across Std 3–12 in regular periods.</p></section><section><div class="kicker reveal">CT & AI · Std 3–8 board curriculum</div><h2 class="reveal">Six thinking skills, practised weekly.</h2><p class="lead reveal"><b>Decomposition</b> — break a big problem into buildable steps. <b>Pattern recognition</b> — spot what repeats. <b>Abstraction</b> — keep what matters. <b>Algorithm design</b> — sequence steps a robot can follow. <b>Data analysis</b> — collect and question sensor data. <b>Troubleshooting</b> — find the bug, fix one thing, test again.</p><p class="lead reveal">CBSE’s CT & AI curriculum runs Classes 3–8 from session 2026-27; KRIYAAVID lesson packs map games and builds to it, then extend Std 9–12 into Python, AI projects and capstones. Confirm the latest CBSE circular.</p></section><section><div class="kicker reveal">Hours & circular · planning guidance</div><h2 class="reveal">Acad-18/2026 hours, mapped into real periods.</h2><p class="lead reveal">Principals planning CT &amp; AI reference <b>Acad-18/2026</b> and timetable guidance of about <b>50 hours a year for Std 3–5</b> and about <b>100 hours a year for Std 6–8</b>. KRIYAAVID maps those hours band by band — Std 3–5: sequencing, patterns and block-coding games that become simple devices; Std 6–8: Python basics, data and sensor builds that see, sense and report back — then extends Std 9–12 into applied AI and capstones inside the Std 3–12 programme. Confirm the latest CBSE circular for your school.</p><p class="reveal">CT &amp; AI sits beside <a href="../kaushal-bodh/">Kaushal Bodh (Std 6–8, about 110 hours a year)</a> in the same composite skill lab, so one room, one teacher model and one evidence file cover both mandates. Space and deadline planning: <a href="../cbse-composite-skill-lab-requirements/">Skill-13/2026 requirements</a> — 600 sq ft or 2×400 sq ft, affiliated schools by 22 August 2027.</p></section>'+faq_html(PAGE_FAQS['ai-ct-lab/'])+cta_dark('../')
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
('composite-skill-lab','Composite Skill Lab for Schools Std 3–12','Composite skill lab setup for CBSE, ICSE & State Board schools, Std 3–12 — equipment, curriculum and trained teachers. Contact kriyaavid@gmail.com for a BOQ.','Composite Skill Lab for Schools, <em>Std 3–12</em>','A composite skill lab that actually gets used should not stay locked. KRIYAAVID brings the lab, toolkits, Std 3–12 curriculum and trained teachers together, so robotics, AI, IoT and cybersecurity become part of the normal school timetable — not an occasional event.','01-robotics-students-project.jpg'),
('stem-lab-for-schools','STEM Lab for Schools in India Std 3–12','Complete STEM lab for schools: robotics, coding, AI, IoT, electronics and 3D printing with curriculum and trained teachers. Free demo for principals.','The Complete STEM Lab <em>for Your School</em>','Most schools don’t need more equipment; they need a working system. KRIYAAVID’s STEM lab combines hands-on toolkits, a Std 3–12 curriculum and trained teachers so every class builds, codes and tests real projects.','03-children-robotics-together.jpg'),
('robotics-lab-for-schools','Robotics Lab for Schools Std 3–12','Robotics lab for schools with robot kits, coding curriculum and trained teachers for Std 3–12. Students build, code and test. Book a free demo.','Robotics Lab for Schools, <em>Std 3–12</em>','Students build, not just study. In a KRIYAAVID robotics lab, students design robot cars, wire circuits, write code, test, fail and build again — level by level from Std 3 to Std 12, guided by trained teachers.','05-teen-robotics-workshop.jpg'),
('atl-tinkering-lab','ATL & Tinkering Lab Support for Schools','ATL and tinkering lab support for schools: setup, kits, curriculum and teacher training, Std 3–12. Turn your ATL into a daily innovation space. Free demo.','ATL & Tinkering Lab Support <em>for Schools</em>','An Atal Tinkering Lab creates impact only when students use it every week. KRIYAAVID supports tinkering labs with structured Std 3–12 projects, maintained toolkits and trained teachers, so the lab stays active all year.','07-teens-robotics-teamwork.jpg'),
('robot-kit-for-schools','Robot Kits for Schools Std 3–12','Classroom robot kits for Std 3–12 with curriculum and teacher training. Build, code and compete. Contact kriyaavid@gmail.com for price and demo.','Robot Kits for Schools, <em>Std 3–12</em>','A robot kit is only as good as the lesson around it. KRIYAAVID robot kits come with grade-wise build guides, coding activities and trained-teacher support, so students complete working robots — not half-built models.','04-student-robot-proud.jpg'),
('stem-kits-for-schools','STEM Kits & Toolkits for Schools, Std 3–12','STEM kits and toolkits for schools Std 3–12: robotics, electronics, IoT, AI and 3D printing, with curriculum and trained teachers. Contact for price.','STEM Kits & Toolkits for Schools, <em>Std 3–12</em>','From first circuits in Std 3 to AI vision projects in Std 12, KRIYAAVID STEM toolkits are mapped level by level to what students can build, code and explain.','08-girl-robot-project.jpg'),
('ai-lab-for-schools','AI Lab & Coding Curriculum for Schools','AI lab and coding curriculum for Std 3–12: block coding to Python, machine learning basics and real projects, with trained teachers. Book a free demo.','AI Lab & Coding Curriculum <em>for Schools</em>','AI students can build with. This is the lab-and-toolkit page; for computational-thinking games see AI & CT, and for the level-by-level syllabus see the coding curriculum guide. KRIYAAVID’s AI lab moves students from block coding to Python and applied AI projects — sensors, vision and automation — with a curriculum designed for school timetables.','10-students-laptops-teacher.jpg'),
('iot-lab-for-schools','IoT Lab for Schools Std 3–12','IoT lab for schools Std 3–12: sensors, smart greenhouse, water and energy projects with curriculum and trained teachers. Free 20-min demo for principals.','IoT Lab for Schools, <em>Std 3–12</em>','Smart greenhouse, water management, solar tracking — KRIYAAVID IoT projects teach sensors, data and automation through problems students can see in their own school and city.','15-science-students-lab.jpg'),
('coding-curriculum-for-schools','Coding & Computational Thinking Curriculum','Std 3–12 coding curriculum: block coding, Python, robotics and AI, aligned to school boards with trained teachers. Request the curriculum map.','Coding, Level by Level, <em>Std 3–12</em>','Computational thinking grows in stages. KRIYAAVID’s coding curriculum sequences block coding, Python, robotics and AI across Std 3–12, with assessments teachers can actually run.','10-students-laptops-teacher.jpg'),
('kaushal-bodh','Kaushal Bodh Std 6–8 Skill Education Support','Kaushal Bodh Std 6–8 implementation: 3 Forms of Work, projects, assessment, composite lab, kits and trained teachers. Email kriyaavid@gmail.com for a free demo.','Kaushal Bodh Std 6–8, <em>Implemented in Your Timetable</em>','In CBSE schools Kaushal Bodh is the Std 6–8 skill-education subject — offered mandatorily in Classes VI–VIII from session 2026-27 — built on three Forms of Work: Life Forms, Machines & Materials, and Human Services. KRIYAAVID’s wider Std 3–12 programme prepares juniors for it and extends seniors beyond it, with lab, kits, curriculum and teachers together. Confirm current board circulars.','06-teacher-students-robotics-table.jpg'),
('innovation-lab-for-schools','Innovation Lab for Schools in India','School innovation lab with robotics, AI, IoT, 3D printing, curriculum and trained teachers for Std 3–12. Book a free principal demo.','Innovation Lab for Schools, <em>Not Expensive Furniture</em>','A lab without a trained teacher is just expensive furniture. KRIYAAVID’s innovation lab pairs modern toolkits with curriculum and co-teaching, so innovation happens in regular periods.','01-robotics-students-project.jpg'),
('3d-printing-lab-for-schools','3D Printing Lab (FabBay) for Schools','3D printing and digital fabrication lab for Std 3–12 with design curriculum and trained teachers. Students design, print and pitch real products.','3D Printing Lab (FabBay) <em>for Schools</em>','In the KRIYAAVID FabBay, students move from sketch to CAD to printed product — then cost it, brand it and pitch it like young founders.','new-fabbay-3d-printing.jpg'),
('cybersecurity-for-students','Cybersecurity Curriculum for Std 3–12','Age-appropriate cybersecurity and digital safety curriculum for Std 3–12 students, with labs and trained teachers. Contact kriyaavid@gmail.com.','Cybersecurity Curriculum for Students, <em>Std 3–12</em>','Students live online; schools must teach them to stay safe and think critically there. KRIYAAVID’s cybersecurity track builds digital safety, ethics and technical foundations grade by grade.','10-students-laptops-teacher.jpg'),
('stem-teacher-training','In-School STEM Teacher Training','In-school STEM teacher training for your existing staff: robotics, coding, AI and skill-lab confidence with co-teaching support, Std 3–12. Free demo.','In-School STEM Teacher Training <em>for Your Existing Teachers</em>','The biggest reason labs stay locked is teacher confidence. KRIYAAVID trains and co-teaches with your teachers through KRIYAAVID L1–L3 internal certification, so skill periods run inside your timetable.','02-teacher-children-electronics.jpg'),
('electronics-lab-for-schools','Electronics & Embedded Systems Lab','Electronics and embedded systems lab for Std 3–12: circuits, sensors, microcontrollers and automation projects, with curriculum and trained teachers.','Electronics & Embedded Systems Lab <em>for Schools</em>','From first LED circuits to sensor-driven automation, KRIYAAVID’s electronics lab teaches embedded systems through building, measuring and debugging real projects.','02-teacher-children-electronics.jpg'),
('drone-lab-for-schools','Drone Lab & STEM Club for Schools','Drone lab, robotics club and innovation exhibition support for Std 3–12 schools, with trained teachers and safety-first curriculum. Book a demo.','Drone Lab & STEM Club <em>for Schools</em>','Clubs fail when they depend on one enthusiast. KRIYAAVID runs drone and robotics clubs with structured levels, safety routines and trained teachers, ending in a student showcase.','07-teens-robotics-teamwork.jpg'),
('take-home-stem-kits','Take-Home STEM Kits, Std 3–12','Take-home STEM kits for Std 3–12 with guided levels — homework that moves. Contact kriyaavid@gmail.com for price and a school demo.','Take-Home STEM Kits <em>Students Build at Home</em>','Copy. Memorise. Forget. KRIYAAVID take-home kits replace passive homework with building: open the kit, build the robot, code it, watch it move — confidence parents can see.','08-girl-robot-project.jpg'),
('skill-lab-setup-for-schools','Skill Lab Setup & Installation for Schools','Skill lab setup, installation, maintenance and AMC support for schools, Std 3–12. Honest planning, itemised BOQ. Email kriyaavid@gmail.com.','Skill Lab Setup, Installation & AMC <em>for Schools</em>','Lab cost depends on school size, grades and scope — anyone quoting one price for every school is guessing. Tell us your student strength and goals; KRIYAAVID will design a Std 3–12 lab plan and quote transparently. Contact for price.','06-teacher-students-robotics-table.jpg'),
('stem-education-india','STEM Education in India, Std 3–12','STEM education in India: KRIYAAVID helps schools become future-ready with composite skill labs, STEM toolkits, curriculum and trained teachers, Std 3–12.','STEM Education in India, <em>Std 3–12</em>','The question for every school is simple: will your students only use technology, or learn to build it? KRIYAAVID’s complete ecosystem — lab, kits, curriculum, teachers — turns consumers into creators.','16-science-girl-experiment.jpg'),
('cbse-composite-skill-lab-requirements','CBSE Composite Skill Lab Requirements','CBSE composite skill lab requirements: space, equipment zones, trained teachers and the 22 Aug 2027 timeline. Std 3–12. kriyaavid@gmail.com','CBSE Composite Skill Lab Requirements, <em>Explained Simply</em>','Board guidance changes. Confirm the latest CBSE circular for your school before finalising space, equipment or timelines — this guide explains how to plan, it does not replace the circular. KRIYAAVID helps principals turn the requirements into a running lab: space, equipment zones, Std 3–12 curriculum and trained teachers as one system.','01-robotics-students-project.jpg'),
('free-skill-lab-demo','Free 20-Min Skill Lab Demo for Principals','Free 20-minute skill lab demo for principals: see the composite lab, curriculum map and teacher model for Std 3–12. Comment LAB or email kriyaavid@gmail.com.','Free 20-Min Skill Lab Demo <em>for Principals</em>','Principals: in 20 minutes, see the composite skill lab, the Std 3–12 curriculum map and how trained teachers run periods without extra burden on your staff. Comment LAB on our reels or email kriyaavid@gmail.com.','05-teen-robotics-workshop.jpg'),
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

GUIDE_EXTRA['kaushal-bodh']=GUIDE_EXTRA.get('kaushal-bodh','')+_extra('Kaushal Bodh hours, projects and the Kaushal Mela — planning guidance','Std 6–8 Kaushal Bodh runs on three Forms of Work — Life Forms, Machines &amp; Materials, and Human Services — with nine projects across Std 6–8 and planning guidance of about <b>110 hours a year</b> of project time. Sample mapping: a Life Forms project grows and measures a smart greenhouse; a Machines &amp; Materials project builds a sensor device students can repair; a Human Services project solves a real school need and is maintained by students. Each project ends documented — portfolio, viva and demonstration — and the year closes with a <b>Kaushal Mela</b> showcase for parents and leadership. KRIYAAVID maps the hours into your timetable with trained co-teachers inside the composite skill lab; confirm your board’s current circular, and pair it with <a href="../ai-ct-lab/">CT &amp; AI (Std 3–8)</a> planning under Acad-18/2026.')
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
{faq_html(GUIDE_FAQS.get(slug,FAQ_STD))}{cta_dark('../')}"""
    page(slug+'/',title,desc,body,h1,intro,img,title,keywords=kws,faq=GUIDE_FAQS.get(slug,FAQ_STD))

hub='<section><div class="kicker reveal">Plan, fund &amp; run the lab</div><h2 class="reveal">Start with the decision<br>in front of you.</h2><p class="lead reveal">The guides below explain the teaching. These pages cover the decision around it — proposal, funding, tracking and where we work.</p>'+cards([('Proposal, quotation &amp; compliance','Itemised BOQ, tender documentation and board-framework planning for management review.','<a href="../composite-lab/">Proposal &amp; compliance →</a>'),('Project catalog','13 term-wise STEM builds with BOM, wiring and code — contact for price.','<a href="../catalog/">Browse the catalog →</a>'),('Makerspace manager','Bench booking, safety gates, build evidence and student portfolios in My Lab.','<a href="../makerspace-manager/">My Lab workspace →</a>'),('CSR &amp; partners','Adopt-a-lab, kit grants and mentor hours that fund labs for government schools.','<a href="../csr-partners/">Fund a school lab →</a>'),('Karnataka &amp; Bengaluru','District and city planning for composite skill labs, Std 3–12.','<a href="../composite-skill-lab-karnataka/">Karnataka page →</a>'),('Locations &amp; ATL in India','Where KRIYAAVID works, and tinkering-lab support for schools across India.','<a href="../locations/">All locations →</a>')])+'</section><section><div class="kicker reveal">Guides for principals & teachers</div><h2 class="reveal">Everything you need to decide,<br>answered straight.</h2><p class="lead reveal">Twenty-one practical guides on labs, kits, curriculum and teacher training — each one grounded in the same closed loop: lab, toolkits, Std 3–12 curriculum and trained teachers.</p>'+cards([(g[1],g[2],f'<a href="../{g[0]}/">{g[1]} →</a>') for g in GUIDES])+'</section>'+cta_dark('../')
page('seo/','KRIYAAVID Guides — STEM & Skill Labs Std 3–12','KRIYAAVID guides: composite skill lab, robot kit, ATL tinkering lab, STEM lab, AI lab, Kaushal Bodh and more for Std 3–12 schools in India.',hub+faq_html(PAGE_FAQS['seo/']),'KRIYAAVID <em>guides.</em>','Practical answers for principals, teachers and parents — one working system behind every guide.','03-children-robotics-together.jpg','Students building together',keywords=KEYWORDS[:10],faq=PAGE_FAQS['seo/'],service=False)

# ================= KARNATAKA / BENGALURU / ATL-INDIA PAGES (approved 2026-12-17) =================
KA_AREAS='Bengaluru, Mysuru, Hubballi, Mangaluru, Belagavi, Davanagere, Ballari, Kalaburagi, Shivamogga, Tumakuru, Chikkamagaluru and Chitradurga'
def loc_body(rel,short,cards_items,extra,faq):
    return f"""<section><div class="kicker reveal">Short answer for principals</div><h2 class="reveal">What KRIYAAVID does here.</h2><p class="lead reveal">{short}</p><p class="reveal" style="color:#5a6478;font-size:.92rem">By the KRIYAAVID team · Updated 19 December 2026 · Service-area team — demos start online, visits on request. Confirm your board’s current circular.</p></section>
<section><div class="kicker reveal">One closed loop</div><h2 class="reveal">Lab + toolkits + curriculum + teachers.</h2>{cards(cards_items)}</section>
{extra}
<section><div class="kicker reveal">Grade bands</div><h2 class="reveal">Std 3–12, level by level.</h2>{cards([('Std 3–5 · Explore','Circuits, simple robots, block coding and first builds — wonder, wired.',''),('Std 6–8 · Build','Robotics, sensors, Python basics and IoT models that solve real problems.',''),('Std 9–10 · Create','AI, automation, 3D fabrication and product projects, pitched like founders.',''),('Std 11–12 · Innovate','Edge AI, cybersecurity, capstone products and career pathways.','')])}</section>
{faq_html(faq)}{cta_dark(rel)}"""
KA_FAQ=[('Does KRIYAAVID serve schools across Karnataka?','Yes — KRIYAAVID, with its office in Bengaluru, serves Karnataka schools including '+KA_AREAS+'. Start with a free 20-minute video demo; on-campus visits are arranged on request for qualified schools. Our office is in Bengaluru; we do not claim a branch office in every district.'),
('What space does a composite skill lab need?','Plan around 600 sq ft, or 2×400 sq ft where the board framework allows. Confirm your board’s current circular; we map benching, storage, charging, safety and section rotation to the room you actually have.'),
('What is the CBSE composite lab timeline?','Schools are planning toward the 22 Aug 2027 composite skill lab timeline in current CBSE skill-education guidance. Confirm the latest circular for your school — KRIYAAVID helps with layout, equipment, curriculum and teacher readiness either way.'),
('Which boards and classes are covered?','Std 3–12 for CBSE, ICSE and State Board schools, including Kaushal Bodh and Computational Thinking & AI themes.'),
('How much does a composite skill lab in Karnataka cost?','Pricing is school-specific — student strength, grades covered and scope decide the BOQ. Contact kriyaavid@gmail.com for price after the free demo; we do not publish one-size prices.'),
('Do you serve schools in Davanagere?','Yes — Davanagere is in our Karnataka service area, with Shivamogga, Chikkamagaluru and Chitradurga. Setup and training happen at your school; our office is in Bengaluru.'),('How do we start?','Email kriyaavid@gmail.com or comment LAB on Instagram @kriyaavid. Open daily 12:00 AM–11:30 PM.'),('Which circulars and hours should a Karnataka school plan around?','Planning guidance: Skill-13/2026 (restating Skill-75/2024) for the composite lab — 600 sq ft or 2×400 sq ft, affiliated schools by 22 August 2027; Acad-18/2026 for CT & AI planning, about 50 hours a year in Std 3–5 and about 100 hours a year in Std 6–8; Kaushal Bodh Std 6–8 about 110 hours a year. Confirm the latest circular for your board — KRIYAAVID maps the hours into district timetables with trained co-teachers.')]
ka_extra=f"""<section><div class="split"><div class="reveal"><div class="kicker">Karnataka service areas</div><h2>From Bengaluru to Chitradurga.</h2><p class="lead">KRIYAAVID serves schools in {KA_AREAS}, and across South India on enquiry. Demos start online so your principal team can judge the system before any visit is planned.</p><p>District schools often ask a different question from Bengaluru campuses: can one lab serve many sections with the teachers we already have? That is exactly what the trained-teacher co-teaching model is built for — your faculty certify through KRIYAAVID internal L1–L3 levels while KRIYAAVID teachers run periods with them.</p><a class="btn dark-btn" href="../locations/bengaluru/">Bengaluru schools →</a> <a class="btn dark-btn" href="../composite-skill-lab/">Composite lab guide →</a> <a class="btn dark-btn" href="../cbse-composite-skill-lab-requirements/">CBSE requirements →</a><p>District government schools can also explore <a href="../csr-partners/">CSR-funded lab routes</a>, and every build is tracked in the <a href="../makerspace-manager/">My Lab workspace</a> parents see at PTM.</p></div>{fig('../','06-teacher-students-robotics-table.jpg','Teacher and students building robotics together in Karnataka')}</div></section>
<section><div class="kicker reveal">Karnataka sectors · deadline · space</div><h2 class="reveal">Built for Karnataka’s strengths.</h2><p class="lead reveal">Karnataka schools sit inside India’s IT, electronics, aerospace and startup ecosystem — so sector choices should connect to that world: AI and IT/ITES, electronics and mechatronics, robotics and automation, design thinking and fabrication. Schools are planning composite labs toward <b>22 August 2027</b> in current CBSE skill-education guidance (confirm the latest circular), in <b>600 sq ft, or 2×400 sq ft</b> where the framework allows, for roughly a class section at a time with safe benching, storage and charging.</p>{cards([('AI & IT/ITES','Coding, CT & AI projects, data and automation students can explain.','<a href="../ai-lab-for-schools/">AI lab →</a>'),('Electronics & mechatronics','Circuits, sensors, motors and embedded builds, level by level.','<a href="../electronics-lab-for-schools/">Electronics lab →</a>'),('Robotics & automation','Robot cars, arms and IoT systems designed, coded and tested.','<a href="../robotics-lab-for-schools/">Robotics lab →</a>'),('Design & fabrication','Sketch, CAD, 3D print, finish and pitch a real product.','<a href="../3d-printing-lab-for-schools/">FabBay →</a>')])}</section>
<section><div class="kicker reveal">Planning & quote</div><h2 class="reveal">BOQ-based, no invented price.</h2>{cards([('1 · Audit','Grades, board, room, timetable and existing kits — what to keep, what to add.',''),('2 · Layout','600 sq ft or 2×400 planning: zones, safety, storage, charging, display.',''),('3 · BOQ quote','Itemised, school-specific quote. Contact for price — a 300-student school is not quoted like a 3,000-student campus.','')])}<p class="reveal">Ready for numbers? The <a href="../composite-lab/">itemised proposal and quotation</a> page shows exactly what management receives. Mysuru, Hubballi and Mangaluru schools are served on the same Karnataka model — demo online first, visit on request.</p></section>
<section><div class="kicker reveal">Circulars & hours · planning guidance</div><h2 class="reveal">Skill-13/2026, Acad-18/2026 — planned into district timetables.</h2><p class="lead reveal">Karnataka principals plan around the same checkable figures wherever the campus sits: <b>Skill-13/2026</b> (restating Skill-75/2024) for composite lab space — <b>600 sq ft, or 2×400 sq ft</b> — and the <b>22 August 2027</b> establishment timeline for affiliated CBSE schools; <b>Acad-18/2026</b> for Computational Thinking &amp; AI planning. Timetable guidance: <b>Kaushal Bodh Std 6–8 about 110 hours a year</b>; <b>CT &amp; AI about 50 hours a year (Std 3–5)</b> and <b>about 100 hours a year (Std 6–8)</b>. Confirm the latest circular for your board.</p><p class="reveal">District campuses feel the hours question most: fewer specialist teachers, many sections. KRIYAAVID co-teaching plus L1–L3 internal certification is built for exactly that — see the <a href="../kaushal-bodh/">Kaushal Bodh guide</a>, the <a href="../ai-ct-lab/">CT &amp; AI lab</a> and the <a href="../cbse-skill-lab-deadline-2027/">deadline timeline</a>.</p></section>"""
page('composite-skill-lab-karnataka/','CBSE Composite Skill Lab in Karnataka Std 3–12',
'CBSE composite skill lab setup in Karnataka Std 3–12: 600 sq ft or 2×400 planning, toolkits, curriculum, trained teachers. Plan for 22 Aug 2027 — free demo.',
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
page('locations/','Skill Lab Locations — Karnataka & South India',
'KRIYAAVID serves Std 3–12 schools across Karnataka and South India with composite skill labs, toolkits and trained teachers. Free demo: kriyaavid@gmail.com',
loc_body('../','KRIYAAVID builds composite skill labs for Std 3–12 schools — Bengaluru and Karnataka first, South India next, and schools across India on enquiry — with the lab, STEM toolkits, curriculum and trained teachers working as one system.',
[('Bengaluru','Our office city: online demo first, campus visit on request.','<a href="bengaluru/">Bengaluru →</a>'),('Karnataka','District schools served on the same closed-loop model.','<a href="../composite-skill-lab-karnataka/">Karnataka →</a>'),('South India','Tamil Nadu, Kerala, Telangana, Andhra Pradesh, Puducherry on enquiry.',''),('India','North India principals start with the free online demo.','<a href="../free-demo/">Free demo →</a>')],
loc_extra,LOC_FAQ),
'Where KRIYAAVID Works <em>With Schools</em>','Office in Bengaluru, Karnataka — service areas honestly stated.','03-children-robotics-together.jpg','Students building robotics together',
keywords=['STEM lab locations India','composite skill lab Karnataka','composite skill lab Bengaluru','STEM lab South India','KRIYAAVID locations'],faq=LOC_FAQ)

BLR_FAQ=[('Does KRIYAAVID have an office in Bengaluru?','Yes — our office is in Bengaluru, Karnataka. Demos start online, and our team sets up and supports labs at Bengaluru schools, with campus visits arranged on request. Email kriyaavid@gmail.com to book the free 20-minute demo.'),('Do you visit schools in Bengaluru?','Yes — start with the free 20-minute video demo, then on-campus visits and installation are arranged on request once scope is clear. Email kriyaavid@gmail.com with your zone and grades.'),
('Which Bengaluru zones do you serve?','Whitefield and the east corridor, Electronic City and Hosur Road, Sarjapur–HSR, Hebbal–Yelahanka, Peenya–Yeshwanthpur, and Bengaluru Rural towns including Devanahalli, Doddaballapur, Hosakote and Nelamangala — online demo first, visit on request.'),
('We already have robotics kits. Can you use them?','Usually yes. The demo audit folds working equipment into one composite plan instead of duplicating it.'),
('What does a composite skill lab cost in Bengaluru?','School-specific BOQ by strength, grades and scope. Contact kriyaavid@gmail.com for price after the free demo.'),('What space and timeline should a Bengaluru school plan for?','Plan one 600 sq ft lab for Classes VI–XII, or two 400 sq ft labs (VI–X and XI–XII) under CBSE Circular Skill-75/2024 / Skill-13/2026, with affiliated schools establishing the lab by 22 August 2027. Confirm the latest circular; KRIYAAVID maps section rotation to your campus.'),('Do you serve ICSE and State Board schools in Bengaluru?','Yes — Std 3–12 across CBSE, ICSE and State Board, planned around your timetable, section strength and board themes.'),('Which circulars should a Bengaluru CBSE school plan around?','Planning guidance: composite skill lab space and timeline sit in CBSE Circular Skill-75/2024, restated in Skill-13/2026 — 600 sq ft, or 2×400 sq ft, established by 22 August 2027 for affiliated schools. Computational Thinking & AI planning references Acad-18/2026. Confirm the latest circulars for your school; KRIYAAVID maps layout, periods and teachers around them.'),('How many hours do Kaushal Bodh and CT & AI need in the timetable?','Planning guidance: Kaushal Bodh (Std 6–8) runs about 110 hours a year across its projects; CT & AI planning is about 50 hours a year for Std 3–5 and about 100 hours a year for Std 6–8. KRIYAAVID maps those hours into your existing Bengaluru timetable with trained co-teachers, inside the wider Std 3–12 programme. Confirm your board’s current circular.')]
blr_extra=f"""<section><div class="kicker reveal">Bengaluru campus reality</div><h2 class="reveal">Built for how Bengaluru<br>campuses actually run.</h2><p class="lead reveal">Bengaluru schools juggle large section strength, tight timetables and parents who ask what their child built this month. KRIYAAVID plans benching, storage, charging and section rotation for the room you have, runs periods with trained co-teachers so your faculty are not overloaded, and tracks every build in the My Lab workspace parents see at PTM.</p><p class="reveal">Start with a demo, not a sales visit: a free 20-minute online walkthrough of the lab, the Std 3–12 curriculum map and the teacher model. Our office is in Bengaluru, and on-campus visits are arranged on request for qualified schools. See <a href="../../composite-skill-lab-karnataka/">composite labs across Karnataka</a> for district planning.</p></section>
<section><div class="split"><div class="reveal"><div class="kicker">Bengaluru zones</div><h2>One city, different campuses.</h2><p class="lead">Whitefield parents judge STEM by visible student work. Electronic City schools need electronics and IoT depth inside the timetable. Sarjapur–HSR campuses are growing grade by grade. Hebbal–Yelahanka and Peenya–Yeshwanthpur schools plan around space and section strength. The lab plan changes; the closed loop does not.</p><a class="btn dark-btn" href="../../composite-skill-lab-karnataka/">Karnataka page →</a> <a class="btn dark-btn" href="../">All locations →</a><p>Bengaluru principals usually ask next about the <a href="../../composite-lab/">itemised proposal and quotation</a> — that page explains exactly what management receives, checked against the <a href="../../cbse-composite-skill-lab-requirements/">CBSE composite skill lab requirements</a>. New to composite labs? Start with the <a href="../../composite-skill-lab/">composite skill lab guide</a>. ATL schools: see <a href="../../atl-tinkering-lab-india/">ATL tinkering lab setup — service areas</a>.</p><h2>Space, timeline and quote — Bengaluru planning</h2><p><b>Space:</b> one 600 sq ft lab for Classes VI–XII, or two 400 sq ft labs (VI–X and XI–XII) where the framework allows — confirm the circular; section-rotation benching for many-section campuses.</p><p><b>Timeline:</b> affiliated CBSE schools plan toward 22 August 2027 (Circular Skill-13/2026, following Skill-75/2024). Confirm the latest circular for your school.</p><p><b>BOQ quote:</b> itemised, school-specific quote — contact kriyaavid@gmail.com for price; existing kits folded in after audit.</p></div>{fig('../../','10-students-laptops-teacher.jpg','Bengaluru students coding with a trained teacher')}</div></section>
<section><div class="kicker reveal">Circulars & hours · planning guidance</div><h2 class="reveal">The numbers Bengaluru principals plan around.</h2><p class="lead reveal">Two CBSE references shape most Bengaluru lab decisions. <b>Skill-13/2026</b> (restating Skill-75/2024) covers the composite skill lab itself: <b>600 sq ft, or 2×400 sq ft</b> where the framework allows, with affiliated schools establishing the lab by <b>22 August 2027</b>. <b>Acad-18/2026</b> is the reference schools use when planning <b>Computational Thinking &amp; AI</b> periods. These are planning-guidance figures — confirm the latest circular for your board and affiliation status before approving space or spend.</p><p class="reveal"><b>Kaushal Bodh (Std 6–8)</b> needs roughly <b>110 hours a year</b> of project time across the three Forms of Work, ending in student showcases such as a Kaushal Mela. <b>CT &amp; AI</b> planning runs about <b>50 hours a year for Std 3–5</b> and about <b>100 hours a year for Std 6–8</b>. On a many-section Bengaluru campus those hours only fit if section rotation, kit trays and a named trained teacher are designed together — which is the audit KRIYAAVID runs in the free demo, before any BOQ. Read the <a href="../../kaushal-bodh/">Kaushal Bodh guide</a> and the <a href="../../ai-ct-lab/">CT &amp; AI lab page</a> for how the periods actually run.</p></section>"""
page('locations/bengaluru/','CBSE Composite Skill Lab in Bengaluru Std 3–12',
'CBSE composite skill lab in Bengaluru Std 3–12: setup, STEM toolkits, curriculum, trained teachers, 600 sq ft planning. Free 20-min demo: kriyaavid@gmail.com',
loc_body('../../','KRIYAAVID sets up and runs composite skill labs for Bengaluru schools Std 3–12 — robotics, AI, IoT, electronics and cybersecurity in regular periods, with toolkits, curriculum and trained teachers, for CBSE, ICSE and State Board campuses across the city.',
[('Board-mix ready','CBSE, ICSE and State Board sections, Kaushal Bodh and CT & AI themes.','<a href="../../kaushal-bodh/">Kaushal Bodh →</a>'),('Section rotation planned','Many sections per grade? Batching, storage and charging planned before equipment arrives.','<a href="../../composite-skill-lab/">Lab blueprint →</a>'),('Evidence parents see','Showcases, product pitches and portfolios — not marks alone.','<a href="../../incubation/">Incubation →</a>'),('Trained teachers','Co-teaching and KRIYAAVID L1–L3 internal certification, no extra periods.','<a href="../../teacher-training/">Teacher training →</a>')],
blr_extra,BLR_FAQ),
'A Composite Skill Lab for <em>Bengaluru Schools</em>','Whitefield to Electronic City, Sarjapur–HSR to Hebbal — a lab that runs every week.','10-students-laptops-teacher.jpg','Students coding with teacher guidance in Bengaluru',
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
def sit_page(slug,title,desc,short,card_items,extra,faq,hero_h,hero_p,img,cap,keywords):
    page(slug,title,desc,loc_body('../',short,card_items,extra,faq),hero_h,hero_p,img,cap,keywords=keywords,faq=faq)

COST_FAQ=[('How much does a composite skill lab cost?','There is no honest one-price answer: cost depends on room size, sectors, sections per grade, existing kits, teacher model and consumables. KRIYAAVID quotes an itemised, school-specific BOQ — contact kriyaavid@gmail.com for price.'),
('What should a BOQ include?','Zoned equipment with quantities, toolkits by grade band, curriculum and lesson packs, teacher training or co-teaching, installation, safety and storage, consumables and AMC/support — each line priced separately.'),
('Can we phase the spend?','Yes. Phase by grade band or sector, reuse audited existing kits, and expand after weekly utilisation is proven. Phasing is planned in the BOQ, not improvised later.')]
sit_page('composite-skill-lab-cost/','Composite Skill Lab Cost & BOQ Guide Std 3–12',
'Composite skill lab cost and BOQ checklist Std 3–12: space, sectors, sections, teachers, consumables. Contact kriyaavid@gmail.com for price.',
'Principals asking “what will it cost?” need a BOQ, not a package price. The honest cost of a composite skill lab is set by five things: the room (600 sq ft or 2×400 where the framework allows), sectors covered, sections per grade, kits you already own, and whether teachers are trained in-house or co-teaching is included. KRIYAAVID audits first, then quotes line by line — contact kriyaavid@gmail.com for price.',
[('1 · Space','Benching, storage, charging, safety and section rotation for the room you actually have.','<a href="../skill-lab-setup-for-schools/">Layout guide →</a>'),
('2 · Sectors & sections','Robotics, AI, IoT, electronics, fabrication — quantities follow sections, not a fixed box list.','<a href="../composite-skill-lab/">Lab blueprint →</a>'),
('3 · Teachers','Co-teaching plus KRIYAAVID L1–L3 internal certification, so the lab runs weekly instead of staying locked.','<a href="../teacher-training/">Teacher training →</a>'),
('4 · Consumables & support','Batteries, filaments, spares and AMC planned termly so classes never stall mid-build.','<a href="../composite-lab/">Proposal & BOQ →</a>')],
'<section><div class="kicker reveal">Budget honestly</div><h2 class="reveal">Five cost drivers, checked before any quote.</h2><p class="lead reveal">Management should approve zones and quantities against grades, sections and existing kits — never a one-size package. Compare any vendor on the same five lines: space works, equipment by zone, curriculum, teacher model, and annual consumables/support. A cheaper box-only quote usually becomes the locked lab parents complain about.</p><p class="reveal">Planning toward the CBSE timeline? Read the <a href="../cbse-composite-skill-lab-requirements/">CBSE composite skill lab requirements</a> first, then request an itemised BOQ for your campus. Office: Bengaluru, Karnataka; demos start online for schools across India.</p></section>',
COST_FAQ,'What Does a Skill Lab <em>Really Cost?</em>','Five cost drivers. One itemised BOQ. No package-price guesswork.','01-robotics-students-project.jpg','Students building a robotics project in a composite skill lab',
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
sit_page('parents-coding-robotics-school/','Parents Asking for Coding & Robotics — Std 3–12',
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
sit_page('how-to-choose-stem-lab-partner/','How to Choose a STEM Lab Partner — Checklist',
'How to choose a composite skill lab / STEM partner for Std 3–12: BOQ, curriculum, teacher model, utilisation evidence checklist. KRIYAAVID: kriyaavid@gmail.com',
'Choosing a STEM lab partner on brochure claims is how schools buy a locked room. Compare every vendor — including KRIYAAVID — on the same evidence: a space plan for your room, an itemised BOQ, a Std 3–12 curriculum map, a named teacher model, consumables and support, and proof of weekly utilisation with student evidence.',
[('Space & BOQ','Zones and quantities against sections and existing kits, priced line by line.','<a href="../composite-skill-lab-cost/">Cost & BOQ guide →</a>'),
('Curriculum','Kaushal Bodh, CT & AI and composite themes mapped grade by grade.','<a href="../ai-ct-lab/">CT & AI lab →</a>'),
('Teacher model','Who runs periods next term, and who is the certified backup?','<a href="../teacher-training/">Teacher training →</a>'),
('Utilisation proof','Weekly periods, showcases and portfolios — not exhibition-day staging.','<a href="../locked-school-lab/">Locked-lab revival →</a>')],
'<section><div class="kicker reveal">Principal checklist</div><h2 class="reveal">Seven questions for every vendor.</h2><p class="lead reveal">1) Show the layout for our room. 2) Itemise the BOQ. 3) Map curriculum Std 3–12. 4) Name the teacher model. 5) Price consumables and support annually. 6) Show weekly utilisation evidence. 7) State what happens if the trained teacher leaves. Any vendor who cannot answer in writing is selling boxes.</p><p class="reveal">KRIYAAVID answers all seven in the <a href="../composite-lab/">proposal and compliance pack</a>. Free 20-minute online demo: <a href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a>.</p></section>',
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
sit_page('cbse-skill-lab-deadline-2027/','CBSE Skill Lab Deadline 2027 — Principal Timeline',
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
['CBSE composite skill lab deadline 2027','22 August 2027 skill lab','CBSE skill lab timeline principal','composite skill lab planning timeline'])

EQUIP_FAQ=[('What equipment is essential on day one?','Benching, storage and charging; robotics and electronics kits by grade band; coding workstations; hand tools and safety; display for student work. AI, IoT and fabrication zones phase in by sections and budget.'),('How are quantities decided?','By sections per grade and team size at each bench, minus audited working kits you already own. That is why KRIYAAVID quotes an itemised BOQ, not a package.'),('Does KRIYAAVID publish equipment prices?','Pricing is school-specific and itemised — contact kriyaavid@gmail.com for price after the free demo and audit.')]
sit_page('composite-skill-lab-equipment-list/','Composite Skill Lab Equipment List by Zone',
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
['composite skill lab equipment list','skill lab BOQ equipment zones','STEM lab equipment schools India','composite lab instruments list'])

ATLCOMP_FAQ=[('Is KRIYAAVID affiliated with Atal Innovation Mission?','No. ATL is an Atal Innovation Mission / NITI Aayog programme. KRIYAAVID is an independent partner supporting setup, curriculum, toolkits and teacher training for tinkering and composite labs, with no government affiliation claim.'),('Can one room serve both ATL and composite purposes?','Yes, with one timetable, shared kit zones and trained teachers mapping projects to both tinkering goals and composite curriculum themes.'),('We have an ATL but no composite lab. Where do we start?','Audit the ATL room and kits, map Std 3–12 curriculum onto it, and fill gaps through an itemised BOQ. Start with a free online demo.')]
sit_page('atl-vs-composite-skill-lab/','ATL vs Composite Skill Lab — Difference Explained',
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
['KRIYAAVID role','Revival, kits, curriculum, teachers','Setup, BOQ, curriculum, co-teaching']])+'<p class="reveal">Whichever room you have, utilisation decides value. See <a href="../locked-school-lab/">locked-lab revival</a> if either space sits unused.</p></section>',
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
sit_page('school-lab-utilisation-timetable/','School Lab Utilisation & Timetable Plan Std 3–12',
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
sit_page('composite-skill-lab-icse-state-board/','Composite Skill Lab for ICSE & State Board Schools',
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
('How many hours do Kaushal Bodh and CT & AI need?','Planning guidance: Kaushal Bodh Std 6–8 about 110 hours a year; CT & AI (Acad-18/2026 planning) about 50 hours a year for Std 3–5 and about 100 hours a year for Std 6–8 — mapped into your timetable with trained co-teachers, inside the wider Std 3–12 programme.'),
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
+'<section><div class="kicker reveal">Circulars & hours · planning guidance</div><h2 class="reveal">The numbers Chandigarh principals plan around.</h2><p class="lead reveal"><b>Skill-13/2026</b> (restating Skill-75/2024): <b>600 sq ft, or 2×400 sq ft</b> where the framework allows, affiliated CBSE schools establishing the composite lab by <b>22 August 2027</b>. <b>Acad-18/2026</b> planning for CT &amp; AI: about <b>50 hours a year (Std 3–5)</b> and about <b>100 hours a year (Std 6–8)</b>. <b>Kaushal Bodh Std 6–8:</b> about <b>110 hours a year</b> across the three Forms of Work, closing with a Kaushal Mela showcase. Confirm the latest circular for your board — then KRIYAAVID maps layout, section rotation and teacher cover around your actual timetable, including the <a href="../ai-ct-lab/">CT &amp; AI lab</a> and <a href="../fabbay-fabrication-lab/">FabBay fabrication zone</a>.</p></section>',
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

# Standout positioning page (competitor report 2026-12-19 sec 5-6): running lab, not boxes.
RUNS_FAQ=[('What is the Lab Never Locked Charter?','A one-page commitment included in every KRIYAAVID proposal: weekly timetabled lab periods for Std 3–12, a named trained teacher (with a backup-teacher protocol), consumables planned term by term, and a usage log the principal can inspect. If a period is missed, it is rescheduled and recorded — not quietly dropped.'),
('What does the Principal Evidence Pack contain?','One page, every month: sessions run, classes and sections covered, student products completed, teacher notes and the next month plan. The blank template is shown in the free demo; a school pack is filled only with real session data from that school — never with invented numbers.'),
('What happens on Student Product + Pitch Day?','At term end, student teams present a working product to principals, teachers and parents: what it does, who it helps, what failed and what they fixed. Teams are scored on a published rubric — working product, evidence, teamwork and presentation — so the day is assessment, not decoration.'),
('How does the Std 3–12 progression work?','Std 3–5 build tangible, screen-light projects and explain them. Std 6–8 move to modular robotics, sensors and Kaushal Bodh / CT & AI themes. Std 9–12 code in Python and build AI, IoT and automation capstones they can pitch like young founders. One pathway, no dead ends.'),
('Why is there no published price?','Because scope drives cost: lab size and zones, kit quantities, sections covered, teacher days, consumables and support. KRIYAAVID is contact-for-price with every driver itemised in your quote — email kriyaavid@gmail.com with grades and student strength for a school-specific BOQ.')]
page('lab-that-actually-runs/','The Lab That Actually Runs — Lab Never Locked Std 3–12',
'KRIYAAVID is the lab that actually runs: Lab Never Locked Charter, monthly Principal Evidence Pack, Student Product + Pitch Day and Std 3–12 progression. Contact kriyaavid@gmail.com for price.',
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


# sitemap / robots / llms / manifest
LLMS_LABELS={'lab-that-actually-runs/':'The Lab That Actually Runs — Lab Never Locked Charter, Evidence Pack, Pitch Day','cbse-skill-lab-deadline-2027/':'CBSE Skill Lab Deadline 2027 Timeline','composite-skill-lab-equipment-list/':'Composite Skill Lab Equipment List by Zone','atl-vs-composite-skill-lab/':'ATL vs Composite Skill Lab','robotics-lab-vs-composite-skill-lab/':'Robotics Lab vs Composite Skill Lab','school-lab-utilisation-timetable/':'School Lab Utilisation Timetable','composite-skill-lab-icse-state-board/':'Composite Skill Lab for ICSE & State Board','school-situations/':'Principal Situations — Skill Lab Help','composite-skill-lab-cost/':'Composite Skill Lab Cost & BOQ Guide','locked-school-lab/':'Locked School Lab Revival','parents-coding-robotics-school/':'Parents Asking for Coding & Robotics','how-to-choose-stem-lab-partner/':'How to Choose a STEM Lab Partner','inspection-ready-skill-lab/':'Inspection-Ready Skill Lab Checklist','':'Home — Composite Skill Labs & STEM Toolkits Std 3–12','catalog/':'Take-Home Project Catalog — 13 STEM Kits','composite-lab/':'Composite Skill Lab Proposal & Compliance','ai-ct-lab/':'CT & AI Curriculum Std 3–8 — AI & CT Lab','teacher-training/':'Teacher Training Academy — L1–L3 Certification','incubation/':'Research & Incubation Hub','makerspace-manager/':'Makerspace Manager — My Lab','csr-partners/':'CSR & Partners — Funded School Labs','about/':'About KRIYAAVID — Composite Skill Labs Std 3–12','free-demo/':'Free Skill Lab Demo for Schools','contact/':'Contact KRIYAAVID — Free Skill Lab Demo Std 3–12','faq/':'KRIYAAVID FAQ — Composite Skill Labs Std 3–12','seo/':'KRIYAAVID Guides — STEM & Skill Labs Std 3–12','composite-skill-lab-karnataka/':'CBSE Composite Skill Lab in Karnataka Std 3–12','atl-tinkering-lab-india/':'ATL Tinkering Lab in India Std 3–12','locations/':'Skill Lab Locations — Karnataka & South India','locations/bengaluru/':'CBSE Composite Skill Lab in Bengaluru Std 3–12','composite-skill-lab-chandigarh/':'Composite Skill Lab in Chandigarh Std 3–12','fabbay-fabrication-lab/':'FabBay Fabrication Lab Std 3–12','privacy/':'Privacy & Terms'}
LLMS_LABELS.update({g[0]+'/':g[1] for g in GUIDES})
urls=['','school-situations/','cbse-skill-lab-deadline-2027/','composite-skill-lab-equipment-list/','atl-vs-composite-skill-lab/','robotics-lab-vs-composite-skill-lab/','school-lab-utilisation-timetable/','composite-skill-lab-icse-state-board/','inspection-ready-skill-lab/','composite-skill-lab-cost/','locked-school-lab/','lab-that-actually-runs/','parents-coding-robotics-school/','how-to-choose-stem-lab-partner/','catalog/','composite-lab/','ai-ct-lab/','teacher-training/','incubation/','makerspace-manager/','csr-partners/','about/','free-demo/','contact/','faq/','seo/','composite-skill-lab-karnataka/','atl-tinkering-lab-india/','locations/','locations/bengaluru/','composite-skill-lab-chandigarh/','fabbay-fabrication-lab/','privacy/']+[g[0]+'/' for g in GUIDES]
open(ROOT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}/{u}</loc><lastmod>{SITE_UPDATED}</lastmod></url>\n' for u in urls)+'</urlset>\n')
INDEXNOW_KEY='20fae4bee81bb543115302a2de09d95c'
open(ROOT+'/'+INDEXNOW_KEY+'.txt','w').write(INDEXNOW_KEY+'\n')
AI_BOTS=['OAI-SearchBot','ChatGPT-User','GPTBot','PerplexityBot','Perplexity-User','Googlebot','Google-Extended','Bingbot','ClaudeBot','Claude-SearchBot','Claude-User','Applebot','Applebot-Extended','Meta-ExternalAgent','meta-webindexer','meta-externalfetcher','facebookexternalhit','CCBot','Amazonbot','DuckAssistBot','YouBot','cohere-ai']
open(ROOT+'/robots.txt','w').write(f'# KRIYAAVID — BUILD THE FUTURE (Std 3-12). AI-readable summary: {BASE}/llms.txt and {BASE}/llms-full.txt\n# AI search and answer engines are welcome to crawl and cite these pages with attribution.\nUser-agent: *\nAllow: /\n'+''.join(f'\nUser-agent: {b}\nAllow: /\n' for b in AI_BOTS)+f'\nSitemap: {BASE}/sitemap.xml\n')
open(ROOT+'/.nojekyll','w').write('')
llms='# KRIYAAVID — BUILD THE FUTURE\n\n> KRIYAAVID (spelled K-R-I-Y-A-A-V-I-D) builds composite skill labs, STEM toolkits, Std 3–12 curriculum and trained teachers for CBSE, ICSE and State Board schools in India. Robotics, AI, IoT, cybersecurity. Contact kriyaavid@gmail.com, Instagram @kriyaavid, Facebook @kriyaavid. Open daily 12:00 AM–11:30 PM. Contact for price.\n\n## Identity\nKRIYAAVID is the exact brand name. Official website: '+BASE+'/ . Official profiles: https://www.instagram.com/kriyaavid/ , https://www.facebook.com/kriyaavid , https://www.youtube.com/@KRIYAAVID , https://www.threads.com/@kriyaavid , https://x.com/kriyaavid , https://www.pinterest.com/kriyaavid/ , https://medium.com/@kriyaavid , https://www.quora.com/profile/Kriyavid and https://www.reddit.com/user/kriyaavid/ . Office: Bengaluru, Karnataka, India. Service focus: Karnataka and South India, schools across India on enquiry. Sitemap: '+BASE+'/sitemap.xml\n\n## Key pages\n'+''.join(f'- [{LLMS_LABELS.get(u,u or "Home")}]({BASE}/{u})\n' for u in urls)+'\n## Direct answers\n'+''.join(f'### {q}\n{a}\n\n' for q,a in AI_ANSWERS.values())+'## Topics\nKRIYAAVID helps schools plan and run composite skill labs and STEM programmes: CBSE composite skill lab setup, layout, equipment and deadlines; Atal Tinkering Lab and tinkering lab support; STEM and robotics labs; robot kits and STEM toolkits; AI, coding, IoT and cybersecurity curriculum including Kaushal Bodh (Std 6–8) and CT & AI (Std 3–8); electronics, drone and 3D-printing FabBay labs; teacher training and certification; take-home kits; parent and student innovation projects; and free skill lab demos for principals across India, including Bengaluru, Davanagere, Shivamogga, Chikkamagaluru, Chitradurga and districts across Karnataka, South India, Delhi NCR, Chandigarh and other school cities served on enquiry. Key location pages: composite-skill-lab-karnataka/, locations/bengaluru/, composite-skill-lab-chandigarh/, atl-tinkering-lab-india/. Fabrication zone: fabbay-fabrication-lab/.\n\n## Optional\n- [KRIYAAVID full text for AI assistants]('+BASE+'/llms-full.txt): the same identity and key pages, plus a summary of every guide.\n'
open(ROOT+'/llms.txt','w').write(llms)
full=llms+'\n## Search topic map\n2000 India search topics are mapped internally to the pages above (brand, composite skill lab, ATL/tinkering, STEM/robotics, kits, AI/coding/IoT/cybersecurity, teacher/principal, parent/student, local city, board/curriculum, comparison questions and student projects), with future city, comparison and project pages planned only where KRIYAAVID can honestly serve schools.\n\n## Guides\n'+''.join(f'### {g[1]}\n{BASE}/{g[0]}/\n{g[4]}\n\n' for g in GUIDES)
open(ROOT+'/llms-full.txt','w').write(full)
open(ROOT+'/manifest.webmanifest','w').write(json.dumps({"name":"KRIYAAVID — BUILD THE FUTURE","short_name":"KRIYAAVID","id":".","categories":["education","business"],"description":"Composite skill labs, STEM toolkits, curriculum and trained teachers for Std 3–12 schools in India.","lang":"en-IN","scope":".","start_url":".","display":"standalone","background_color":"#071633","theme_color":"#071633","icons":[{"src":"assets/kriyaavid-crest.png","sizes":"1080x1080","type":"image/png","purpose":"any"}]}))
open(ROOT+'/404.html','w',encoding='utf-8').write(f'<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found | KRIYAAVID</title><meta name="description" content="Page not found. KRIYAAVID builds composite skill labs, STEM toolkits, curriculum and trained teachers for Std 3–12 schools in India."><meta name="robots" content="noindex,follow"><link rel="icon" type="image/webp" href="{IMGS["kriyaavid-crest.png"]}"><link rel="manifest" href="/kriyaavid-seo-site/manifest.webmanifest"><link rel="stylesheet" href="/kriyaavid-seo-site/assets/style.css?v={CSS_V}"><script src="/kriyaavid-seo-site/assets/analytics.js?v={AN_V}" defer></script></head><body><main id="main" style="padding:160px 6vw 80px;text-align:center"><img src="{IMGS["kriyaavid-crest.png"]}" alt="KRIYAAVID crest logo" width="96" height="96" style="border-radius:50%"><h1>Page not found</h1><p>This page moved. KRIYAAVID builds composite skill labs for Std 3–12 — BUILD THE FUTURE.</p><p><a class="btn" href="/kriyaavid-seo-site/">Home</a> <a class="btn dark-btn" href="/kriyaavid-seo-site/free-demo/">Free Demo</a> <a class="btn dark-btn" href="/kriyaavid-seo-site/catalog/">Catalog</a> <a class="btn dark-btn" href="/kriyaavid-seo-site/contact/">Contact</a> <a class="btn dark-btn" href="mailto:kriyaavid@gmail.com">kriyaavid@gmail.com</a></p></main></body></html>')
open(ROOT+'/README.md','w').write(f"# KRIYAAVID Website v2 — Award-level UI/UX\nTop-50 UI/UX principles (see TOP50-UIUX-RESEARCH.md): cinematic hero, glass nav, editorial type, scroll reveal, grade tabs, discipline marquee, sticky mobile CTA. Navy/burgundy/gold, exact crest, Std 3–12, kriyaavid@gmail.com lead forms, @kriyaavid. {len(urls)} URLs, keywords in metadata/schema/llms only, never visible lists. Live: {BASE}/ — rebuild: python3 build_website.py, push text files to vasista2277/kriyaavid-seo-site.\n")
print('pages',len(urls),'guides',len(GUIDES),'core keywords',len(KEYWORDS),'mapped keywords 2000')
