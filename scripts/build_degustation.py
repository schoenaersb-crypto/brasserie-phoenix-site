# Génère docs/{fr,es,en,nl}/degustation.html à partir de data/menu-degustation.json (page de campagne, aperçu WhatsApp)
import json, html, os
D = 'docs/'; d = json.load(open(D + 'data/menu-degustation.json'))
BASE = 'https://schoenaersb-crypto.github.io/brasserie-phoenix-site/'
e = html.escape
T = {
 'fr': ('Un menu unique en 5 temps, face à la mer', 'Réserver sur WhatsApp', 'Bonjour, je souhaite réserver le Menu Dégustation pour', 'Ouvert du jeudi au mardi, midi et soir · fermé le mercredi', 'Voir le site'),
 'es': ('Un menú único en 5 tiempos, frente al mar', 'Reservar por WhatsApp', 'Hola, quisiera reservar el Menú Degustación para', 'Abierto de jueves a martes, mediodía y noche · cerrado los miércoles', 'Ver la web'),
 'en': ('A unique 5-course menu, facing the sea', 'Book on WhatsApp', 'Hello, I would like to book the Tasting Menu for', 'Open Thursday to Tuesday, lunch and dinner · closed on Wednesdays', 'Visit the website'),
 'nl': ('Een uniek menu in 5 gangen, met zicht op zee', 'Reserveren via WhatsApp', 'Hallo, ik wil graag het Degustatiemenu reserveren voor', 'Open van donderdag tot dinsdag, middag en avond · woensdag gesloten', 'Naar de website')}
PH = ['assets/img/ambiance/terrasse-coucher-soleil-mer.jpg', 'assets/img/galerie/03-tartare.jpeg', 'assets/img/galerie/04-carpaccio-gambas.jpeg', 'assets/img/galerie/11-saumon.jpg']
for lg, (acc, book, wa, hours, site) in T.items():
    courses = ''.join(f'<li><span class="n">{t["num"]}</span><div><small>{e(t["label"][lg])}</small><b>{e(t["nom"][lg])}</b><p>{e(t["desc"][lg])}</p></div></li>' for t in d['temps'])
    title = f'{d["titre"][lg]} {d["prix"][lg]} · Brasserie Phoenix Torrevieja'
    wal = 'https://wa.me/34744622975?text=' + __import__('urllib.parse').parse.quote(wa + ' ')
    page = f'''<!DOCTYPE html><html lang="{lg}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(acc)} — {e(d['sous_titre'][lg])}, {e(d['prix'][lg])}.">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(acc)} — {e(d['prix'][lg])}">
<meta property="og:image" content="{BASE}{PH[0]}"><meta property="og:url" content="{BASE}{lg}/degustation.html"><meta property="og:type" content="website">
<link rel="canonical" href="{BASE}{lg}/degustation.html">
<style>body{{margin:0;font-family:Georgia,serif;background:#F6F0E4;color:#16364A}}.h{{background:linear-gradient(#16364A99,#16364Acc),url(../{PH[0]}) center/cover;color:#F6F0E4;text-align:center;padding:48px 20px 40px}}
.h img{{height:84px}}.h h1{{font-size:30px;margin:10px 0 4px}}.h .p{{font-size:40px;color:#D4A843;font-weight:bold}}.h p{{margin:6px 0;font-family:Arial,sans-serif}}
main{{max-width:620px;margin:auto;padding:24px 18px}}ul{{list-style:none;padding:0}}li{{display:flex;gap:14px;padding:14px 0;border-bottom:1px solid #d9cdb4}}
.n{{min-width:38px;height:38px;border-radius:50%;background:#16364A;color:#D4A843;display:flex;align-items:center;justify-content:center;font-weight:bold}}
li small{{font-family:Arial,sans-serif;color:#B98D55;text-transform:uppercase;font-size:11px;letter-spacing:1px}}li b{{display:block;font-size:19px}}li p{{margin:2px 0 0;font-family:Arial,sans-serif;font-size:14px;color:#5b6b75}}
.note{{font-family:Arial,sans-serif;font-size:13px;color:#5b6b75;text-align:center}}.g{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px;margin:20px 0}}.g img{{width:100%;aspect-ratio:1;object-fit:cover;border-radius:6px}}
.b{{display:block;text-align:center;background:#25D366;color:#fff;font-family:Arial,sans-serif;font-weight:bold;font-size:18px;padding:16px;border-radius:40px;text-decoration:none;margin:18px 0}}
footer{{text-align:center;font-family:Arial,sans-serif;font-size:13px;padding:10px 0 30px}}footer a{{color:#16364A}}</style></head><body>
<header class="h"><img src="../assets/img/phoenix-logo.png" alt="Brasserie Phoenix"><h1>{e(d['titre'][lg])}</h1><div class="p">{e(d['prix'][lg])}</div><p>{e(acc)}</p><p>{e(d['sous_titre'][lg])}</p></header>
<main><ul>{courses}</ul><p class="note">{e(d['prix_note'][lg])}</p>
<div class="g">{''.join(f'<img src="../{p}" alt="Brasserie Phoenix Torrevieja" loading="lazy">' for p in PH[1:])}</div>
<a class="b" href="{wal}">{e(book)} · +34 744 62 29 75</a></main>
<footer>Brasserie Phoenix · Av. Desiderio Rodríguez 37, 03185 Torrevieja<br>{e(hours)}<br><a href="{BASE}{lg}/">{e(site)}</a></footer></body></html>'''
    open(f'{D}{lg}/degustation.html', 'w').write(page)
print('ok')
