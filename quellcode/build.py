# Design & Code: Sam Asuncion, 2026
# © 2026 Sam Asuncion. Entwurf aus Eigeninitiative, nicht im Auftrag erstellt.
# Version 1.0, Stand 30.11.2026
import base64, re, pathlib

# Kontaktdaten fuer Kontakt, Impressum und Datenschutz
KONTAKT={'EMAIL':'hallo@senlermedia.com','TEL':'+41 79 712 08 16','PLZ':'8004','UID':'CHE-437.886.990','HOSTER':'Netlify (Netlify, Inc., San Francisco, USA)'}
for k,val in KONTAKT.items():
    if not val: print('WARNUNG: Kontaktdaten unvollstaendig:',k)
here=pathlib.Path(__file__).parent
logos=[("Hilti","hilti",26),("Swissmilk","swissmilk",30),("PostFinance","postfinance",30),("Helvetia","helvetia",30),("SRG SSR","srgssr",40),("Eurovision Song Contest","esc",46),("Bell","bell",46),("MAZ","maz",34),("OdA Gesundheit Zürich","oda",36),("Implenia","implenia",30),("EPI Suisse","episuisse",38),("Smile","smile",28),("Somaho","somaho",20)]
items=[]
for name,f,h in logos:
    s=(here/'logos'/f'{f}.svg').read_text()
    vb=re.search(r'viewBox="([^"]+)"',s).group(1).split()
    ar=f"{float(vb[2]):.1f}/{float(vb[3]):.1f}"
    b=base64.b64encode(s.encode()).decode()
    items.append((name,f'style="--src:url(data:image/svg+xml;base64,{b});--ar:{ar};--h:{h}px"'))
styles={f:st for (n,st),(_,f,_h) in zip(items,logos)}
cases=[("hilti","Hilti","tiktok","TikTok","#1F2421","#FAF6EC","#EC4A99",128,"#EC4A99"),("swissmilk","Swissmilk","tiktok","TikTok","#C9BFA8","#1F2421","#FAF6EC",342,"#E6187D"),("helvetia","Helvetia","instagram","Instagram","#8F9391","#1F2421","#FAF6EC",87,"#FAF6EC"),("esc","SRG SSR · Eurovision","instagram","Instagram","#1F2421","#FAF6EC","#E6187D",512,"#EC4A99"),("bell","Bell","tiktok","TikTok","#D7D8D7","#1F2421","#FAF6EC",96,"#E6187D"),("postfinance","PostFinance","instagram","Instagram","#4C504E","#FAF6EC","#C9BFA8",64,"#FAF6EC"),("oda","OdA Gesundheit Zürich","tiktok","TikTok","#E6187D","#FAF6EC","#FAF6EC",213,"#FAF6EC"),("maz","MAZ","linkedin","LinkedIn","#1F2421","#EC4A99","#EC4A99",41,"#FAF6EC")]
cards=[]
for k,n,pl,pll,bg,fg,glow,lk,hrt in cases:
    st=styles[k].replace('style="','style="--cbg:%s;--cfg:%s;--cglow:%s;'%(bg,fg,glow),1)
    lst=styles[k].replace('style="','style="',1)
    cards.append(f'<article class="case" data-p="{pl}" tabindex="0" aria-label="Case {n}, Platzhalter" style="--cbg:{bg};--cfg:{fg};--cglow:{glow};--chrt:{hrt}"><div class="bars"><i></i><i></i><i></i></div><span class="logo" aria-hidden="true" {lst}></span><span class="heart" aria-hidden="true">♥</span><div class="case-meta"><span class="plat">{pll} · {n}</span><b>Case-Titel folgt</b><span class="views">Views folgen</span></div><span class="likes"><b>{lk}</b></span></article>')
CASES="\n".join(cards)
a="\n".join(f'<span class="logo" role="img" aria-label="{n}" {st}></span>' for n,st in items)
d="\n".join(f'<span class="logo" aria-hidden="true" {st}></span>' for n,st in items)
senler="data:image/png;base64,"+base64.b64encode((here/'senler-logo.png').read_bytes()).decode()
t=(here/'template.html').read_text().replace('{{VIEWS}}',(here/'views.html').read_text()).replace('{{PAGES_CSS}}',(here/'pages.css').read_text()).replace('{{PAGES_JS}}',(here/'pages.js').read_text()).replace('{{LOGOS}}',a).replace('{{LOGOS_DUP}}',d).replace('{{CASES}}',CASES).replace('{{SENLER}}',senler).replace('{{METIN}}','data:image/jpeg;base64,'+base64.b64encode((here/'metin.jpg').read_bytes()).decode())
for k,val in KONTAKT.items(): t=t.replace('{{'+k+'}}',val or '['+k+' fehlt]')
t=t.replace('{{TEL_LINK}}',re.sub(r'[^0-9+]','',KONTAKT['TEL']))
# Fuer die fertige Seite: Google Fonts durch lokale Schriften ersetzen, HTML-Geruest ergaenzen
t=re.sub(r'<link rel="preconnect"[^>]*>\n?','',t)
t=re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>','<link rel="stylesheet" href="fonts/fonts.css">',t)
t=t.replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')
# Standard ist dunkel; eine gespeicherte Wahl wird vor dem ersten Zeichnen gesetzt, damit nichts flackert
THEME_SCRIPT='<script>try{var s=localStorage.getItem("senler-theme");if(s)document.documentElement.setAttribute("data-theme",s)}catch(e){}</script>\n'
# Favicon: S-Bildmarke, passt sich dem hellen oder dunklen Browser an (favicon.svg); PNG fuer aeltere Browser und Apple-Geraete
ICONS='<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
t='<!doctype html>\n<html lang="de" data-theme="dark">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'+ICONS+THEME_SCRIPT+t.rstrip()+'\n</html>\n'
out=here.parent/'website'/'index.html'; out.write_text(t)
import shutil
for f in (here/'icons').iterdir(): shutil.copyfile(f, here.parent/'website'/f.name)
print('geschrieben:',out,len(t),'Zeichen')
