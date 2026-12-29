import re, os

DODATEK_CSS = '''<style id="hf-plynnosc">/* Plynny scroll: tylko transform/opacity, bez ciezkich efektow na mobile */
html{scroll-padding-top:96px}section[id]{scroll-margin-top:84px}
img,video{max-width:100%}
.hf-domy{margin:28px 0 8px;padding:clamp(22px,4vw,40px);border-radius:28px;background:#101208;color:#f4f5ee;display:grid;grid-template-columns:1.2fr .8fr;gap:24px;align-items:center;box-shadow:0 24px 60px rgba(16,18,8,.18)}
.hf-domy .hf-eyebrow{margin-bottom:10px}.hf-domy h3{font-size:clamp(1.9rem,4vw,3.2rem);line-height:1.04;margin:0 0 12px}
.hf-domy h3 em{font-style:normal;color:#c8f169}.hf-domy p{color:#d8dbc9;line-height:1.65;margin:0;max-width:36em}
.hf-domy a.hf-cta{justify-self:end;text-align:center}
@media(max-width:820px){.hf-domy{grid-template-columns:1fr}.hf-domy a.hf-cta{justify-self:start}}
@media(max-width:820px) and (hover:none){[class*="szklo"],[class*="glass"],[class*="blur"]{backdrop-filter:none!important;-webkit-backdrop-filter:none!important}}
</style>'''

def sekcja(html, sid):
    m=re.search(r'<section\b[^>]*id="'+sid+r'"[^>]*>', html)
    if not m: return None
    depth=0
    for mm in re.finditer(r'</?section\b[^>]*>', html[m.start():]):
        depth += -1 if mm.group(0).startswith('</') else 1
        if depth==0:
            return (m.start(), m.start()+mm.end())
    return None

def domy_pierwsze(html, jezyk):
    if 'hf-domy' in html: return html
    s=sekcja(html,'pokaz')
    if not s: print('BRAK pokaz'); return html
    blok=html[s[0]:s[1]]
    if jezyk=='pl':
        karta='''<div class="hf-domy"><div><p class="hf-eyebrow">Demo 3D nr 1 · Nieruchomości</p><h3>Domy, które <em>obejrzysz w 3D.</em></h3><p>Zacznij od Domów: kopułowe domy Dziewanna i Wanda jako strona 3D, którą przewijasz jak film. Potem zobacz Sushi i Buty — wszystkie dema zostają, Domy są pierwsze.</p></div><a class="hf-cta" href="/strony-3d/domy/">Otwórz demo: Domy</a></div>'''
        blok=blok.replace('Przewiń przez dwa dema. Pozostałe zobaczysz na osobnej stronie.','Zacznij od Domów, potem przewiń Sushi i Buty. Pozostałe dema zobaczysz na osobnej stronie.')
    else:
        karta='''<div class="hf-domy"><div><p class="hf-eyebrow">3D demo No. 1 · Real estate</p><h3>Homes you can <em>explore in 3D.</em></h3><p>Start with Homes: the Dziewanna and Wanda dome houses as a 3D website you scroll like a film. Then see Sushi and Shoes — every demo stays, Homes come first.</p></div><a class="hf-cta" href="/strony-3d/domy/">Open demo: Homes</a></div>'''
    # wstaw karte tuz po pierwszym </h2> i nastepujacym akapicie, inaczej po naglowku sekcji
    m=re.search(r'</h2>(\s*<p\b[^>]*>.*?</p>)?', blok, re.S)
    if m:
        blok=blok[:m.end()]+karta+blok[m.end():]
    else:
        blok=blok.replace('>', '>'+karta, 1)
    return html[:s[0]]+blok+html[s[1]:]

def stopka_dema(html):
    # kolejnosc linkow dem w stopce: Domy/Homes, Sushi, Buty/Shoes, reszta bez zmian
    wzor=re.compile(r'<a\b([^>]*href="([^"]*)"[^>]*)>([^<]{1,40})</a>')
    kotwice=[k for k in wzor.finditer(html) if k.group(3).strip() in ('Sushi','Buty','Shoes','Domy','Homes','Zegarek','Watch') or 'strony-3d/domy' in k.group(2)]
    print('linki dem:', [(k.group(3).strip(), k.group(2)) for k in kotwice])
    # tylko ostatnia grupa (stopka): kotwice po ostatnim wystapieniu 'Dema 3D'/'3D demos'
    idx=max(html.rfind('Dema 3D'), html.rfind('3D demos'), html.rfind('Demos'))
    stopka=[k for k in kotwice if k.start()>idx] if idx>=0 else []
    if len(stopka)<2: return html
    dane=[(k.group(2), k.group(3)) for k in stopka]
    prio={'Domy':0,'Homes':0,'Sushi':1,'Buty':2,'Shoes':2,'Zegarek':3,'Watch':3}
    dane_sorted=sorted(dane, key=lambda d: prio.get(d[1].strip(), 9))
    for k,(href,tekst) in reversed(list(zip(stopka, dane_sorted))):
        attrs=re.sub(r'href="[^"]*"', 'href="'+href+'"', k.group(1))
        html=html[:k.start()]+'<a'+attrs+'>'+tekst+'</a>'+html[k.end():]
    return html

def plynnie(html):
    if 'hf-plynnosc' not in html:
        html=html.replace('</head>', DODATEK_CSS+'\n</head>', 1)
    # dalsze filmy: preload=none (leniwe), pierwsze trzy zostaja metadata
    licznik=[0]
    def vid(m):
        tag=m.group(0); licznik[0]+=1
        if licznik[0]>3:
            tag=re.sub(r'preload="[^"]*"', 'preload="none"', tag)
            if 'preload=' not in tag: tag=tag[:-1]+' preload="none">'
        return tag
    html=re.sub(r'<video\b[^>]*>', vid, html)
    print('filmow:', licznik[0])
    return html

def przetworz(p, jezyk):
    html=open(p,encoding='utf-8').read()
    if jezyk=='pl':
        html=html.replace('Krótkie filmy reklamowe na Instagram, Facebook i TikTok dla małych firm. Pierwsza próbka za 0 zł, pakiety 449, 699 i 949 zł miesięcznie. 100% online.',
          'Filmy nieruchomości dla maklerów, biur i deweloperów: home staging AI, spacer 3D i rolki od 99 zł. Pierwsza PRÓBKA 0 zł, pakiety filmowe 449/699/949 zł.')
        html=html.replace('Krótkie filmy reklamowe na Instagram, Facebook i TikTok dla małych firm. Pierwszy robimy za 0 zł. Potem pakiety od 449 zł miesięcznie.',
          'Filmy nieruchomości, home staging AI i spacery 3D ze zdjęć oferty. Pierwsza PRÓBKA za 0 zł, pakiety nieruchomości od 99 zł.')
    html=domy_pierwsze(html, jezyk)
    html=stopka_dema(html)
    html=plynnie(html)
    open(p,'w',encoding='utf-8').write(html); print(p, len(html))

przetworz('index.html','pl')
przetworz('en/index.html','en')
for f in ['tools/przebudowa2.py','.github/workflows/przebudowa2.yml']:
    if os.path.exists(f): os.remove(f)
print('OK2')
