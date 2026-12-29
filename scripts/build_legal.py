#!/usr/bin/env python3
"""Génère docs/legal.html : aviso legal (LSSI art. 10), confidentialité (RGPD art. 13),
cookies (LSSI art. 22.2) et réservations/acomptes, en FR / ES / EN / NL.

Les informations que seul Bastien peut donner sont dans A_COMPLETER : tant qu'une valeur
vaut None, la page affiche « à compléter » en orange. Ne rien inventer.
Lancer : python3 -I scripts/build_legal.py
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAJ = '29/12/2026'

A_COMPLETER = {
    'nif': 'B70762422',            # NIF de Brasserie Phoenix S.L. (B-xxxxxxxx)
    'registre': None,       # Registro Mercantil de Alicante : tomo, folio, hoja
    'conservation_resa': {'fr': "1 an après votre dernière réservation ou visite", 'es': '1 año desde su última reserva o visita', 'en': '1 year after your last booking or visit', 'nl': '1 jaar na uw laatste reservering of bezoek'},
    'conservation_club': {'fr': "tant que vous venez nous voir ; effacées après 1 an sans visite", 'es': 'mientras siga visitándonos; se borran tras 1 año sin visitas', 'en': 'as long as you keep visiting; deleted after 1 year without a visit', 'nl': 'zolang u ons bezoekt; gewist na 1 jaar zonder bezoek'},
    'acompte': {'fr': "Pour certaines soirées et menus spéciaux, un acompte est demandé à la réservation ; il est déduit de l'addition. En cas d'annulation ou d'absence, il n'est ni remboursable ni échangeable : la loi ne prévoit pas de droit de rétractation pour la restauration à date fixe (art. 103 l du TRLGDCU). Si c'est le restaurant qui annule, l'acompte est remboursé en totalité.", 'es': 'Para algunas veladas y menús especiales se pide una señal al reservar, que se descuenta de la cuenta. En caso de cancelación o de no presentarse, no es reembolsable ni canjeable: la ley no prevé derecho de desistimiento para servicios de restauración con fecha determinada (art. 103 l del TRLGDCU). Si es el restaurante quien cancela, se devuelve íntegramente.', 'en': 'For some special evenings and menus, a deposit is required when booking; it is deducted from the bill. If you cancel or do not come, it is neither refundable nor exchangeable: the law gives no right of withdrawal for restaurant services on a set date (Art. 103(l) TRLGDCU). If the restaurant cancels, the deposit is refunded in full.', 'nl': "Voor sommige speciale avonden en menu's vragen we bij reservering een voorschot, dat van de rekening wordt afgetrokken. Bij annulering of niet-verschijnen wordt het niet terugbetaald of omgeruild: de wet voorziet geen herroepingsrecht voor restaurantdiensten op een vaste datum (art. 103 l TRLGDCU). Annuleert het restaurant, dan wordt het voorschot volledig terugbetaald."},
}

ADRESSE = 'Av. Desiderio Rodríguez, 37, local 10, 03185 Torrevieja (Alicante), España'
EMAIL = 'brasseriephoenixrestaurant@gmail.com'
TEL = '+34 744 62 29 75'
MANQUE = {'fr': 'à compléter', 'es': 'pendiente', 'en': 'to be completed', 'nl': 'aan te vullen'}


def v(cle, lg):
    val = A_COMPLETER[cle]
    if val is None:
        return f'<span class="manque">[{MANQUE[lg]}]</span>'
    return html.escape(val if isinstance(val, str) else val[lg])


def textes(lg):
    nif, reg = v('nif', lg), v('registre', lg)
    cr, cc, ac = v('conservation_resa', lg), v('conservation_club', lg), v('acompte', lg)
    ad, em, tel = html.escape(ADRESSE), EMAIL, TEL
    mail = f'<a href="mailto:{em}">{em}</a>'
    return {
        'fr': f'''
<h1>Informations légales</h1><p class="maj">Mise à jour : {MAJ}</p>
<h2>1. Qui sommes-nous</h2>
<p>Ce site est publié par <strong>Brasserie Phoenix S.L.</strong>, NIF {nif}, {ad}. Inscrite au Registro Mercantil de Alicante : {reg}. Contact : {mail} · {tel}.</p>
<h2>2. Vos données personnelles</h2>
<p><strong>Responsable :</strong> Brasserie Phoenix S.L. (coordonnées ci-dessus).</p>
<p><strong>Réservation.</strong> Le formulaire ne stocke rien sur notre site : il prépare un message que <em>vous</em> envoyez par WhatsApp ou par e-mail. Nous recevons alors votre nom, votre téléphone, la date, l'heure, le nombre de personnes et, si vous le cochez, votre code Club. Ces données servent uniquement à gérer votre réservation (base : mesures précontractuelles, art. 6.1.b RGPD). Conservation : {cr}.</p>
<p><strong>Club Phoenix.</strong> Si vous devenez membre, nous gardons votre prénom, votre e-mail, votre code et vos points pour faire fonctionner la carte de fidélité (base : votre adhésion, art. 6.1.b RGPD). Conservation : {cc}.</p>
<p><strong>Compteur de visites.</strong> Nous comptons les visites de façon anonyme : page vue, site d'origine, langue et type d'appareil, sans cookie, sans adresse IP et sans rien enregistrer sur votre appareil (base : intérêt légitime, art. 6.1.f RGPD).</p>
<p><strong>Prestataires.</strong> Google (Gmail, Google Workspace) et, si vous choisissez WhatsApp, Meta. Ces sociétés peuvent traiter des données hors de l'Union européenne, dans le cadre du EU-US Data Privacy Framework. Nous ne vendons ni ne cédons vos données à personne.</p>
<p><strong>Vos droits.</strong> Accès, rectification, suppression, opposition, limitation et portabilité : écrivez à {mail}. Vous pouvez aussi saisir l'Agencia Española de Protección de Datos (<a href="https://www.aepd.es">www.aepd.es</a>).</p>
<h2>3. Cookies</h2>
<p>Ce site n'utilise <strong>aucun cookie</strong> et aucun outil publicitaire. Il garde seulement dans votre navigateur, à votre demande, la langue que vous avez choisie et, si vous vous connectez au Club, votre prénom et votre code. Ces éléments sont nécessaires au service que vous demandez et ne demandent pas de consentement (art. 22.2 LSSI). Les polices de caractères sont hébergées sur notre site.</p>
<h2>4. Réservations et acomptes</h2>
<p>{ac}</p>
<h2>5. Droit applicable</h2>
<p>Droit espagnol. En cas de litige, vous pouvez aussi utiliser la feuille de réclamation (hoja de reclamaciones) disponible au restaurant.</p>''',
        'es': f'''
<h1>Aviso legal y privacidad</h1><p class="maj">Actualización: {MAJ}</p>
<h2>1. Quiénes somos</h2>
<p>Este sitio web pertenece a <strong>Brasserie Phoenix S.L.</strong>, NIF {nif}, {ad}. Inscrita en el Registro Mercantil de Alicante: {reg}. Contacto: {mail} · {tel}.</p>
<h2>2. Sus datos personales</h2>
<p><strong>Responsable:</strong> Brasserie Phoenix S.L. (datos arriba).</p>
<p><strong>Reservas.</strong> El formulario no guarda nada en nuestra web: prepara un mensaje que <em>usted</em> envía por WhatsApp o por correo. Recibimos entonces su nombre, teléfono, fecha, hora, número de personas y, si lo marca, su código del Club. Solo los usamos para gestionar su reserva (base: medidas precontractuales, art. 6.1.b RGPD). Conservación: {cr}.</p>
<p><strong>Club Phoenix.</strong> Si se hace socio, guardamos su nombre, correo, código y puntos para gestionar la tarjeta de fidelidad (base: su adhesión, art. 6.1.b RGPD). Conservación: {cc}.</p>
<p><strong>Contador de visitas.</strong> Contamos las visitas de forma anónima: página vista, sitio de origen, idioma y tipo de dispositivo, sin cookies, sin dirección IP y sin guardar nada en su dispositivo (base: interés legítimo, art. 6.1.f RGPD).</p>
<p><strong>Proveedores.</strong> Google (Gmail, Google Workspace) y, si elige WhatsApp, Meta. Estas empresas pueden tratar datos fuera de la Unión Europea, en el marco del EU-US Data Privacy Framework. No vendemos ni cedemos sus datos a nadie.</p>
<p><strong>Sus derechos.</strong> Acceso, rectificación, supresión, oposición, limitación y portabilidad: escriba a {mail}. También puede reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es">www.aepd.es</a>).</p>
<h2>3. Cookies</h2>
<p>Este sitio <strong>no usa cookies</strong> ni herramientas publicitarias. Solo guarda en su navegador, a petición suya, el idioma elegido y, si entra en el Club, su nombre y su código. Son necesarios para el servicio que usted solicita y no requieren consentimiento (art. 22.2 LSSI). Las fuentes tipográficas están alojadas en nuestro sitio.</p>
<h2>4. Reservas y señales</h2>
<p>{ac}</p>
<h2>5. Legislación aplicable</h2>
<p>Legislación española. Hay hojas de reclamaciones a su disposición en el restaurante.</p>''',
        'en': f'''
<h1>Legal information</h1><p class="maj">Updated: {MAJ}</p>
<h2>1. Who we are</h2>
<p>This website is published by <strong>Brasserie Phoenix S.L.</strong>, tax ID (NIF) {nif}, {ad}. Registered at the Registro Mercantil de Alicante: {reg}. Contact: {mail} · {tel}.</p>
<h2>2. Your personal data</h2>
<p><strong>Controller:</strong> Brasserie Phoenix S.L. (details above).</p>
<p><strong>Bookings.</strong> The form stores nothing on our website: it prepares a message that <em>you</em> send by WhatsApp or email. We then receive your name, phone number, date, time, party size and, if you tick it, your Club code. We use them only to manage your booking (basis: pre-contractual steps, Art. 6(1)(b) GDPR). Kept for: {cr}.</p>
<p><strong>Club Phoenix.</strong> If you join, we keep your first name, email, code and points to run the loyalty card (basis: your membership, Art. 6(1)(b) GDPR). Kept for: {cc}.</p>
<p><strong>Visit counter.</strong> We count visits anonymously: page viewed, referring site, language and device type, with no cookies, no IP address and nothing stored on your device (basis: legitimate interest, Art. 6(1)(f) GDPR).</p>
<p><strong>Providers.</strong> Google (Gmail, Google Workspace) and, if you choose WhatsApp, Meta. These companies may process data outside the European Union under the EU-US Data Privacy Framework. We never sell or share your data.</p>
<p><strong>Your rights.</strong> Access, rectification, erasure, objection, restriction and portability: write to {mail}. You may also complain to the Spanish Data Protection Agency (<a href="https://www.aepd.es">www.aepd.es</a>).</p>
<h2>3. Cookies</h2>
<p>This website uses <strong>no cookies</strong> and no advertising tools. At your request, your browser only keeps the language you chose and, if you sign in to the Club, your first name and code. These are needed for the service you ask for and require no consent (Art. 22.2 LSSI). Fonts are hosted on our own website.</p>
<h2>4. Bookings and deposits</h2>
<p>{ac}</p>
<h2>5. Applicable law</h2>
<p>Spanish law. Official complaint forms (hojas de reclamaciones) are available at the restaurant.</p>''',
        'nl': f'''
<h1>Juridische informatie</h1><p class="maj">Bijgewerkt: {MAJ}</p>
<h2>1. Wie zijn wij</h2>
<p>Deze website wordt uitgegeven door <strong>Brasserie Phoenix S.L.</strong>, fiscaal nummer (NIF) {nif}, {ad}. Ingeschreven in het Registro Mercantil van Alicante: {reg}. Contact: {mail} · {tel}.</p>
<h2>2. Uw persoonsgegevens</h2>
<p><strong>Verwerkingsverantwoordelijke:</strong> Brasserie Phoenix S.L. (gegevens hierboven).</p>
<p><strong>Reserveringen.</strong> Het formulier bewaart niets op onze website: het maakt een bericht klaar dat <em>u</em> via WhatsApp of e-mail verstuurt. Wij ontvangen dan uw naam, telefoonnummer, datum, uur, aantal personen en, als u het aanvinkt, uw Clubcode. We gebruiken ze alleen voor uw reservering (grondslag: precontractuele maatregelen, art. 6.1.b AVG). Bewaartermijn: {cr}.</p>
<p><strong>Club Phoenix.</strong> Als u lid wordt, bewaren we uw voornaam, e-mail, code en punten voor de klantenkaart (grondslag: uw lidmaatschap, art. 6.1.b AVG). Bewaartermijn: {cc}.</p>
<p><strong>Bezoekersteller.</strong> We tellen bezoeken anoniem: bekeken pagina, herkomstsite, taal en type toestel, zonder cookies, zonder IP-adres en zonder iets op uw toestel op te slaan (grondslag: gerechtvaardigd belang, art. 6.1.f AVG).</p>
<p><strong>Dienstverleners.</strong> Google (Gmail, Google Workspace) en, als u WhatsApp kiest, Meta. Deze bedrijven kunnen gegevens buiten de Europese Unie verwerken, binnen het EU-US Data Privacy Framework. Wij verkopen of delen uw gegevens nooit.</p>
<p><strong>Uw rechten.</strong> Inzage, rectificatie, wissing, bezwaar, beperking en overdraagbaarheid: schrijf naar {mail}. U kunt ook klacht indienen bij de Spaanse privacytoezichthouder (<a href="https://www.aepd.es">www.aepd.es</a>).</p>
<h2>3. Cookies</h2>
<p>Deze website gebruikt <strong>geen cookies</strong> en geen advertentietools. Uw browser bewaart alleen, op uw verzoek, de gekozen taal en, als u inlogt bij de Club, uw voornaam en code. Die zijn nodig voor de dienst die u vraagt en vereisen geen toestemming (art. 22.2 LSSI). De lettertypes staan op onze eigen website.</p>
<h2>4. Reserveringen en voorschotten</h2>
<p>{ac}</p>
<h2>5. Toepasselijk recht</h2>
<p>Spaans recht. In het restaurant zijn officiële klachtenformulieren (hojas de reclamaciones) beschikbaar.</p>''',
    }[lg]


def page():
    secs = ''.join(f'<section lang="{lg}" id="{lg}">{textes(lg)}</section>' for lg in ('fr', 'es', 'en', 'nl'))
    return f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Informations légales · Aviso legal — Brasserie Phoenix</title>
<meta name="description" content="Aviso legal, privacidad y cookies de Brasserie Phoenix S.L., Torrevieja.">
<link rel="icon" href="assets/img/phoenix-logo.png"><link rel="stylesheet" href="assets/css/fonts.css">
<style>body{{margin:0;background:#F6F0E4;color:#16364A;font:16px/1.6 Jost,Arial,sans-serif}}main{{max-width:760px;margin:0 auto;padding:24px 20px 48px}}
h1,h2{{font-family:"Cormorant Garamond",Georgia,serif}}h1{{font-size:2.1rem;margin:.4em 0 0}}h2{{font-size:1.45rem;border-bottom:2px solid #D4A843;padding-bottom:3px;margin-top:1.6em}}
a{{color:#16364A}}a:focus-visible,button:focus-visible{{outline:3px solid #85592a;outline-offset:2px}}.maj{{color:#5b6b75;font-size:.9rem;margin:0}}
.manque{{background:#ffe2b8;color:#7a3e00;padding:0 4px;border-radius:3px;font-weight:600}}nav{{display:flex;gap:8px;flex-wrap:wrap;align-items:center}}
nav button{{font:inherit;background:#fff;border:1px solid #16364A;color:#16364A;border-radius:999px;padding:6px 14px;cursor:pointer}}nav button[aria-pressed=true]{{background:#16364A;color:#F6F0E4}}
.retour{{margin-left:auto}}section[hidden]{{display:none}}</style></head>
<body><main>
<nav aria-label="Langue / Idioma"><button data-l="fr">FR</button><button data-l="es">ES</button><button data-l="en">EN</button><button data-l="nl">NL</button><a class="retour" href="./">← Brasserie Phoenix</a></nav>
{secs}
</main>
<script>
(function () {{
  var ok = ['fr', 'es', 'en', 'nl'], l = '';
  try {{ l = new URLSearchParams(location.search).get('lang') || (location.hash || '').slice(1) || localStorage.getItem('phoenix_lang') || ''; }} catch (e) {{}}
  if (ok.indexOf(l) < 0) l = (navigator.language || 'fr').slice(0, 2);
  if (ok.indexOf(l) < 0) l = 'fr';
  function montre(x) {{
    document.querySelectorAll('section[lang]').forEach(function (s) {{ s.hidden = s.lang !== x; }});
    document.querySelectorAll('nav button').forEach(function (b) {{ b.setAttribute('aria-pressed', b.dataset.l === x); }});
    document.documentElement.lang = x;
  }}
  document.querySelectorAll('nav button').forEach(function (b) {{ b.addEventListener('click', function () {{ montre(b.dataset.l); }}); }});
  montre(l);
}})();
</script>
</body></html>
'''


if __name__ == '__main__':
    (ROOT / 'docs' / 'legal.html').write_text(page(), encoding='utf-8')
    manquants = [k for k, x in A_COMPLETER.items() if x is None]
    print('ok, à compléter :', ', '.join(manquants) or 'rien')
