#!/usr/bin/env python3
"""Genera undrlighted.es (diseño nuevo) en la raíz del repo.

Uso:
    python3 tools/site.py                 # páginas, sitemaps y robots (usa las fotos ya generadas en img/r/)
    python3 tools/site.py --fotos DIR     # además regenera img/r/ desde DIR (exportaciones fNNN.jpg a 2000 px)

Detalles en tools/LEEME.md. Parte de la maqueta aprobada (rediseno/maqueta-src/build.py e img.py).
"""
import argparse, datetime, html, io, json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TX = ROOT / 'tools' / 'textos'
sys.path.insert(0, str(TX))
import paginas as P  # noqa: E402

BASE = 'https://undrlighted.es'
HOY = '2026-12-14'
IMG_R = ROOT / 'img' / 'r'
LINEAS = json.load(open(TX / 'lineas.json', encoding='utf-8'))
LEGAL = json.load(open(TX / 'legal.json', encoding='utf-8'))
GUIA = json.load(open(TX / 'guia.json', encoding='utf-8'))
SEO = json.load(open(TX / 'seo.json', encoding='utf-8'))
ALTS = json.load(open(TX / 'alts.json', encoding='utf-8'))
E = lambda s: html.escape(s, quote=True)

# ---------------------------------------------------------------- fotos
# nombre: (origen, recorte (l, t, r, b) o None, JPG publicado que se declara en src/JSON-LD/sitemap o None, clave de alt)
# origen «eNNN» = exportación fNNN.jpg (2000 px); «r<nombre>» = /img/<nombre>.jpg del repo.
FOTOS = {
    'retrato-77': ('e77', None, 'retrato-moda-estudio-12.jpg', '77'),
    'retrato-71': ('e71', None, None, '71'),
    'retrato-82': ('e82', None, 'retrato-moda-estudio-15.jpg', '82'),
    'retrato-243': ('e243', None, None, '243'),
    'retrato-254': ('e254', None, None, '254'),
    'retrato-268': ('e268', None, None, '268'),
    'parejas-133': ('e133', None, None, '133'),
    'parejas-153': ('e153', None, None, '153'),
    'parejas-172': ('e172', (144, 120, 1600, 1940), None, '172'),   # sin la franja del pilar
    'parejas-97': ('e97', (0, 175, 1460, 2000), None, '97'),        # sin la pegatina (OK de Adur, 14-dic)
    'parejas-112': ('e112', None, None, '112'),
    'parejas-116': ('e116', None, 'retrato-moda-exteriores-18.jpg', '116'),
    'familia-333': ('e333', None, None, '333'),
    'familia-345': ('e345', None, None, '345'),
    'familia-338': ('e338', None, 'familia-06.jpg', '338'),
    'familia-309': ('e309', None, None, '309'),
    'familia-315': ('e315', None, None, '315'),
    'deporte-210': ('e210', None, 'deporte-14.jpg', '210'),
    'deporte-206': ('e206', None, 'deporte-11.jpg', '206'),
    'deporte-207': ('e207', None, 'deporte-13.jpg', '207'),
    'deporte-211': ('e211', None, 'deporte-15.jpg', '211'),
    'naturaleza-288': ('e288', None, 'naturaleza-11.jpg', '288'),
    'naturaleza-282': ('e282', None, None, '282'),
    'naturaleza-280': ('e280', None, None, '280'),
    'naturaleza-292': ('e292', None, None, '292'),
    'naturaleza-290': ('e290', None, 'naturaleza-17.jpg', '290'),
    'embarazo-02': ('rembarazo-02', None, 'embarazo-02.jpg', 'embarazo-02'),
    'embarazo-03': ('rembarazo-03', None, 'embarazo-03.jpg', 'embarazo-03'),
    'embarazo-09': ('rembarazo-09', None, 'embarazo-09.jpg', 'embarazo-09'),
    'embarazo-05': ('rembarazo-05', None, 'embarazo-05.jpg', 'embarazo-05'),
    'embarazo-06': ('rembarazo-06', (90, 0, 900, 1012), 'embarazo-06.jpg', 'embarazo-06'),  # 4:5 dentro de la ventana
    'marcas-209': ('e209', None, 'marcas-01.jpg', '209'),
    'marcas-198': ('e198', None, 'marcas-02.jpg', '198'),
    'marcas-204': ('e204', None, None, '204'),
    'eventos-358': ('e358', None, None, '358'),
    'eventos-357': ('e357', None, None, '357'),
    'eventos-365': ('e365', None, None, '365'),
    'eventos-395': ('e395', (316, 0, 1500, 1480), None, '395'),    # sin el comisario ni los niños
    'eventos-396': ('e396', None, 'eventos-24.jpg', '396'),
    'eventos-389': ('e389', None, None, '389'),
    'sobre-mi': ('rabout-01', (120, 0, 960, 1050), 'about-01.jpg', 'sobre-mi'),
    # Pase de fotos del hero de la portada (el HERO de src/template.html en 58bbc4c, la web publicada)
    'retrato-x06': ('rretrato-moda-exteriores-06', None, 'retrato-moda-exteriores-06.jpg', 'x06'),
    'retrato-x10': ('rretrato-moda-exteriores-10', None, 'retrato-moda-exteriores-10.jpg', 'x10'),
    'retrato-s06': ('rretrato-moda-estudio-06', None, 'retrato-moda-estudio-06.jpg', 's06'),
}
PESADAS = {'eventos-358', 'eventos-357', 'eventos-365', 'retrato-243', 'retrato-254', 'naturaleza-292'}  # mucha textura: menos calidad


def genera_fotos(src_dir, solo=None):
    """Con «solo» (lista de nombres) genera únicamente esas fotos y no borra las demás."""
    from PIL import Image, ImageCms, ImageOps
    srgb = ImageCms.createProfile('sRGB')
    IMG_R.mkdir(parents=True, exist_ok=True)
    for f in IMG_R.iterdir():
        if f.suffix in ('.avif', '.webp', '.jpg') and (not solo or f.name.rsplit('-', 1)[0] in solo or f.stem in solo): f.unlink()

    def load(src):
        p = Path(src_dir) / f'f{src[1:]}.jpg' if src[0] == 'e' else ROOT / 'img' / (src[1:] + '.jpg')
        im = ImageOps.exif_transpose(Image.open(p))
        icc = im.info.get('icc_profile')
        if icc:
            im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), srgb, outputMode='RGB')
        return im.convert('RGB')

    tot = 0
    for name, (src, box, publ, _) in FOTOS.items():
        if solo and name not in solo: continue
        im = load(src)
        if box: im = im.crop(box)
        W, H = im.size
        ws = sorted({min(w, W) for w in (360, 480, 640, 800, 1200)})
        if name in PESADAS: ws = [w for w in ws if w <= 800]
        aq, wq = (40, 60) if name in PESADAS else (55, 78)
        for w in ws:
            r = im.resize((w, round(H * w / W)), Image.LANCZOS)
            r.save(IMG_R / f'{name}-{w}.avif', quality=aq, speed=4)
            r.save(IMG_R / f'{name}-{w}.webp', quality=wq, method=6)
        if not publ:  # JPG que se declara (src del <img>, JSON-LD y sitemap de imágenes)
            w = min(1200, W); r = im.resize((w, round(H * w / W)), Image.LANCZOS)
            r.save(IMG_R / f'{name}.jpg', quality=82, optimize=True, progressive=True)
        s = sum(p.stat().st_size for p in IMG_R.glob(f'{name}-*')); tot += s
        print(f'{name:16} {W}x{H} {ws} {s // 1024} KB')
    if solo: return
    # logo 68 px (34 px a 2x)
    lg = Image.open(ROOT / 'img' / 'logo-ul.png').convert('RGBA').resize((68, 68), Image.LANCZOS)
    lg.save(IMG_R / 'logo-ul-68.webp', quality=90, method=6)
    print('total', tot // 1024, 'KB')


def _size(p):
    from PIL import Image
    with Image.open(p) as im: return im.size


def anchos(name):
    return sorted(int(f.name.rsplit('-', 1)[1].split('.')[0]) for f in IMG_R.glob(f'{name}-*.webp'))


def foto_url(name):
    publ = FOTOS[name][2]
    return f'/img/{publ}' if publ else f'/img/r/{name}.jpg'


def foto_dim(name):
    return _size(ROOT / foto_url(name).lstrip('/'))


def alt(name, L):
    k = FOTOS[name][3]
    if k == 'sobre-mi': return P.ALT_EXTRA['sobre-mi'][{'es': 0, 'eu': 1, 'en': 2}[L]]
    if L == 'en': return P.ALT_EN[k]
    return ALTS[k][0 if L == 'es' else 1]


class Pagina:
    """Acumula las fotos de la página para el JSON-LD y el sitemap de imágenes."""
    def __init__(self, L):
        self.L = L; self.fotos = []

    def pic(self, name, sizes, cls='', lcp=False, eager=False, declara=True):
        ws = anchos(name)
        if not ws: raise SystemExit(f'Faltan las variantes de {name}: ejecuta con --fotos')
        w, h = _size(IMG_R / f'{name}-{ws[-1]}.webp')
        av = ', '.join(f'/img/r/{name}-{x}.avif {x}w' for x in ws)
        wb = ', '.join(f'/img/r/{name}-{x}.webp {x}w' for x in ws)
        at = 'fetchpriority="high" decoding="async"' if lcp else ('decoding="async"' if eager else 'loading="lazy" decoding="async"')
        if declara and name not in self.fotos: self.fotos.append(name)
        c = f' class="{cls}"' if cls else ''
        return (f'<picture{c}><source type="image/avif" srcset="{av}" sizes="{sizes}">'
                f'<source type="image/webp" srcset="{wb}" sizes="{sizes}">'
                f'<img src="{foto_url(name)}" width="{w}" height="{h}" alt="{E(alt(name, self.L))}" {at}></picture>')


# ---------------------------------------------------------------- rutas
ORDEN = ['retrato', 'parejas', 'familia', 'deporte', 'naturaleza', 'embarazo', 'marcas', 'eventos']
URL = {  # línea -> (es, eu)
    'retrato': ('/es/book-retrato/', '/erretratua/'), 'parejas': ('/es/parejas/', '/bikoteak/'),
    'familia': ('/es/familia/', '/familia/'), 'deporte': ('/es/deporte/', '/kirola/'),
    'naturaleza': ('/es/naturaleza/', '/natura/'), 'embarazo': ('/es/embarazo/', '/haurdunaldia/'),
    'marcas': ('/es/marcas/', '/markak/'), 'eventos': ('/es/eventos/', '/ekitaldiak/'),
}
PAR = {  # página -> (es, eu)
    'inicio': ('/es/', '/'), 'guia': ('/es/sesion-de-fotos-gipuzkoa/', '/argazki-saioa-gipuzkoa/'),
    'sobre': ('/es/sobre-mi/', '/nori-buruz/'), 'contacto': ('/es/contacto/', '/harremanetan/'),
    'faq': ('/es/preguntas-frecuentes/', '/galderak/'), 'aviso': ('/es/aviso-legal/', '/lege-oharra/'),
    'privacidad': ('/es/privacidad/', '/pribatutasuna/'), **URL,
}
u = lambda k, L: PAR[k][0 if L == 'es' else 1]
ANILLO = ['retrato', 'marcas', 'deporte', 'eventos', 'familia', 'embarazo', 'parejas', 'naturaleza']  # 5-seo §2
PORTADA_LINEA = {'retrato': 'retrato-71', 'parejas': 'parejas-133', 'familia': 'familia-333', 'deporte': 'deporte-210',
                 'naturaleza': 'naturaleza-282', 'embarazo': 'embarazo-09', 'marcas': 'marcas-209', 'eventos': 'eventos-358'}
VIEJAS = ['/', '/es/', '/en/', '/erretratua/', '/es/book-retrato/', '/bikoteak/', '/es/parejas/', '/haurdunaldia/',
          '/es/embarazo/', '/familia/', '/es/familia/', '/kirola/', '/es/deporte/', '/natura/', '/es/naturaleza/',
          '/ekitaldiak/', '/es/eventos/', '/markak/', '/es/marcas/', '/argazki-saioa-gipuzkoa/', '/es/sesion-de-fotos-gipuzkoa/']


def tarjetas(k):
    i = ANILLO.index(k); n = len(ANILLO)
    return [ANILLO[(i - 1) % n], ANILLO[(i + 1) % n], ANILLO[(i - 2) % n], ANILLO[(i + 2) % n]]


def md(s, L=None):
    """Texto con enlaces [texto](/ruta/) -> HTML."""
    s = E(s).replace('&#x27;', "'")
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', s)


def plano(s):
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1', s)


# ---------------------------------------------------------------- CSS (de la maqueta, con lo nuevo al final)
CSS = (ROOT / 'tools' / 'site.css').read_text(encoding='utf-8')
CSS = re.sub(r'/\*.*?\*/', '', CSS, flags=re.S)
CSS = re.sub(r'\s*\n\s*', '\n', CSS).strip()

JS = '''(()=>{const c=document.querySelector(".cab"),b=c.querySelector(".menu-btn"),t=b.querySelector("span"),p=document.getElementById("menu"),m=b.dataset;
const set=o=>{b.setAttribute("aria-expanded",o);p.hidden=!o;t.textContent=o?m.cerrar:m.menu};
b.addEventListener("click",()=>set(p.hidden));
document.addEventListener("keydown",e=>{if(e.key==="Escape"&&!p.hidden){set(false);b.focus()}});
c.addEventListener("focusout",e=>{if(!p.hidden&&e.relatedTarget&&!c.contains(e.relatedTarget))set(false)});
document.addEventListener("click",e=>{if(!p.hidden&&!c.contains(e.target))set(false)});
p.addEventListener("click",e=>{if(e.target.closest("a"))set(false)});
const f=document.getElementById("clForm");if(f){const i=document.getElementById("clCode"),a=document.getElementById("clAviso"),ok=()=>{a.textContent="";i.removeAttribute("aria-invalid")};
f.addEventListener("submit",e=>{e.preventDefault();const v=i.value.normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").trim().toLowerCase().replace(/\\s+/g,"").replace(/[^a-z0-9-]/g,"");
if(!v){a.textContent="";i.setAttribute("aria-invalid","true");i.focus();setTimeout(()=>{a.textContent=a.dataset.msg},50);return}ok();window.open("https://undrlighted.pixieset.com/"+v+"/","_blank","noopener")});
i.addEventListener("input",()=>{if(a.textContent)ok()})}
if("IntersectionObserver"in window&&!matchMedia("(prefers-reduced-motion:reduce)").matches){const o=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add("in");o.unobserve(e.target)}}),{rootMargin:"0px 0px -8% 0px"});
document.querySelectorAll(".bloque>.wrap>.sec-t,.bloque>.wrap>.sec-p,.lineas>li,.hermanas>li,.pasos>li,.sobre .wrap>*,.opinion blockquote,.serie:not(.primera) .fotos-col>*,.prosa-wrap>*,.faq-wrap>*,.contacto .wrap>*,.guia-foto").forEach(el=>{if(el.getBoundingClientRect().top<innerHeight)return;
el.classList.add("rv");el.style.setProperty("--d",[...el.parentNode.children].indexOf(el)%4*80+"ms");o.observe(el)})}})();'''

# Entrada de la portada con la cámara (solo «/», «/es/» y «/en/»). La web anterior la tenía desde el 2-dic (PR #16 y #17).
# La cámara (ilustración, img/camera.webp) gira con la foto desenfocada en la pantalla, enfoca (cuadro blanco → verde),
# salta el flash y la foto de la pantalla vuela a su sitio: la primera foto del hero, la misma imagen que ya ha cargado.
# La portada se pinta normal debajo (el LCP es la foto real) y la capa se monta después, encima, con JS.
# No corre con movimiento reducido, para los bots, si se viene de otra página del sitio (document.referrer), al recargar
# o volver atrás, con #ancla o con la página bajada. Dura 2,4 s y se salta con un toque, un clic, la rueda o una tecla.
# Sin sonido y sin guardar nada. La cámara se dibuja en un <canvas>, que no cuenta para el LCP.
INTRO_JS = '''(()=>{const d=document,H=d.documentElement,o=d.querySelector(".hero-fotos .on"),im=o&&o.querySelector("img"),n=performance.getEntriesByType("navigation")[0];
if(!im||matchMedia("(prefers-reduced-motion:reduce)").matches||/bot|crawl|spider|slurp|inspectiontool/i.test(navigator.userAgent)||location.hash.length>1||scrollY>10||(n&&n.type!=="navigate"))return;
try{if(d.referrer&&new URL(d.referrer).host===location.host)return}catch(e){}
const cam=new Image();cam.src="/img/camera.webp";
const SX=313,SY=366,LW=426,LH=284,FL=1.3,DUR=.95,cl=(v,a,b)=>Math.min(b,Math.max(a,v)),io=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,out=t=>1-Math.pow(1-t,3),lp=(a,b,t)=>a+(b-a)*t;
let el,raf=0,t0=0,done=false;const EV=["pointerdown","keydown","wheel","touchstart","resize"];
function fin(){if(done)return;done=true;cancelAnimationFrame(raf);EV.forEach(v=>removeEventListener(v,fin));if(!el)return;
el.style.transition="opacity .3s";el.style.opacity=0;o.style.opacity="";H.classList.remove("intro-on");setTimeout(()=>{el.remove();o.style.transition=""},350)}
EV.forEach(v=>addEventListener(v,fin,{passive:true}));
Promise.race([Promise.all([cam.decode(),im.decode()]),new Promise((_,k)=>setTimeout(k,1500))]).then(()=>{if(done)return;
const src=im.currentSrc||im.src;el=d.createElement("div");el.className="camintro";el.setAttribute("aria-hidden","true");
el.innerHTML=`<div class="icam"><canvas width="1000" height="700"></canvas><div class="ilive"><img alt="" src="${src}"></div></div><div class="ifoto"><img alt="" src="${src}"></div><div class="iaf"></div><div class="iflash"></div>`;
const c=el.querySelector(".icam"),cv=c.querySelector("canvas"),lv=c.querySelector(".ilive img"),ft=el.querySelector(".ifoto"),af=el.querySelector(".iaf"),fl=el.querySelector(".iflash");
cv.getContext("2d").drawImage(cam,0,0,1000,700);d.body.appendChild(el);H.classList.add("intro-on");
function tick(now){if(done)return;const t=(now-t0)/1000,vw=innerWidth,vh=H.clientHeight,T=o.getBoundingClientRect(),cx=vw/2,cy=vh/2+20;
const s0=Math.min(vh*.6/800,vw*.84/560),S={x:cx-LH*s0/2,y:cy-LW*s0/2,w:LH*s0,h:LW*s0},e=out(cl(t/.75,0,1));
let a=lp(10,-90,e),s=s0*lp(.8,1,e),op=e,X=cx,Y=cy;
const r=Math.abs(a)*Math.PI/180,co=Math.abs(Math.cos(r)),si=Math.abs(Math.sin(r)),q=Math.max((LW*co+LH*si)/T.width,(LW*si+LH*co)/T.height),bl=1-cl((t-.7)/.4,0,1);
lv.style.width=T.width*q+"px";lv.style.height=T.height*q+"px";lv.style.transform=`translate(-50%,-50%) rotate(${-a}deg)`;lv.style.filter=bl>.01?`blur(${bl*8/s}px)`:"none";
el.style.backgroundColor=`rgba(21,27,36,${cl(t/.15,0,1)})`;
if(t>=FL){const f=io(cl((t-FL)/DUR,0,1)),P={x:lp(S.x,T.left,f),y:lp(S.y,T.top,f),w:lp(S.w,T.width,f),h:lp(S.h,T.height,f)};
ft.style.cssText=`opacity:1;transform:translate(${P.x}px,${P.y}px);width:${P.w}px;height:${P.h}px`;c.querySelector(".ilive").style.opacity=0;
s=Math.max(P.h/LW,P.w/LH);X=P.x+P.w/2;Y=P.y+P.h/2;a=-90;op=1-cl(f/.4,0,1);el.style.backgroundColor=`rgba(21,27,36,${1-cl((f-.2)/.7,0,1)})`}
c.style.opacity=op;c.style.transform=`translate(${X}px,${Y}px) rotate(${a}deg) scale(${s}) translate(${-SX}px,${-SY}px)`;
if(t>=.6&&t<FL){const z=S.w*.32,lk=t>=1.1,p=lk?1+.12*Math.max(0,1-(t-1.1)/.12):1;af.style.cssText=`opacity:1;width:${z}px;height:${z}px;border-color:${lk?"#5BEA6E":"#fff"};transform:translate(${S.x+S.w/2-z/2}px,${S.y+S.h*.36-z/2}px) scale(${p})`}else af.style.opacity=0;
const k=t-FL;fl.style.opacity=k>0&&k<.5?(k<.05?k/.05:1-(k-.05)/.45)*.95:0;
if(t<FL+DUR)raf=requestAnimationFrame(tick);else{o.style.opacity="";fin()}}
o.style.transition="none";o.style.opacity=0;t0=performance.now();raf=requestAnimationFrame(tick)}).catch(fin)})();'''

# Portada: cabecera transparente sobre el hero (opaca al bajar) y pase de fotos del hero como en la web publicada
# (fundido de 1,6 s cada 6 s). Las fotos 2.ª a 6.ª están en <template id="hero-mas"> y se montan 3 s después de «load»,
# para no competir con el LCP. Con movimiento reducido se queda la primera foto. Se para con la pestaña oculta,
# con el hero fuera de pantalla y mientras el ratón o el foco del teclado están en el hero (WCAG 2.2.2); el botón «pausar fotos» lo para del todo.
HOME_JS = '''(()=>{const c=document.querySelector(".cab.sobre-foto");if(c){const f=()=>c.classList.toggle("solida",scrollY>24);f();addEventListener("scroll",f,{passive:true})}
const b=document.querySelector(".hero-fotos"),t=document.getElementById("hero-mas");if(!b||!t||matchMedia("(prefers-reduced-motion:reduce)").matches)return;
const h=b.closest(".hero");let quieto=false,fuera=false;["pointerenter","focusin"].forEach(v=>h.addEventListener(v,()=>quieto=true));["pointerleave","focusout"].forEach(v=>h.addEventListener(v,()=>quieto=h.matches(":hover")||h.contains(document.activeElement)));
if("IntersectionObserver"in window)new IntersectionObserver(es=>fuera=!es[0].isIntersecting).observe(h);
let parado=false;const bp=h.querySelector(".hero-pausa");
const go=()=>setTimeout(()=>{b.append(t.content.cloneNode(true));const ps=b.querySelectorAll("picture");let i=0;
if(bp){bp.hidden=false;bp.addEventListener("click",()=>{parado=!parado;bp.textContent=parado?bp.dataset.off:bp.dataset.on;bp.setAttribute("aria-pressed",parado)});bp.setAttribute("aria-pressed","false")}
setInterval(()=>{if(parado||document.hidden||quieto||fuera||document.documentElement.classList.contains("intro-on"))return;const n=ps[(i+1)%ps.length],im=n.querySelector("img");if(!im.complete)return;ps[i].classList.remove("on");i=(i+1)%ps.length;n.classList.add("on")},6000)},3000);
document.readyState==="complete"?go():addEventListener("load",go)})();''' + INTRO_JS


# ---------------------------------------------------------------- JSON-LD
NEG = BASE + '/#negocio'; ADUR = BASE + '/#adur'; WEB = BASE + '/#web'
SERVICIO = {
    'es': {'retrato': 'Book, retrato y moda', 'parejas': 'Sesión de fotos de pareja', 'familia': 'Sesión de fotos de familia',
           'deporte': 'Fotografía deportiva', 'naturaleza': 'Sesión de fotos en la naturaleza', 'embarazo': 'Sesión de fotos de embarazo',
           'marcas': 'Fotografía para marcas', 'eventos': 'Fotografía de eventos'},
    'eu': {'retrato': 'Booka, erretratua eta moda', 'parejas': 'Bikote argazki saioa', 'familia': 'Familia argazki saioa',
           'deporte': 'Kirol argazkilaritza', 'naturaleza': 'Argazki saioa naturan', 'embarazo': 'Haurdunaldiko argazki saioa',
           'marcas': 'Argazkilaritza marketarako', 'eventos': 'Ekitaldien argazkilaritza'},
}
TIPO_SERV = {'retrato': ['Book', 'Retrato', 'Fotografía de moda', 'Fotografía editorial'], 'parejas': 'Fotografía de pareja',
             'familia': 'Fotografía de familia', 'deporte': 'Fotografía deportiva', 'naturaleza': 'Fotografía de naturaleza',
             'embarazo': 'Fotografía de embarazo', 'marcas': 'Fotografía de marca', 'eventos': 'Fotografía de eventos'}
AREA = [{'@type': 'City', 'name': 'Eibar'}, {'@type': 'AdministrativeArea', 'name': 'Gipuzkoa'},
        {'@type': 'AdministrativeArea', 'name': 'Bizkaia'}, {'@type': 'AdministrativeArea', 'name': 'Araba'},
        {'@type': 'AdministrativeArea', 'name': 'Nafarroa'},
        {'@type': 'AdministrativeArea', 'name': 'Euskadi', 'alternateName': 'País Vasco'}, {'@type': 'Place', 'name': 'Euskal Herria'}]
LICENCIA = {'es': '/es/aviso-legal/#imagenes', 'eu': '/lege-oharra/#irudiak', 'en': '/en/legal/#images'}


def comunes(L):
    desc = {'es': 'Fotografía de retrato, moda y editorial, parejas, familia, deporte, naturaleza, embarazo, marcas y eventos, con flash o luz natural, desde Eibar a toda Euskal Herria.',
            'eu': SEO['/'][2], 'en': SEO['/en/'][2]}[L]
    cat = []
    if L in ('es', 'eu'):
        cat = [{'@type': 'Service', '@id': BASE + URL[k][0 if L == 'es' else 1] + '#servicio', 'name': SERVICIO[L][k],
                'url': BASE + URL[k][0 if L == 'es' else 1]} for k in ORDEN]
    neg = {'@type': 'ProfessionalService', '@id': NEG, 'name': 'Undrlighted', 'alternateName': 'Undrlighted · Adur Juaristi',
           'description': desc, 'url': BASE + '/', 'image': BASE + '/img/retrato-moda-estudio-12.jpg', 'logo': BASE + '/img/favicon-512.png',
           'email': 'undrlighted@gmail.com', 'founder': {'@id': ADUR},
           'address': {'@type': 'PostalAddress', 'addressLocality': 'Eibar', 'addressRegion': 'Gipuzkoa', 'addressCountry': 'ES'},
           'areaServed': AREA, 'knowsLanguage': ['eu', 'es', 'en'], 'sameAs': ['https://www.instagram.com/undrlighted/']}
    if cat:
        neg['hasOfferCatalog'] = {'@type': 'OfferCatalog', 'name': {'es': 'Sesiones de fotos', 'eu': 'Argazki saioak'}[L], 'itemListElement': cat}
    persona = {'@type': 'Person', '@id': ADUR, 'name': 'Adur Juaristi', 'jobTitle': {'es': 'Fotógrafo', 'eu': 'Argazkilaria', 'en': 'Photographer'}[L],
               'url': BASE + ('/nori-buruz/' if L == 'eu' else '/es/sobre-mi/'), 'image': BASE + '/img/about-01.jpg',
               'worksFor': {'@id': NEG}, 'homeLocation': {'@type': 'City', 'name': 'Eibar'}, 'knowsLanguage': ['eu', 'es', 'en'],
               'knowsAbout': ['Retrato', 'Book', 'Fotografía de moda', 'Fotografía editorial', 'Fotografía de pareja', 'Fotografía de familia',
                              'Fotografía deportiva', 'Fotografía de naturaleza', 'Fotografía de embarazo', 'Fotografía de marca', 'Fotografía de eventos'],
               'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'UPV/EHU'}, {'@type': 'CollegeOrUniversity', 'name': 'Wrexham University'}],
               'sameAs': ['https://www.instagram.com/undrlighted/']}
    web = {'@type': 'WebSite', '@id': WEB, 'url': BASE + '/', 'name': 'Undrlighted', 'inLanguage': ['eu', 'es', 'en'], 'publisher': {'@id': NEG}}
    return [web, persona, neg]


def img_ld(name, L):
    url = BASE + foto_url(name); w, h = foto_dim(name)
    return {'@type': 'ImageObject', '@id': f'{url}#{L}', 'contentUrl': url, 'name': alt(name, L), 'width': w, 'height': h,
            'creator': {'@id': ADUR}, 'creditText': 'Adur Juaristi · Undrlighted', 'copyrightNotice': '© Adur Juaristi',
            'license': BASE + LICENCIA[L]}


def ld_script(nodes):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': nodes}, ensure_ascii=False, separators=(',', ':')) + '</script>'


# ---------------------------------------------------------------- piezas
def idiomas(L, alt_es, alt_eu, alt_en):
    out = []
    for code, href, lab in (('es', alt_es, 'ES, castellano'), ('eu', alt_eu, 'EU, euskara'), ('en', alt_en, 'EN, English')):
        cur = ' aria-current="true"' if code == L else ''
        out.append(f'<li><a href="{href}" lang="{code}" hreflang="{code}"{cur} aria-label="{lab}">{code.upper()}</a></li>')
    return ''.join(out)


def cabecera(L, alts, portada=False):
    """portada=True: cabecera de la web publicada, transparente sobre el hero (se vuelve opaca al bajar)."""
    C = P.COMUN[L]
    if L == 'en':
        trab = ''.join(f'<li><a href="{URL[k][0]}" hreflang="es">{E(P.TARJETA["en"][k][0])}</a></li>' for k in ORDEN)
        mas = (f'<li><a href="/en/#contact">{C["contacto"]}</a></li><li><a href="/en/#{P.CLIENTES["en"]["id"]}">{C["clientes"]}</a></li>'
               f'<li><a href="/en/legal/">{C["aviso"]}</a></li>')
        home = '/en/'
    else:
        trab = ''.join(f'<li><a href="{u(k, L)}">{E(P.TARJETA[L][k][0])}</a></li>' for k in ORDEN)
        mas = ''.join(f'<li><a href="{u(k, L)}">{E(C[k])}</a></li>' for k in ('sobre', 'faq', 'contacto', 'guia'))
        home = u('inicio', L)
    idi = idiomas(L, *alts)
    cls = 'cab sobre-foto' if portada else 'cab'
    return f'''<header class="{cls}">
<div class="wrap">
<a class="logo" href="{home}" aria-label="{C['inicio_aria']}"><span class="ul"><img src="/img/r/logo-ul-68.webp" width="34" height="34" alt=""></span><span class="nom" aria-hidden="true">Undrlighted</span></a>
<div class="herr">
<span class="vh" id="c-idioma">{C['idiomas']}</span><ul class="idiomas" aria-labelledby="c-idioma">{idi}</ul>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" data-menu="{C['menu']}" data-cerrar="{C['cerrar']}"><span>{C['menu']}</span><i aria-hidden="true"></i></button>
</div>
</div>
<nav id="menu" class="panel" aria-label="{C['principal']}" hidden>
<div class="wrap">
<div><p class="mono" id="m-trabajos">{C['g_trabajos']}</p><ul aria-labelledby="m-trabajos">{trab}</ul></div>
<div class="sec"><p class="mono" id="m-mas">{C['g_mas']}</p><ul aria-labelledby="m-mas">{mas}</ul></div>
<div class="idiomas-m"><p class="mono" id="m-idioma">{C['g_idioma']}</p><ul aria-labelledby="m-idioma">{idi}</ul></div>
</div>
</nav>
</header>
'''


def pie(L, extra=''):
    C = P.COMUN[L]
    if L == 'en':
        links = [('/en/legal/', C['aviso']), ('/en/legal/#privacy', C['privacidad']), ('/en/legal/#cookies', C['cookies']),
                 (f'/en/#{P.CLIENTES["en"]["id"]}', C['clientes'])]
    else:
        ck = '#cookies' if L == 'es' else '#cookieak'
        links = [(u('aviso', L), C['aviso']), (u('privacidad', L), C['privacidad']), (u('privacidad', L) + ck, C['cookies']),
                 (u('contacto', L) + '#' + P.CLIENTES[L]['id'], C['clientes'])]
    li = ''.join(f'<li><a href="{h}">{E(t)}</a></li>' for h, t in links)
    return f'''<footer class="pie">
<div class="wrap">
<p>{E(C['pie'])}</p>
<nav aria-label="{C['legal']}"><ul>{li}</ul></nav>
</div>
</footer>
<script>{JS}</script>{extra}
</body>
</html>
'''


def head(L, path, title, desc, alternates, ld, og_img=None, extra=''):
    og_img = og_img or 'retrato-77'  # imagen por defecto: la de la portada
    hl = ''.join(f'<link rel="alternate" hreflang="{h}" href="{BASE}{p}">' for h, p in alternates)
    w, h = foto_dim(og_img)
    og = (f'<meta property="og:image" content="{BASE}{foto_url(og_img)}"><meta property="og:image:width" content="{w}">'
          f'<meta property="og:image:height" content="{h}"><meta property="og:image:alt" content="{E(alt(og_img, L))}">')
    loc = {'es': 'es_ES', 'eu': 'eu_ES', 'en': 'en_GB'}[L]
    return f'''<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{BASE}{path}">
{hl}
<meta property="og:type" content="website"><meta property="og:site_name" content="Undrlighted"><meta property="og:locale" content="{loc}">
<meta property="og:url" content="{BASE}{path}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">{og}
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#151B24">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="64x64" href="/img/favicon-64.png">
<link rel="apple-touch-icon" href="/img/icon-180.png">
<link rel="preload" href="/fonts/bodoni-moda-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/jost-var.woff2" as="font" type="font/woff2" crossorigin>{extra}
<script>document.documentElement.classList.add("js")</script>
<style>{CSS}</style>
<noscript><style>.cab{{position:relative}}.panel[hidden]{{display:block}}.menu-btn{{display:none}}</style></noscript>
{ld}
</head>
<body>
<a class="skip" href="#contenido">{P.COMUN[L]['skip']}</a>
'''


def alternates_de(clave):
    es, eu = PAR[clave]
    alts = [('eu', eu), ('es', es)]
    if clave == 'inicio': alts.append(('en', '/en/'))
    # /en/legal/ declara como alternativas el aviso legal; la privacidad no, para que el hreflang sea recíproco
    if clave == 'aviso': alts.append(('en', '/en/legal/'))
    alts.append(('x-default', eu))
    return alts


def lang_links(clave):
    es, eu = PAR[clave]
    en = '/en/legal/' if clave in ('aviso', 'privacidad') else '/en/'
    return es, eu, en


S_TILE = '(min-width:1440px) 310px, (min-width:900px) calc((100vw - 200px)/4), 46vw'
S_BIG = '(min-width:900px) min(calc(80vh - 123px), calc(60vw - 248px), 627px), (min-width:768px) 60vw, 90vw'
S_SM = '(min-width:900px) min(calc(40vh - 61px), calc(30vw - 124px), 313px), (min-width:768px) 30vw, 44vw'
S_HALF = '(min-width:900px) min(calc(60vh - 92px), calc(45vw - 186px), 470px), (min-width:768px) 45vw, 44vw'


def tile(pg, k, nombre, desc, href, extra=''):
    return (f'<li><a class="linea" href="{href}"{extra}>{pg.pic(PORTADA_LINEA[k], S_TILE)}'
            f'<h3>{E(nombre)}</h3><p>{E(desc)}</p></a></li>')


def bloque_contacto(L, h, p, extra_p, ident=''):
    C = P.COMUN[L]
    idattr = f' id="{ident}"' if ident else ''
    return f'''<section class="contacto"{idattr} aria-labelledby="h-contacto">
<div class="wrap">
<div>
<h2 class="sec-t" id="h-contacto">{E(h)}</h2>
<p class="sec-p">{E(p)}</p>
{extra_p}
</div>
<dl>
<div><dt>{C['correo']}</dt><dd><a href="mailto:undrlighted@gmail.com">undrlighted@gmail.com</a></dd></div>
<div><dt>{C['instagram']}</dt><dd><a href="https://www.instagram.com/undrlighted/">@undrlighted</a></dd></div>
</dl>
</div>
</section>
'''


def opinion(L, q, c):
    C = P.COMUN[L]
    la = '' if L == 'es' else ' lang="es"'
    return f'''<section class="opinion" aria-labelledby="h-opinion">
<div class="wrap">
<h2 class="vh" id="h-opinion">{C['opinion']}</h2>
<blockquote>
<p{la}>{E(q)}</p>
<cite class="mono">{E(c)}</cite>
</blockquote>
</div>
</section>
'''


def form_clientes(L):
    K = P.CLIENTES[L]
    return f'''<section class="bloque clientes" id="{K['id']}" aria-labelledby="h-clientes">
<div class="wrap">
<h2 class="sec-t" id="h-clientes">{E(K['h'])}</h2>
<p class="sec-p">{E(K['p'])}</p>
<form class="cl-form" id="clForm" autocomplete="off">
<label for="clCode">{E(K['l'])}</label>
<div class="cl-row"><input id="clCode" name="code" type="text" autocapitalize="none" autocorrect="off" spellcheck="false" aria-describedby="clAviso"><button class="btn" type="submit">{E(K['go'])}</button></div>
<p class="cl-aviso" id="clAviso" role="status" aria-live="polite" data-msg="{E(K['vacio'])}"></p>
<p class="hint">{E(K['hint'])}</p>
</form>
</div>
</section>
'''


def migas(L, nombre, path):
    C = P.COMUN[L]
    home = u('inicio', L)
    html_ = f'<nav class="migas wrap" aria-label="{C["migas"]}"><ol><li><a href="{home}">{C["inicio"]}</a></li><li aria-current="page">{E(nombre)}</li></ol></nav>'
    ld = {'@type': 'BreadcrumbList', '@id': BASE + path + '#migas', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': C['inicio'], 'item': BASE + home},
        {'@type': 'ListItem', 'position': 2, 'name': nombre, 'item': BASE + path}]}
    return html_, ld


def faq_html(items, cls='faq'):
    return f'<div class="{cls}">' + ''.join(f'<details><summary>{E(q)}</summary><p>{md(a)}</p></details>' for q, a in items) + '</div>'


def faq_ld(path, L, items):
    return {'@type': 'FAQPage', '@id': BASE + path + '#faq', 'inLanguage': L, 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plano(a)}} for q, a in items]}


def webpage(path, L, title, desc, tipo='WebPage', about=NEG, primary=None, migas_id=True):
    n = {'@type': tipo, '@id': BASE + path + '#pagina', 'url': BASE + path, 'name': title, 'description': desc,
         'inLanguage': L, 'isPartOf': {'@id': WEB}, 'about': {'@id': about}}
    if migas_id: n['breadcrumb'] = {'@id': BASE + path + '#migas'}
    if tipo == 'AboutPage': n['mainEntity'] = {'@id': ADUR}
    if primary: n['primaryImageOfPage'] = {'@id': f'{BASE}{foto_url(primary)}#{L}'}
    return n


SALIDA = {}  # ruta -> html


NOWRAP = [('2–3 semanas', '<span class="nw">2–3</span> semanas'), ('2-3 aste', '<span class="nw">2-3</span> aste')]


def escribe(path, html_):
    cab, cuerpo = html_.split('<body>', 1)
    for a, b in NOWRAP: cuerpo = cuerpo.replace(a, b)
    SALIDA[path] = cab + '<body>' + cuerpo


# ---------------------------------------------------------------- portadas
# Hero de la web publicada (src/template.html de 58bbc4c): foto a la derecha, a sangre y fundida hacia el lado oscuro,
# antetítulo + titular en dos tonos (el H1 entero, como en la web vieja), párrafo, línea pequeña y dos botones en píldora.
# Es un pase de fotos: la primera es el LCP; las demás van en un <template> y el JS las monta después de «load».
HERO = ['retrato-x06', 'deporte-210', 'retrato-x10', 'retrato-s06', 'parejas-153', 'eventos-396']
S_HERO = '(min-width:900px) 58vw, 150vw'   # en móvil la foto llena el alto de la pantalla: sale más ancha que la pantalla

# «Lanak»: rejilla asimétrica de 12 columnas (escritorio) y 2 (móvil). Por línea: columnas en escritorio, ancho en móvil
# («e» entera o «m» media), segunda foto si va en díptico y si lleva el visor (marcas ámbar de enfoque).
MOSAICO_HOME = {
    'retrato': (7, 'e', ('retrato-77', 'retrato-71'), True),      # díptico: las dos fotos del díptico anterior siguen en la portada
    'parejas': (4, 'm', None, False),
    'familia': (4, 'm', None, False),
    'deporte': (5, 'e', None, True),
    'naturaleza': (7, 'e', ('naturaleza-282', 'naturaleza-288'), False),
    'embarazo': (4, 'm', None, False),
    'marcas': (4, 'm', None, False),
    'eventos': (6, 'e', None, True),
}


def s_mos(n, mov, f=1.0):
    """sizes de una tarjeta del mosaico de la portada: n columnas de 12 en escritorio; «e» o «m» en móvil; f = parte de la tarjeta."""
    m = {'e': 'calc(100vw - 40px)', 'm': 'calc(50vw - 27px)'}[mov]
    if f != 1: m = f'calc(({m[5:-1]}) * {f})'
    return (f'(min-width:1440px) {round(1312 * n / 12 * f)}px, (min-width:900px) calc(({n / 12 * 100:.1f}vw - {round(128 * n / 12)}px) * {f}), {m}')


def tile_home(pg, k, nombre, desc, href, extra=''):
    n, mov, dip, visor = MOSAICO_HOME[k]
    v = ' visor' if visor else ''
    if dip:
        fotos = (f'<div class="dip">{pg.pic(dip[0], s_mos(n, mov, .56), cls="o" + v)}'
                 f'{pg.pic(dip[1], s_mos(n, mov, .52), cls="l")}</div>')
    else:
        fotos = pg.pic(PORTADA_LINEA[k], s_mos(n, mov), cls=v.strip())
    return f'<li><a class="linea" href="{href}"{extra}>{fotos}<h3>{E(nombre)}</h3><p>{E(desc)}</p></a></li>'


FLECHA = '<svg viewBox="0 0 14 14" width="14" height="14" fill="none" stroke="currentColor" aria-hidden="true" focusable="false"><path d="M1 13L13 1M5 1h8v8"/></svg>'


PAUSA = {'eu': ('Argazkiak gelditu', 'Argazkiak martxan jarri'), 'es': ('Pausar fotos', 'Reanudar fotos'),
         'en': ('Pause photos', 'Play photos')}

def portada(L):
    path = {'es': '/es/', 'eu': '/', 'en': '/en/'}[L]
    title, h1, desc = SEO[path]
    I = P.INICIO[L]; pg = Pagina(L); C = P.COMUN[L]
    assert ' '.join(I['hero_l']) == I['lema'], I['hero_l']
    if L == 'en':
        tiles = ''.join(tile_home(pg, k, *P.TARJETA['en'][k], URL[k][0], ' hreflang="es"') for k in ORDEN)
    else:
        src = P.MOSAICO_ES if L == 'es' else P.TARJETA['eu']
        tiles = ''.join(tile_home(pg, k, *src[k], u(k, L)) for k in ORDEN)
    contacto_href = '/en/#contact' if L == 'en' else '#contacto'
    sobre_link = f'<p><a class="suelto" href="{u("sobre", L)}">{E(I["mas_sobre"])}</a></p>' if I['mas_sobre'] else ''
    l1, l2 = I['hero_l']
    mas = ''.join(pg.pic(n, S_HERO, eager=True, declara=False) for n in HERO[1:])
    body = f'''<main id="contenido">
<section class="hero" aria-labelledby="h1">
<div class="hero-fotos">{pg.pic(HERO[0], S_HERO, cls='on', lcp=True)}</div>
<template id="hero-mas">{mas}</template>
<div class="wrap hero-copy">
<h1 class="hero-t" id="h1"><span class="k">{E(h1)}</span> <span class="l">{E(l1)}</span> <span class="l">{E(l2)}</span></h1>
<div class="hero-meta">
<p>{E(I['entrada'])}<span class="hero-tag">{E(I['etiqueta'])}</span></p>
<div class="hero-ctas"><a class="cta" href="{contacto_href}"><span>{E(I['suelto'])}</span>{FLECHA}</a><a class="cta ghost" href="#trabajos">{E(I['btn'])}</a><button class="cta ghost hero-pausa" type="button" hidden data-on="{E(PAUSA[L][0])}" data-off="{E(PAUSA[L][1])}">{E(PAUSA[L][0])}</button></div>
</div>
</div>
</section>

<section class="bloque lanak" id="trabajos" aria-labelledby="h-trabajos">
<div class="wrap">
<h2 class="sec-t" id="h-trabajos">{E(I['trabajos_h'])}</h2>
<p class="sec-p">{E(I['trabajos_p'])}</p>
<ul class="lineas asim">
{tiles}
</ul>
</div>
</section>

<section class="bloque sobre" aria-labelledby="h-sobre">
<div class="wrap">
{pg.pic('sobre-mi', '(min-width:1440px) 400px, (min-width:900px) min(400px, calc(41.6vw - 69px)), min(90vw,400px)')}
<div>
<h2 class="sec-t" id="h-sobre">{E(I['sobre_h'])}</h2>
<p class="sec-p">{E(I['sobre_p'])}</p>
<p class="cierre">{E(I['cierre'])}</p>
{sobre_link}
</div>
</div>
</section>

{opinion(L, *I['opinion'])}'''
    nodes = comunes(L)
    if L == 'en':
        body += f'''
<section class="bloque" aria-labelledby="h-faq">
<div class="wrap faq-wrap">
<h2 class="sec-t" id="h-faq">{E(I['faq_h'])}</h2>
{faq_html(I['faq'])}
</div>
</section>
'''
        nodes.append(faq_ld(path, L, I['faq']))
        body += bloque_contacto(L, I['contacto_h'], I['contacto_p'], '', 'contact')
        body += form_clientes(L)
    else:
        body += bloque_contacto(L, I['contacto_h'], I['contacto_p'], f'<p class="lugar">{E(I["lugar"])}</p>', 'contacto')
    body += '</main>\n'
    nodes.append(webpage(path, L, title, desc, primary='retrato-77', migas_id=False))
    nodes += [img_ld(n, L) for n in pg.fotos]
    alts = [('eu', '/'), ('es', '/es/'), ('en', '/en/'), ('x-default', '/')]
    cursiva = '\n<link rel="preload" href="/fonts/bodoni-moda-400-italic.woff2" as="font" type="font/woff2" crossorigin>'
    html_ = (head(L, path, title, desc, alts, ld_script(nodes), 'retrato-77', cursiva) + cabecera(L, ('/es/', '/', '/en/'), portada=True)
             + body + pie(L, f'\n<script>{HOME_JS}</script>'))
    escribe(path, html_); REG[path] = (L, pg.fotos, alts)


REG = {}  # ruta -> (idioma, fotos, alternates) para el sitemap


# ---------------------------------------------------------------- líneas
SERIES = {  # bloques de fotos por serie: ('t', g, s1, s2) trío (inv si va al final), ('d', a, b) pareja
    'retrato': [[('t', 'retrato-77', 'retrato-71', 'retrato-82')], [('ti', 'retrato-243', 'retrato-254', 'retrato-268')]],
    'parejas': [[('t', 'parejas-133', 'parejas-153', 'parejas-172')], [('ti', 'parejas-116', 'parejas-97', 'parejas-112')]],
    'familia': [[('t', 'familia-333', 'familia-345', 'familia-338')], [('d', 'familia-309', 'familia-315')]],
    'deporte': [[('d', 'deporte-210', 'deporte-206'), ('d', 'deporte-207', 'deporte-211')]],
    'naturaleza': [[('t', 'naturaleza-288', 'naturaleza-282', 'naturaleza-280'), ('d', 'naturaleza-292', 'naturaleza-290')]],
    'embarazo': [[('d', 'embarazo-02', 'embarazo-03')], [('ti', 'embarazo-09', 'embarazo-05', 'embarazo-06')]],
    'marcas': [[('t', 'marcas-209', 'marcas-198', 'marcas-204')]],
    'eventos': [[('t', 'eventos-358', 'eventos-357', 'eventos-365')], [('ti', 'eventos-396', 'eventos-395', 'eventos-389')]],
}


def bloque_fotos(pg, b, primero):
    kind = b[0]
    if kind == 'd':
        return f'<div class="fotos dos">{pg.pic(b[1], S_HALF, lcp=primero)}{pg.pic(b[2], S_HALF)}</div>'
    g, s1, s2 = b[1:]
    if kind == 't':
        return f'<div class="fotos">{pg.pic(g, S_BIG, cls="g", lcp=primero)}{pg.pic(s1, S_SM)}{pg.pic(s2, S_SM)}</div>'
    return f'<div class="fotos inv">{pg.pic(s1, S_SM, lcp=primero)}{pg.pic(s2, S_SM)}{pg.pic(g, S_BIG, cls="g")}</div>'


def linea(k, L):
    path = URL[k][0 if L == 'es' else 1]
    title, h1, desc = SEO[path]
    T = LINEAS[k][L]; C = P.COMUN[L]; pg = Pagina(L)
    assert T['h1'] == h1, (k, L, T['h1'], h1)
    nombre = P.TARJETA[L][k][0]
    mig, mig_ld = migas(L, nombre, path)
    out = [f'<main id="contenido">\n{mig}\n<div class="cabeza wrap">\n<h1>{E(h1)}</h1>\n<div class="intro">\n<p>{md(T["intro"])}</p>\n<p class="geo">{E(T["geo"])}</p>\n</div>\n</div>\n']
    primero = True
    for i, (s, bloques) in enumerate(zip(T['series'], SERIES[k])):
        cols = ''.join(bloque_fotos(pg, b, primero and j == 0) for j, b in enumerate(bloques)); primero = False
        ancha = ' ancha' if all(b[0] == 'd' for b in bloques) else ''
        out.append(f'''<section class="serie{' primera' if i == 0 else ''}" aria-labelledby="h-s{i + 1}">
<div class="wrap">
<header><span class="num" aria-hidden="true">{i + 1:02d}</span><h2 class="sec-t" id="h-s{i + 1}">{E(s['t'])}</h2><p>{E(s['p'])}</p><p class="mono anio">{C['anio']}</p></header>
<div class="fotos-col{ancha}">{cols}</div>
</div>
</section>
''')
    if T.get('opinion'): out.append(opinion(L, T['opinion']['q'], T['opinion']['c']))
    if T.get('moda'):
        out.append(f'''<section class="bloque" aria-labelledby="h-moda">
<div class="wrap prosa-wrap">
<h2 class="sec-t" id="h-moda">{E(T['h2']['moda'])}</h2>
<div class="prosa">{''.join(f'<p>{md(p)}</p>' for p in T['moda'])}</div>
</div>
</section>
''')
    pasos = ''.join(f'<li><h3>{E(a)}</h3><p>{E(b)}</p></li>' for a, b in T['pasos'])
    out.append(f'''<section class="bloque" aria-labelledby="h-sesion">
<div class="wrap">
<h2 class="sec-t" id="h-sesion">{E(T['h2']['pasos'])}</h2>
<ol class="pasos">{pasos}</ol>
</div>
</section>
<section class="bloque" aria-labelledby="h-donde">
<div class="wrap prosa-wrap">
<h2 class="sec-t" id="h-donde">{E(T['h2']['donde'])}</h2>
<div class="prosa">{''.join(f'<p>{md(p)}</p>' for p in T['donde'])}</div>
</div>
</section>
<section class="bloque" aria-labelledby="h-faq">
<div class="wrap faq-wrap">
<h2 class="sec-t" id="h-faq">{E(T['h2']['faq'])}</h2>
{faq_html(T['faq'])}
</div>
</section>
''')
    cards = tarjetas(k)
    assert [c[0] for c in T['cards']] == [P.TARJETA[L][c][0] for c in cards], (k, L, T['cards'])
    tl = ''.join(tile(pg, c, *P.TARJETA[L][c], u(c, L)) for c in cards)
    out.append(f'''<section class="bloque" aria-labelledby="h-otras">
<div class="wrap">
<h2 class="sec-t" id="h-otras">{E(T['h2']['cards'])}</h2>
<ul class="hermanas">{tl}</ul>
</div>
</section>
''')
    out.append(bloque_contacto(L, T['cta'][0], T['cta'][1], f'<p class="lugar"><a class="suelto" href="{u("contacto", L)}">{C["todas"]}</a></p>'))
    out.append('</main>\n')
    first = SERIES[k][0][0][1]
    nodes = comunes(L)
    nodes.append(webpage(path, L, title, desc, about=BASE + path + '#servicio', primary=first))
    srv = {'@type': 'Service', '@id': BASE + path + '#servicio', 'name': SERVICIO[L][k], 'serviceType': TIPO_SERV[k], 'url': BASE + path,
           'provider': {'@id': NEG}, 'areaServed': [AREA[1], AREA[2], AREA[5], AREA[6]], 'image': {'@id': f'{BASE}{foto_url(first)}#{L}'}}
    nodes += [srv, mig_ld, faq_ld(path, L, T['faq'])] + [img_ld(n, L) for n in pg.fotos]
    alts = alternates_de(k)
    html_ = head(L, path, title, desc, alts, ld_script(nodes), first) + cabecera(L, lang_links(k)) + ''.join(out) + pie(L)
    escribe(path, html_); REG[path] = (L, pg.fotos, alts)


# ---------------------------------------------------------------- páginas nuevas
def pagina_simple(clave, L, contenido, tipo='WebPage', extra_ld=(), pg=None, primary=None, nombre=None):
    path = u(clave, L)
    title, h1, desc = SEO[path]
    pg = pg or Pagina(L)
    mig, mig_ld = migas(L, nombre or h1, path)
    body = f'<main id="contenido">\n{mig}\n' + contenido(h1, pg) + '</main>\n'
    nodes = comunes(L) + [webpage(path, L, title, desc, tipo=tipo, primary=primary), mig_ld] + list(extra_ld) + [img_ld(n, L) for n in pg.fotos]
    alts = alternates_de(clave)
    html_ = head(L, path, title, desc, alts, ld_script(nodes), primary) + cabecera(L, lang_links(clave)) + body + pie(L)
    escribe(path, html_); REG[path] = (L, pg.fotos, alts)


def mosaico(pg, L, h):
    src = P.MOSAICO_ES if L == 'es' else P.TARJETA['eu']
    tiles = ''.join(tile(pg, k, *src[k], u(k, L)) for k in ORDEN)
    return f'''<section class="bloque" aria-labelledby="h-lineas">
<div class="wrap">
<h2 class="sec-t" id="h-lineas">{E(h)}</h2>
<ul class="lineas">{tiles}</ul>
</div>
</section>
'''


def contacto(L):
    K = P.CONTACTO[L]; C = P.COMUN[L]

    def c(h1, pg):
        datos = ''.join(f'<div><dt>{E(a)}</dt><dd class="txt">{E(b)}</dd></div>' for a, b in K['datos'])
        return f'''<div class="cabeza wrap solo">
<h1>{E(h1)}</h1>
<div class="intro"><p>{E(K['intro'])}</p></div>
</div>
<section class="contacto pagina-contacto" aria-label="{C['contacto']}">
<div class="wrap">
<dl>
<div><dt>{C['correo']}</dt><dd><a href="mailto:undrlighted@gmail.com">undrlighted@gmail.com</a></dd></div>
<div><dt>{C['instagram']}</dt><dd><a href="https://www.instagram.com/undrlighted/">@undrlighted</a></dd></div>
</dl>
<dl class="datos">{datos}
<div><dd class="txt"><a class="suelto" href="{u('faq', L)}">{E(K['faq_link'])}</a></dd></div>
</dl>
</div>
</section>
{form_clientes(L)}'''
    pagina_simple('contacto', L, c, tipo='ContactPage', nombre=C['contacto'])


def preguntas(L):
    F = P.FAQ[L]; C = P.COMUN[L]

    def c(h1, pg):
        return f'''<div class="cabeza wrap solo"><h1>{E(h1)}</h1></div>
<section class="bloque primera" aria-label="{C['faq']}">
<div class="wrap">
{faq_html(F['items'], 'faq ancha')}
<p class="cierre-faq">{md(F['cierre'])}</p>
</div>
</section>
'''
    path = u('faq', L)
    pagina_simple('faq', L, c, extra_ld=[faq_ld(path, L, F['items'])], nombre=C['faq'])


def sobre_mi(L):
    S = P.SOBRE[L]; C = P.COMUN[L]; pg = Pagina(L)

    def c(h1, pg):
        ps = ''.join(f'<p>{E(p)}</p>' for p in S['p'])
        return f'''<section class="bloque sobre sobre-pagina" aria-labelledby="h1">
<div class="wrap">
{pg.pic('sobre-mi', '(min-width:1440px) 400px, (min-width:900px) min(400px, calc(41.6vw - 69px)), min(90vw,400px)', lcp=True)}
<div>
<h1 class="sec-t" id="h1">{E(h1)}</h1>
<div class="prosa">{ps}</div>
<p class="mono equipo-h">{E(S['equipo_h'])}</p>
<p class="equipo">{E(S['equipo'])}</p>
<p class="cierre">{E(S['cierre'])} <a href="{u('contacto', L)}">{E(S['cierre_link'])}</a></p>
</div>
</div>
</section>
{mosaico(pg, L, S['lineas_h'])}'''
    pagina_simple('sobre', L, c, tipo='AboutPage', pg=pg, primary='sobre-mi', nombre=C['sobre'])


# Fotos ya usadas en las líneas, una tras el H2 que les corresponde (índice del H2 en el cuerpo)
GUIA_FOTOS = {0: 'familia-345', 1: 'parejas-112', 2: 'naturaleza-280', 3: 'naturaleza-288'}
S_GUIA = '(min-width:600px) 440px, calc(100vw - 40px)'


GUIA_FIRMA = {'es': 'Texto y fotos: Adur Juaristi. Actualizado el 14 de diciembre de 2026.',
              'eu': 'Testua eta argazkiak: Adur Juaristi. 2026ko abenduaren 14an eguneratua.'}
GUIA_MOD = '2026-12-14'  # cambiar junto con la firma solo tras un cambio real de contenido


def guia(L):
    G = GUIA[L]; C = P.COMUN[L]; pg = Pagina(L)
    path = u('guia', L)

    def c(h1, pg):
        # Cabecera propia: H1 y el primer párrafo; el segundo abre el cuerpo
        partes = G['body'].split('<h2>')
        assert len(partes) == 7, len(partes)
        for i, n in GUIA_FOTOS.items():
            partes[i + 1] = partes[i + 1].replace('</h2>', '</h2>' + pg.pic(n, S_GUIA, cls='guia-foto'), 1)
        body = ''.join(f'<p>{E(p)}</p>' for p in G['p'][1:]) + '<h2 class="sec-t">'.join(partes)
        return f'''<div class="cabeza guia-cab wrap">
<h1>{E(h1)}</h1>
<div class="intro"><p>{E(G['p'][0])}</p><p class="firma">{E(GUIA_FIRMA[L])}</p></div>
</div>
<section class="bloque" aria-label="{E(h1)}">
<div class="wrap">
<div class="prosa guia">{body}</div>
</div>
</section>
<section class="bloque" aria-labelledby="h-faq">
<div class="wrap faq-wrap">
<h2 class="sec-t" id="h-faq">{C['faq']}</h2>
{faq_html(G['faq'])}
</div>
</section>
{mosaico(pg, L, P.SOBRE[L]['lineas_h'])}{bloque_contacto(L, P.INICIO[L]['contacto_h'], P.INICIO[L]['contacto_p'], f'<p class="lugar"><a class="suelto" href="{u("contacto", L)}">{C["todas"]}</a></p>')}'''
    title, h1, desc = SEO[path]
    art = {'@type': 'Article', '@id': BASE + path + '#articulo', 'headline': h1, 'inLanguage': L, 'about': {'@id': NEG},
           'author': {'@id': ADUR}, 'publisher': {'@id': NEG}, 'mainEntityOfPage': {'@id': BASE + path + '#pagina'},
           'datePublished': '2026-12-02', 'dateModified': GUIA_MOD, 'image': {'@id': f'{BASE}{foto_url(GUIA_FOTOS[0])}#{L}'}}
    pagina_simple('guia', L, c, extra_ld=[art, faq_ld(path, L, G['faq'])], pg=pg, nombre=C['guia'])


def legal(clave, L):
    C = P.COMUN[L]

    def c(h1, pg):
        if clave == 'aviso':
            sec = LEGAL['ES · Aviso legal' if L == 'es' else 'EU · Lege-oharra']['html']
            sec = sec.replace('<p><b>Propiedad intelectual.', '<p id="imagenes"><b>Propiedad intelectual.').replace(
                '<p><b>Jabetza intelektuala.', '<p id="irudiak"><b>Jabetza intelektuala.')
            cuerpo = f'<div class="prosa legal">{sec}</div>'
        else:
            pk, ck = ('ES · Política de privacidad', 'ES · Política de cookies') if L == 'es' else ('EU · Pribatutasun-politika', 'EU · Cookie-politika')
            cid = 'cookies' if L == 'es' else 'cookieak'
            cuerpo = (f'<div class="prosa legal"><h2 class="sec-t">{E(LEGAL[pk]["h"])}</h2>{LEGAL[pk]["html"]}'
                      f'<h2 class="sec-t" id="{cid}">{E(LEGAL[ck]["h"])}</h2>{LEGAL[ck]["html"]}</div>')
        return f'''<div class="cabeza wrap solo"><h1>{E(h1)}</h1></div>
<section class="bloque primera" aria-label="{E(h1)}">
<div class="wrap">
{cuerpo}
</div>
</section>
'''
    pagina_simple(clave, L, c, nombre=C['aviso' if clave == 'aviso' else 'privacidad'])


def legal_en():
    path = '/en/legal/'; L = 'en'
    title, h1, desc = P.EN_LEGAL
    sec = LEGAL['EN · Legal notice, privacy and cookies']['html']
    for ancla in ('id="images"', 'id="privacy"', 'id="cookies"'): assert ancla in sec, ancla
    C = P.COMUN[L]
    mig = f'<nav class="migas wrap" aria-label="{C["migas"]}"><ol><li><a href="/en/">{C["inicio"]}</a></li><li aria-current="page">{E(h1)}</li></ol></nav>'
    mig_ld = {'@type': 'BreadcrumbList', '@id': BASE + path + '#migas', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': C['inicio'], 'item': BASE + '/en/'},
        {'@type': 'ListItem', 'position': 2, 'name': h1, 'item': BASE + path}]}
    body = f'''<main id="contenido">
{mig}
<div class="cabeza wrap solo"><h1>{E(h1)}</h1></div>
<section class="bloque primera" aria-label="{E(h1)}">
<div class="wrap">
<div class="prosa legal">{sec}</div>
</div>
</section>
</main>
'''
    nodes = comunes(L) + [webpage(path, L, title, desc), mig_ld]
    # De vuelta, al aviso legal (el mismo destino que el selector de idioma de esta página)
    alts = [('eu', '/lege-oharra/'), ('es', '/es/aviso-legal/'), ('en', path), ('x-default', '/lege-oharra/')]
    html_ = head(L, path, title, desc, alts, ld_script(nodes)) + cabecera(L, ('/es/aviso-legal/', '/lege-oharra/', '/en/legal/')) + body + pie(L)
    escribe(path, html_); REG[path] = (L, [], alts)


# ---------------------------------------------------------------- guardia, sitemap, robots
PROHIBIDO = ['WhatsApp', 'wa.me', 'bodas:', '/img/bodas-', 'preboda', 'ezkontza aurreko', 'Ezkontza aurreko',
             'price-only', 'data-page="packs"', 'nav_packs', 'packs_h', 'book:"', 'Reservar', 'Erreserbatu', '€',
             'SHOW_PRICES=true', 'localStorage', 'sessionStorage', 'document.cookie', 'cloudflareinsights', 'fonts.googleapis',
             'BORRADOR', '[LUGAR', '(publicado)']
SOLO_LD = ['Euskadi', 'País Vasco', 'Basque Country']
LDRE = re.compile(r'<script type="application/ld\+json">.*?</script>', re.S)


def guardia(nombre, texto):
    fuera = [p for p in PROHIBIDO if p in texto] + [p for p in SOLO_LD if p in LDRE.sub('', texto)]
    if re.search(r'\+34|\b6\d{2}[ .]?\d{2}[ .]?\d{2}[ .]?\d{2}\b', LDRE.sub('', texto)): fuera.append('teléfono')
    if fuera: raise SystemExit(f'GUARDIA: {nombre}: {fuera}')


def sitemaps():
    rutas = sorted(REG, key=lambda p: (p.count('/'), p))
    xs = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for p in rutas:
        xs.append(f'<url><loc>{BASE}{p}</loc><lastmod>{HOY}</lastmod>')
        for h, a in REG[p][2]:
            xs.append(f'  <xhtml:link rel="alternate" hreflang="{h}" href="{BASE}{a}"/>')
        xs.append('</url>')
    xs.append('</urlset>')
    (ROOT / 'sitemap.xml').write_text('\n'.join(xs) + '\n', encoding='utf-8')
    im = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for p in rutas:
        fs = REG[p][1]
        if not fs: continue
        im.append(f'<url><loc>{BASE}{p}</loc>')
        for n in fs: im.append(f'  <image:image><image:loc>{BASE}{foto_url(n)}</image:loc></image:image>')
        im.append('</url>')
    im.append('</urlset>')
    (ROOT / 'sitemap-imagenes.xml').write_text('\n'.join(im) + '\n', encoding='utf-8')
    # Buscadores y asistentes de IA pueden leer y citar la web; los bots que solo recogen datos para entrenar
    # modelos, no (las fotos son de Adur). Google-Extended se deja: también sirve para Gemini.
    entreno = ''.join(f'User-agent: {b}\nDisallow: /\n\n' for b in ('GPTBot', 'ClaudeBot', 'meta-externalagent', 'CCBot'))
    (ROOT / 'robots.txt').write_text('User-agent: *\nAllow: /\nDisallow: /src/\nDisallow: /tools/\n\n' + entreno +
                                     f'Sitemap: {BASE}/sitemap.xml\nSitemap: {BASE}/sitemap-imagenes.xml\n', encoding='utf-8')


def llms():
    """llms.txt (llmstxt.org): resumen en texto plano para asistentes de IA, sacado de los title/description
    ya publicados de cada página, para que lo que digan las IA coincida con la web. Sin precios."""
    import html as H
    def meta(p):
        h = SALIDA[p]
        t = re.search(r'<title>(.*?)</title>', h, re.S).group(1)
        d = re.search(r'<meta name="description" content="(.*?)"', h, re.S).group(1)
        return H.unescape(t).replace(' · Undrlighted', ''), H.unescape(d)
    grupos = [('Tipos de sesión', ['/es/book-retrato/', '/es/parejas/', '/es/familia/', '/es/embarazo/', '/es/naturaleza/',
                                   '/es/deporte/', '/es/marcas/', '/es/eventos/']),
              ('Cómo trabajo', ['/es/sobre-mi/', '/es/preguntas-frecuentes/', '/es/sesion-de-fotos-gipuzkoa/', '/es/contacto/']),
              ('Otros idiomas', ['/', '/en/'])]
    _, desc = meta('/es/')
    out = ['# Undrlighted · Adur Juaristi, fotógrafo en Eibar', '',
           f'> {desc}', '',
           'Undrlighted es el nombre profesional de Adur Juaristi, fotógrafo en Eibar (Gipuzkoa). '
           'Hace sesiones en Gipuzkoa, Bizkaia y el resto de Euskal Herria, con flash o con luz natural, '
           'en estudio, en la calle o en la naturaleza. Atiende en euskera, castellano e inglés. '
           'Contacto: undrlighted@gmail.com o Instagram @undrlighted. La web no publica precios: se piden por correo.', '']
    for titulo, ps in grupos:
        out.append(f'## {titulo}')
        out.append('')
        for q in ps:
            t, d = meta(q)
            out.append(f'- [{t}]({BASE}{q}): {d}')
        out.append('')
    out += ['## Optional', '', f'- [Aviso legal]({BASE}/es/aviso-legal/)', f'- [Privacidad]({BASE}/es/privacidad/)', '']
    (ROOT / 'llms.txt').write_text('\n'.join(out), encoding='utf-8')


def carpetas_punto():
    """Con .nojekyll, Pages sirve también las carpetas que empiezan por punto: ninguna puede publicarse, salvo .git.
    Falla si alguna está en el repo o no está en .gitignore (las ignoradas no se suben, así que no se publican)."""
    import subprocess
    malas = []
    for d in sorted(ROOT.iterdir()):
        if not d.is_dir() or not d.name.startswith('.') or d.name == '.git': continue
        enrepo = subprocess.run(['git', '-C', str(ROOT), 'ls-files', '--', d.name], capture_output=True, text=True).stdout.strip()
        ignorada = subprocess.run(['git', '-C', str(ROOT), 'check-ignore', '-q', d.name + '/']).returncode == 0
        if enrepo or not ignorada: malas.append(d.name)
    if malas: raise SystemExit(f'GUARDIA: carpetas con punto que se publicarían: {malas} (sácalas del repo y añádelas a .gitignore)')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--fotos', metavar='DIR', help='regenera img/r/ desde las exportaciones fNNN.jpg de DIR')
    ap.add_argument('--solo', nargs='+', metavar='NOMBRE', help='con --fotos, solo estas fotos (las que salen de /img/ no necesitan DIR: --fotos -)')
    a = ap.parse_args()
    assert not list((ROOT / 'img').glob('**/bodas-*')), 'borra img/bodas-*'
    if a.fotos: genera_fotos(a.fotos, a.solo)
    for L in ('eu', 'es', 'en'): portada(L)
    for k in ORDEN:
        for L in ('es', 'eu'): linea(k, L)
    for L in ('es', 'eu'):
        guia(L); sobre_mi(L); contacto(L); preguntas(L); legal('aviso', L); legal('privacidad', L)
    legal_en()
    carpetas_punto()
    faltan = [p for p in VIEJAS if p not in SALIDA]
    assert not faltan, f'faltan URL antiguas: {faltan}'
    for p, h in SALIDA.items():
        guardia(p, h)
        f = ROOT / p.lstrip('/') / 'index.html'
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(h, encoding='utf-8')
    sitemaps()
    llms()
    print(f'{len(SALIDA)} páginas, {sum(len(v[1]) for v in REG.values())} fotos declaradas, guardia OK')


if __name__ == '__main__':
    main()
