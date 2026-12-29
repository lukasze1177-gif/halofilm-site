import re, os

CSS = '''<style id="hf-premium">/* HaloFilm: nieruchomosci na pierwszym planie, dopracowanie premium */
html{scroll-behavior:smooth}body{text-rendering:optimizeLegibility;-webkit-font-smoothing:antialiased}
h1,h2,h3{text-wrap:balance;letter-spacing:-.02em}p{text-wrap:pretty}
.ramka video,.nier-demo video,.hf-spacer-film{object-fit:cover!important;width:100%;height:100%;display:block;background:#14160f}
.ramka,.nier-demo{overflow:hidden}
:focus-visible{outline:3px solid #c8f169;outline-offset:3px;border-radius:6px}
.hf-spacer{padding:clamp(64px,9vw,128px) clamp(20px,5vw,72px);background:#101208;color:#f4f5ee}
.hf-spacer-wew{max-width:1240px;margin:0 auto;display:grid;grid-template-columns:1.05fr .95fr;gap:clamp(28px,5vw,72px);align-items:center}
.hf-eyebrow{color:#c8f169;font-weight:700;letter-spacing:.14em;text-transform:uppercase;font-size:.8rem;margin:0 0 18px}
.hf-spacer h2{font-size:clamp(2.2rem,5vw,4.4rem);line-height:1.02;margin:0 0 20px;font-weight:750}
.hf-spacer h2 em{font-style:normal;color:#c8f169}
.hf-spacer p.hf-lead{font-size:clamp(1.05rem,1.6vw,1.25rem);line-height:1.65;color:#d8dbc9;max-width:34em;margin:0 0 28px}
.hf-punkty{list-style:none;padding:0;margin:0 0 34px;display:grid;gap:12px;color:#eef0e2;font-size:1.02rem}
.hf-punkty li{padding-left:28px;position:relative}.hf-punkty li::before{content:"✓";position:absolute;left:0;color:#c8f169;font-weight:800}
.hf-cta{display:inline-block;background:#c8f169;color:#101208;font-weight:800;padding:16px 28px;border-radius:999px;text-decoration:none;letter-spacing:.02em}
.hf-cta:hover{background:#dcff8f}
.hf-ramka{border-radius:28px;overflow:hidden;aspect-ratio:9/13;max-height:720px;justify-self:center;width:min(100%,460px);box-shadow:0 32px 80px rgba(0,0,0,.45);background:#14160f}
.hf-podpis{font-size:.9rem;color:#aeb39b;margin-top:14px;text-align:center}
@media(max-width:820px){.hf-spacer-wew{grid-template-columns:1fr}.hf-ramka{aspect-ratio:9/12;width:min(100%,420px)}}
@media(max-width:640px){h1{font-size:clamp(2.5rem,12.5vw,3.6rem)!important;line-height:1.03!important}h2{font-size:clamp(2rem,10vw,2.9rem);line-height:1.06}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
</style>'''

JS = '''<script id="hf-filmy">/* Filmy tylko w okienkach: pauza poza ekranem, bez fullscreen/modal */
(function(){var vids=[].slice.call(document.querySelectorAll('video'));
vids.forEach(function(v){v.playsInline=true;v.setAttribute('playsinline','');v.disablePictureInPicture=true;v.removeAttribute('controls');});
if(!('IntersectionObserver' in window))return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;
if(e.isIntersecting&&e.intersectionRatio>=0.2){if(v.muted||v.hasAttribute('autoplay')){var p=v.play();if(p&&p.catch)p.catch(function(){});}}
else if(!v.paused){v.pause();}});},{threshold:[0,0.2,0.5]});
vids.forEach(function(v){io.observe(v);});})();
</script>'''

def sekcje(html):
    out=[]; pos=0
    while True:
        m=re.search(r'<section\b[^>]*>', html[pos:])
        if not m: break
        start=pos+m.start(); tag=m.group(0); depth=0; end=None
        for mm in re.finditer(r'</?section\b[^>]*>', html[start:]):
            if mm.group(0).startswith('</'):
                depth-=1
                if depth==0:
                    end=start+mm.end(); break
            else:
                depth+=1
        if end is None: break
        idm=re.search(r'id="([^"]+)"', tag)
        out.append([idm.group(1) if idm else '', html[start:end], start, end])
        pos=end
    return out

def przestaw(html, kolejnosc, nowa=None):
    secs=sekcje(html); ids=[s[0] for s in secs]
    print('sekcje przed:', ids)
    mapa={s[0]:s[1] for s in secs}
    if nowa: mapa[nowa[0]]=nowa[1]
    bloki=[]
    for k in kolejnosc:
        if k in mapa: bloki.append(mapa.pop(k))
    for k in ids:
        if k in mapa: bloki.append(mapa.pop(k))
    return html[:secs[0][2]] + '\n'.join(bloki) + html[secs[-1][3]:]

def karta_na_poczatek(html, znacznik):
    wzor=r'<article class="karta[^"]*"[^>]*>.*?</article>'
    karty=list(re.finditer(wzor, html, re.S))
    if not karty:
        wzor=r'<a class="karta[^"]*"[^>]*>.*?</a>'
        karty=list(re.finditer(wzor, html, re.S))
    print('kart:', len(karty))
    cel=[k for k in karty if znacznik in k.group(0)]
    if not cel or karty[0].start()==cel[0].start(): return html
    blok=cel[0].group(0)
    html=html[:cel[0].start()]+html[cel[0].end():]
    karty2=list(re.finditer(wzor, html, re.S))
    return html[:karty2[0].start()]+blok+'\n'+html[karty2[0].start():]

def menu(html, pozycje):
    m=re.search(r'<nav\b[^>]*>.*?</nav>', html, re.S)
    if not m: print('BRAK nav'); return html
    nav=m.group(0)
    def kotwice_menu(n):
        return [k for k in re.finditer(r'<a\b([^>]*)>(.*?)</a>', n, re.S) if re.search(r'href="#', k.group(1))]
    menu_k=kotwice_menu(nav)
    print('pozycji menu:', len(menu_k))
    if len(menu_k)<len(pozycje):
        wzor=menu_k[-1].group(0)
        nav=nav[:menu_k[-1].end()]+wzor*(len(pozycje)-len(menu_k))+nav[menu_k[-1].end():]
        menu_k=kotwice_menu(nav)
    for k,(href,tekst) in reversed(list(zip(menu_k, pozycje))):
        attrs=re.sub(r'href="[^"]*"', 'href="'+href+'"', k.group(1))
        nav=nav[:k.start()]+'<a'+attrs+'>'+tekst+'</a>'+nav[k.end():]
    return html[:m.start()]+nav+html[m.end():]

def hero(html, eyebrow, h1, lead):
    secs=sekcje(html); h=[s for s in secs if s[0]=='hero']
    if not h: print('BRAK hero'); return html
    blok=h[0][1]; nowy=blok
    nowy=re.sub(r'(<p class="[^"]*(?:eyebrow|nadtytul|kicker)[^"]*">).*?(</p>)', lambda m: m.group(1)+eyebrow+m.group(2), nowy, count=1, flags=re.S)
    nowy=re.sub(r'(<h1\b[^>]*>).*?(</h1>)', lambda m: m.group(1)+h1+m.group(2), nowy, count=1, flags=re.S)
    nowy=re.sub(r'(</h1>\s*<p\b[^>]*>).*?(</p>)', lambda m: m.group(1)+lead+m.group(2), nowy, count=1, flags=re.S)
    print('hero zmienione:', nowy!=blok)
    return html.replace(blok, nowy, 1)

def naglowek_sekcji(html, sid, nowy_h2=None, nowy_lead=None):
    secs=sekcje(html); s=[x for x in secs if x[0]==sid]
    if not s: return html
    blok=s[0][1]; nowy=blok
    if nowy_h2:
        nowy=re.sub(r'(<h2\b[^>]*>).*?(</h2>)', lambda m: m.group(1)+nowy_h2+m.group(2), nowy, count=1, flags=re.S)
    if nowy_lead:
        nowy=re.sub(r'(</h2>\s*<p\b[^>]*>).*?(</p>)', lambda m: m.group(1)+nowy_lead+m.group(2), nowy, count=1, flags=re.S)
    return html.replace(blok, nowy, 1)

def alt_i_preload(html):
    def img(m):
        tag=m.group(0)
        if 'alt=' in tag: return tag
        src=re.search(r'src="([^"]+)"', tag)
        nazwa=os.path.basename(src.group(1)).rsplit('.',1)[0].replace('-',' ').replace('_',' ') if src else 'HaloFilm'
        return tag[:-1]+' alt="HaloFilm — '+nazwa+'" loading="lazy" decoding="async">'
    html=re.sub(r'<img\b[^>]*>', img, html)
    def vid(m):
        tag=m.group(0)
        if 'preload=' not in tag: tag=tag[:-1]+' preload="metadata">'
        return tag
    return re.sub(r'<video\b[^>]*>', vid, html)

def finalizuj(html):
    if 'hf-premium' not in html:
        html=html.replace('</head>', CSS+'\n</head>', 1)
    if 'hf-filmy' not in html:
        html=html.replace('</body>', JS+'\n</body>', 1)
    return alt_i_preload(html)

SPACER_PL='''<section class="hf-spacer" id="spacer-3d" aria-label="Demo spaceru 3D po nieruchomości">
<div class="hf-spacer-wew"><div>
<p class="hf-eyebrow">Demo · Spacer 3D</p>
<h2>Przejdź przez mieszkanie, <em>zanim zadzwonisz.</em></h2>
<p class="hf-lead">Ciągły przelot przez całe wnętrze ze zdjęć oferty — bez ekipy, bez umawiania wizyty. Kupujący widzi układ, światło i proporcje, a Ty dostajesz zapytania od osób, które naprawdę chcą obejrzeć lokal.</p>
<ul class="hf-punkty"><li>Jeden płynny ruch kamery, bez cięć</li><li>Format pod portal, Instagram, Facebook i TikTok</li><li>W pakiecie Max za 349 zł — ze stagingiem AI i filmem</li></ul>
<a class="hf-cta" href="#start">PRÓBKA 0 zł — chcę taki spacer</a>
</div><div><div class="hf-ramka"><video class="hf-spacer-film" src="/film/dom.mp4" poster="/film/plakat-dom.jpg" muted loop playsinline preload="metadata" aria-label="Demo spaceru 3D: płynny przelot przez wnętrze domu"></video></div>
<p class="hf-podpis">Demo HaloFilm wygenerowane przez AI ze zdjęć — gra tylko w tym okienku.</p></div></div>
</section>'''

SPACER_EN='''<section class="hf-spacer" id="spacer-3d" aria-label="3D walkthrough demo">
<div class="hf-spacer-wew"><div>
<p class="hf-eyebrow">Demo · 3D walkthrough</p>
<h2>Walk through the home <em>before you call.</em></h2>
<p class="hf-lead">One continuous fly-through built from listing photos — no crew, no scheduling a visit. Buyers see the layout, light and proportions, and you get enquiries from people who genuinely want a viewing.</p>
<ul class="hf-punkty"><li>One smooth camera move, no cuts</li><li>Formats for portals, Instagram, Facebook and TikTok</li><li>AI staging and a listing film in the same package</li></ul>
<a class="hf-cta" href="#start">SAMPLE — free, I want this walkthrough</a>
</div><div><div class="hf-ramka"><video class="hf-spacer-film" src="/film/dom.mp4" poster="/film/plakat-dom.jpg" muted loop playsinline preload="metadata" aria-label="3D walkthrough demo: a smooth fly-through of a home interior"></video></div>
<p class="hf-podpis">HaloFilm demo generated by AI from photos — plays only inside this frame.</p></div></div>
</section>'''

def pl():
    p='index.html'; html=open(p,encoding='utf-8').read()
    zamiany=[
      ('Filmy reklamowe na social media dla małych firm | HaloFilm','Filmy i spacery 3D dla nieruchomości | HaloFilm'),
      ('Krótkie filmy reklamowe na Instagram, Facebook i TikTok dla małych firm. Pierwsza próbka za 0 zł, pakiety 449, 699 i 949 zł miesięcznie. 100% online.',
       'Filmy nieruchomości dla maklerów, biur i deweloperów: home staging AI, spacer 3D i rolki sprzedażowe od 99 zł. Pierwsza PRÓBKA 0 zł. Do tego filmy dla firm budowlanych i marek oraz Meta Ads.'),
      ('Filmy reklamowe i strony 3D dla małych firm.','Filmy nieruchomości, spacery 3D i filmy reklamowe dla firm.'),
      ('Darmowa próbka','PRÓBKA 0 zł'),
      ('Zacznij od próbki za 0zł','PRÓBKA 0 zł — zacznij tutaj'),
      ('Zacznij od próbki za 0 zł','PRÓBKA 0 zł — zacznij tutaj'),
    ]
    for a,b in zamiany:
        print('PL zamiana', html.count(a), a[:50]); html=html.replace(a,b)
    html=hero(html,'Nieruchomości · maklerzy · biura · deweloperzy',
      'Nieruchomość, którą <span class="akcent">widać</span>, sprzedaje się szybciej.',
      'Ze zdjęć oferty robimy film nieruchomości, home staging AI i spacer 3D — gotowe na portal, Instagram, Facebook i TikTok. Pakiety od 99 zł, pierwsza PRÓBKA za 0 zł.')
    html=html.replace('Zobacz pakiety','Ceny nieruchomości: 99 / 199 / 349 zł',1)
    html=html.replace('Dla nieruchomości: pakiety od 99 zł','Zobacz demo spaceru 3D',1)
    html=karta_na_poczatek(html,'wnetrze')
    html=naglowek_sekcji(html,'galeria',
      'Filmy reklamowe dla firm budowlanych i marek z ambicją',
      'Po nieruchomościach: rolki dla budowlanki, restauracji, salonów i sklepów. Każdy film gra w swoim okienku — przykłady HaloFilm, nie realizacje klientów.')
    html=menu(html,[('#nieruchomosci','Nieruchomości'),('#spacer-3d','Spacer 3D'),('#filmy','Filmy'),('#pakiety','Pakiety'),('#meta','Meta Ads'),('#strony-3d','Strony 3D'),('#pytania','Pytania')])
    html=przestaw(html,['hero','nieruchomosci','spacer-3d','galeria','porownanie','kroki','pakiety','meta','pokaz','faq','start','czat'],('spacer-3d',SPACER_PL))
    html=finalizuj(html)
    open(p,'w',encoding='utf-8').write(html); print('PL zapisane', len(html))

def en():
    p='en/index.html'; html=open(p,encoding='utf-8').read()
    html=re.sub(r'<title>.*?</title>','<title>Real estate films &amp; 3D walkthroughs | HaloFilm</title>',html,count=1,flags=re.S)
    opis='Real estate films for agents, brokerages and developers: AI home staging, 3D walkthroughs and listing reels. First SAMPLE free. Film packages $129/$199/$269 or €119/€189/€259, Meta Ads as an add-on.'
    html=re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1)+opis+m.group(2), html, count=1)
    html=re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1)+'Real estate films &amp; 3D walkthroughs | HaloFilm'+m.group(2), html, count=1)
    html=re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1)+opis+m.group(2), html, count=1)
    for a,b in [('Free sample','SAMPLE — free'),('Start with a free sample','SAMPLE — start free'),('Get a free sample','SAMPLE — free')]:
        print('EN zamiana', html.count(a), a); html=html.replace(a,b)
    html=hero(html,'Real estate · agents · brokerages · developers',
      'A home people can <span class="akcent">see</span> sells faster.',
      'From listing photos we make a property film, AI home staging and a 3D walkthrough — ready for portals, Instagram, Facebook and TikTok. First SAMPLE is free.')
    html=karta_na_poczatek(html,'wnetrze')
    html=naglowek_sekcji(html,'galeria',
      'Ad films for construction companies and ambitious brands',
      'After real estate: reels for builders, restaurants, salons and shops. Every film plays inside its own frame — HaloFilm examples, not client work.')
    html=menu(html,[('#nieruchomosci','Real Estate'),('#spacer-3d','3D Walkthrough'),('#filmy','Films'),('#pakiety','Packages'),('#meta','Meta Ads'),('#strony-3d','3D Websites'),('#faq','FAQ')])
    html=przestaw(html,['hero','nieruchomosci','spacer-3d','galeria','porownanie','kroki','pakiety','meta','pokaz','faq','start','czat'],('spacer-3d',SPACER_EN))
    html=finalizuj(html)
    open(p,'w',encoding='utf-8').write(html); print('EN zapisane', len(html))

pl(); en()
for f in ['tools/przebudowa.py','.github/workflows/przebudowa.yml']:
    if os.path.exists(f): os.remove(f)
print('OK')
