#!/usr/bin/env python3
"""Genera la web de Yornal en español e inglés: portada, privacidad y soporte.

    python3 tools/build.py

No edites los .html a mano: cambia los textos aquí y vuelve a generar.
Los dos idiomas dicen lo mismo: si cambias uno, cambia el otro. Escribe:
  index.html, privacidad.html, soporte.html          (español, raíz)
  en/index.html, en/privacy.html, en/support.html    (inglés)
"""
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://lightsidestudio.github.io/yornal-web/"
EMAIL = "yornal@lightsidestudio.com"
# Cuando la app esté publicada, su enlace aquí: el botón se activa solo.
APPSTORE_URL = ""
TERMS = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
UPDATED = {"es": "29 de diciembre de 2026", "en": "December 29, 2026"}
PRICE = {"es": "9,99 € al mes o 99,99 € al año", "en": "$11.99 a month or $119.99 a year"}

# El mismo orden y colores que en la app.
KINDS = [("peluqueria", "C0392B"), ("estetica", "C2256B"), ("fisio", "0F766E"), ("psicologia", "4B45C6"), ("entrenador", "8E3FA8"),
         ("clases", "096C9E"), ("canina", "A84A06"), ("lavadoCoches", "1D5FD1"), ("cafe", "85502F")]

COMMON = {
    "es": {
        "dir": "", "up": "", "shots": "", "locale": "es_ES", "other": "en", "other_label": "English",
        "pages": {"home": "index.html", "privacy": "privacidad.html", "support": "soporte.html"},
        "skip": "Ir al contenido", "main": "Principal", "foot": "Pie", "price": "Precio", "support": "Soporte", "privacy": "Privacidad", "terms": "Condiciones",
        "note": "Yornal es una app de Light Side Studio. iPhone, iCloud y App Store son marcas de Apple Inc.",
        "get": "Descargar en el App Store", "soon": "Muy pronto en el App Store",
    },
    "en": {
        "dir": "en/", "up": "../", "shots": "en/", "locale": "en_US", "other": "es", "other_label": "Español",
        "pages": {"home": "index.html", "privacy": "privacy.html", "support": "support.html"},
        "skip": "Skip to content", "main": "Main", "foot": "Footer", "price": "Price", "support": "Support", "privacy": "Privacy", "terms": "Terms",
        "note": "Yornal is an app by Light Side Studio. iPhone, iCloud and App Store are trademarks of Apple Inc.",
        "get": "Download on the App Store", "soon": "Coming soon to the App Store",
    },
}


def address(lang, name):
    file = COMMON[lang]["pages"][name]
    return BASE + COMMON[lang]["dir"] + ("" if file == "index.html" else file)


def page(lang, name, title, description, body, script=False):
    t = COMMON[lang]
    other, up, pages = COMMON[t["other"]], t["up"], t["pages"]
    # De una página a la misma en el otro idioma.
    switch = (up or other["dir"]) + (other["pages"][name] if name != "home" else "")
    js = f'\n<script src="{up}assets/site.js" defer></script>' if script else ""
    text = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{address(lang, name)}">
<link rel="alternate" hreflang="es" href="{address("es", name)}">
<link rel="alternate" hreflang="en" href="{address("en", name)}">
<link rel="alternate" hreflang="x-default" href="{address("en", name)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Yornal">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{address(lang, name)}">
<meta property="og:image" content="{BASE}assets/{"og.jpg" if lang == "es" else "og-en.jpg"}">
<meta property="og:locale" content="{t["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#151515">
<link rel="icon" href="{up}assets/icon.png">
<link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<a class="saltar" href="#contenido">{t["skip"]}</a>
<header class="nav wrap">
  <a href="{pages["home"]}" class="marca"><img src="{up}assets/icon.png" alt="" width="36" height="36">Yornal</a>
  <nav aria-label="{t["main"]}"><a href="{pages["home"]}#precio">{t["price"]}</a><a href="{pages["support"]}">{t["support"]}</a><a href="{switch}" hreflang="{t["other"]}" lang="{t["other"]}">{t["other_label"]}</a></nav>
</header>
<main id="contenido">
{body}
</main>
<footer><div class="wrap">
  <p>{t["note"]}<br>© 2026 Light Side Studio</p>
  <nav aria-label="{t["foot"]}"><a href="{pages["support"]}">{t["support"]}</a><a href="{pages["privacy"]}">{t["privacy"]}</a><a href="{TERMS}">{t["terms"]}</a><a href="mailto:{EMAIL}">{EMAIL}</a></nav>
</div></footer>{js}
</body></html>
"""
    out = ROOT / t["dir"] / pages[name]
    out.parent.mkdir(exist_ok=True)
    out.write_text(text, encoding="utf-8")


def store_button(lang):
    t = COMMON[lang]
    if APPSTORE_URL:
        return f'<a class="boton" href="{APPSTORE_URL}">{t["get"]}</a>'
    return f'<p class="boton pronto">{t["soon"]}</p>'


def phone(lang, src, alt, extra=""):
    t = COMMON[lang]
    return f'<div class="movil"><img src="{t["up"]}assets/capturas/{t["shots"]}{src}.webp" alt="{alt}" width="640" height="1391"{extra}></div>'


def faq(q, *a):
    return f"<details><summary>{q}</summary>{''.join(f'<p>{x}</p>' for x in a)}</details>"


# Los nombres de los negocios, en el orden de KINDS.
HOME = {
    "es": {
        "h1": "Tu negocio al día,<br>sin líos",
        "lead": "Toca un servicio cada vez que lo hagas. Yornal lleva la suma y te dice cómo vas.",
        "trial": f"2 semanas gratis. Después, {PRICE['es']}.",
        "pick": "¿Qué negocio tienes?",
        "pick_text": "Elígelo y empiezas con sus servicios y unos precios de partida. Los cambias a tu gusto.",
        "other_kind": "¿No está el tuyo? Empiezas desde cero y pones lo que quieras.",
        "p1": "Cómo vas, de un vistazo",
        "p1a": "Hoy, la semana, el mes y el trimestre, siempre al día. Ponte un objetivo y verás cuánto te queda.",
        "p1b": "¿Un precio distinto para ese cliente? Mantén pulsado el servicio. ¿Te equivocaste ayer? Abre el día y corrígelo.",
        "p1_alt": "Pantalla Cómo voy, con lo de hoy, la semana y el mes",
        "p2": "Los papeles, listos para mandar",
        "p2a": "Saca el mes o el trimestre en PDF o CSV y mándaselo a tu asesoría en un momento.",
        "p2b": "Y si un cliente te pide un justificante, lo tiene en unos toques, con tu logo.",
        "p2_alt": "Pantalla Informes, con el trimestre listo para enviar",
        "price_h": "2 semanas gratis.<br>Después, 9,99 € al&nbsp;mes.",
        "price_a": "Si prefieres pagar una vez al año, son 99,99 €. Los dos planes llevan todo dentro, se renuevan solos y se cancelan cuando quieras desde tu iPhone. Son los precios de España: en otros países verás los tuyos en la app.",
        "price_b": "<strong>Si lo dejas, no pierdes nada.</strong> Podrás ver y exportar todo lo que tengas. Lo único que se para es apuntar.",
        "yours": "Tus cuentas son solo tuyas",
        "yours_a": "Se guardan en tu iPhone y en tu iCloud. Nosotros no podemos verlas. No hay que crear una cuenta, no hay anuncios y nadie te sigue.",
        "yours_link": "Cómo tratamos tus datos",
        "hoy_alt": "Yornal en un iPhone, con el día de un negocio de %",
        "kinds": ["Peluquería y barbería", "Estética", "Fisioterapia", "Psicología", "Entrenamiento personal", "Clases particulares", "Peluquería canina", "Lavado de coches", "Cafetería"],
    },
    "en": {
        "h1": "Your day’s sales,<br>no fuss",
        "lead": "Tap a service every time you do it. Yornal adds it up and shows you how you’re doing.",
        "trial": f"2 weeks free. Then {PRICE['en']}.",
        "pick": "What’s your business?",
        "pick_text": "Pick it and you start with its services and some starting prices. Change them to suit you.",
        "other_kind": "Yours isn’t there? Start from scratch and add whatever you like.",
        "p1": "How you’re doing, at a glance",
        "p1a": "Today, this week, this month and this quarter, always up to date. Set a goal and see how far you have to go.",
        "p1b": "A different price for that customer? Press and hold the service. Got something wrong yesterday? Open the day and fix it.",
        "p1_alt": "The Progress screen, with this quarter and this month",
        "p2": "Paperwork, ready to send",
        "p2a": "Get the month or the quarter as a PDF or CSV and send it to your accountant in a moment.",
        "p2b": "And if a customer asks for a receipt, it takes a few taps and has your logo on it.",
        "p2_alt": "The Reports screen, with the quarter ready to send",
        "price_h": "2 weeks free.<br>Then $11.99 a&nbsp;month.",
        "price_a": "If you’d rather pay once a year, it’s $119.99. Both plans include everything, renew automatically, and you can cancel any time from your iPhone. Those are the US prices: in other countries, you’ll see yours in the app.",
        "price_b": "<strong>If you stop, you lose nothing.</strong> You can still view and export everything you have. The only thing that stops is logging.",
        "yours": "Your numbers are yours alone",
        "yours_a": "They’re saved on your iPhone and in your iCloud. We can’t see them. There’s no account to create, no ads and nobody tracking you.",
        "yours_link": "How we handle your data",
        "hoy_alt": "Yornal on an iPhone, showing a day at a business: %",
        "kinds": ["Hair & barber", "Beauty & nails", "Physiotherapy", "Psychology", "Personal training", "Tutoring", "Dog grooming", "Car wash", "Coffee shop"],
    },
}


def home(lang):
    t = HOME[lang]
    first = KINDS[0][0]
    choices = "\n".join(
        f'      <label style="--c:#{c}"><input type="radio" name="negocio" value="{k}"{" checked" if k == first else ""}><span>{html.escape(label)}</span></label>'
        for (k, c), label in zip(KINDS, t["kinds"]))
    return f"""<div class="escena" id="escena" style="--c:#{KINDS[0][1]}">
<section class="portada">
  <img class="local" id="local" src="{COMMON[lang]["up"]}assets/fotos/{first}.webp" alt="" width="1000" height="1000">
  <div class="wrap">
    <div class="texto">
      <h1>{t["h1"]}</h1>
      <p class="entradilla">{t["lead"]}</p>
      {store_button(lang)}
      <p class="nota">{t["trial"]}</p>
    </div>
    <div class="hueco" id="movil">{phone(lang, "hoy-" + first, t["hoy_alt"].replace("%", t["kinds"][0].lower()), f' id="hoy" data-alt="{t["hoy_alt"]}" fetchpriority="high"')}</div>
  </div>
</section>
<section class="bolsillo">
  <div class="wrap">
    <h2 id="elige">{t["pick"]}</h2>
    <p>{t["pick_text"]}</p>
    <fieldset class="negocios" aria-labelledby="elige">
{choices}
    </fieldset>
    <p class="otro">{t["other_kind"]}</p>
  </div>
</section>
</div>

<section class="wrap fila">
  <div>
    <h2>{t["p1"]}</h2>
    <p>{t["p1a"]}</p>
    <p>{t["p1b"]}</p>
  </div>
  {phone(lang, "como-voy", t["p1_alt"], ' loading="lazy"')}
</section>

<section class="wrap fila inversa">
  <div>
    <h2>{t["p2"]}</h2>
    <p>{t["p2a"]}</p>
    <p>{t["p2b"]}</p>
  </div>
  {phone(lang, "informes", t["p2_alt"], ' loading="lazy"')}
</section>

<div class="moneda">
<section class="precio" id="precio">
  <div class="wrap">
    <h2>{t["price_h"]}</h2>
    <div class="letra">
      <p>{t["price_a"]}</p>
      <p>{t["price_b"]}</p>
      {store_button(lang)}
    </div>
  </div>
</section>
</div>

<section class="wrap tuyo">
  <h2>{t["yours"]}</h2>
  <p>{t["yours_a"]} <a href="{COMMON[lang]["pages"]["privacy"]}">{t["yours_link"]}</a></p>
</section>"""


SUPPORT = {}
PRIVACY = {}

SUPPORT["es"] = f"""<article class="wrap doc">
<h1>Soporte</h1>
<p class="entradilla">Aquí tienes lo más habitual. Si no lo encuentras, escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a> y te respondemos.</p>
<h2>Apuntar</h2>
{faq("¿Cómo apunto lo que hago?", "En Hoy, toca la tarjeta del servicio: suma uno. El botón de restar de la misma tarjeta quita uno.")}
{faq("¿Y si ese día cobro otro precio?", "Mantén pulsada la tarjeta y escribe el importe. El precio del catálogo no cambia.")}
{faq("¿Puedo corregir un día pasado?", "Sí. En Hoy, toca la fecha y elige el día. Si está cerrado, toca «Reabrir el día para corregir».")}
{faq("¿Cómo cambio mis servicios y precios?", "En Ajustes puedes cambiarlos, añadir, ocultar o quitar. Lo que ya habías apuntado se queda con el precio que tenía.")}
{faq("¿Puedo cambiar la moneda?", "Yornal usa la que tenga puesta tu iPhone. Para cambiarla: Ajustes del iPhone → General → Idioma y región → Moneda. Solo cambian el símbolo y el formato: los importes no se convierten.")}
<h2>Informes</h2>
{faq("¿Cómo mando los informes a mi asesoría?", "Pon su email en Ajustes. Después, en Informes, elige el periodo y el formato, y toca «Enviar a la asesoría».", "Si usas la app Mail, el mensaje sale con todo puesto. Si usas otra, Yornal copia el email de la asesoría: eliges tu app y lo pegas en «Para». Los archivos ya van adjuntos.")}
<h2>Tus datos</h2>
{faq("¿Dónde se guarda lo que apunto?", "En tu iPhone y, si tienes iCloud activado, también en tu iCloud privado. Nosotros no podemos verlo.")}
{faq("¿Qué pasa si cambio de iPhone?", "Entra con la misma cuenta de Apple e instala Yornal: tus datos llegan de iCloud. La primera vez puede tardar un poco, así que hazlo con conexión.")}
{faq("¿Puedo guardar una copia aparte?", "Sí. En Ajustes, exporta una copia de seguridad: es un archivo con todo. Al importarla, sustituye lo que haya en la app.")}
<h2>Suscripción</h2>
{faq("¿Cuánto cuesta?", f"Las 2 primeras semanas son gratis. Después, {PRICE['es']} en España. En otros países, el precio que veas en la app antes de suscribirte.")}
{faq("¿Cómo la cancelo?", "En el iPhone: Ajustes → tu nombre → Suscripciones → Yornal. Para que no se cobre el siguiente periodo, hazlo al menos 24 horas antes de que empiece. También vale para la prueba gratis.")}
{faq("¿Pierdo mis datos si la cancelo?", "No. Podrás verlos y exportarlos cuando quieras. Solo deja de poderse apuntar.")}
{faq("He cambiado de iPhone y me pide suscribirme", "Toca «Restaurar compra» en la pantalla de la suscripción, con la misma cuenta de Apple con la que pagaste.")}
{faq("¿Cómo pido un reembolso?", 'Los pagos y las devoluciones los lleva Apple. Se piden en <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.')}
</article>"""

SUPPORT["en"] = f"""<article class="wrap doc">
<h1>Support</h1>
<p class="entradilla">Here are the most common questions. If yours isn’t here, write to us at <a href="mailto:{EMAIL}">{EMAIL}</a> and we’ll get back to you.</p>
<h2>Logging</h2>
{faq("How do I log what I do?", "In Today, tap the service’s card: it adds one. The minus button on the same card takes one off.")}
{faq("What if I charge a different price that day?", "Press and hold the card and type the amount. The price in your list doesn’t change.")}
{faq("Can I fix a past day?", "Yes. In Today, tap the date and pick the day. If it’s closed, tap “Reopen the day to fix something”.")}
{faq("How do I change my services and prices?", "In Settings you can edit, add, hide or remove them. Anything you’ve already logged keeps the price it had.")}
{faq("Can I change the currency?", "Yornal uses the one set on your iPhone. To change it: iPhone Settings → General → Language & Region → Currency. Only the symbol and format change: amounts are not converted.")}
<h2>Reports</h2>
{faq("How do I send reports to my accountant?", "Add their email in Settings. Then, in Reports, choose the period and format and tap “Send to accountant”.", "If you use the Mail app, the message is ready to go. If you use another one, Yornal copies your accountant’s email: choose your app and paste it into “To”. The files are already attached.")}
<h2>Your data</h2>
{faq("Where is what I log saved?", "On your iPhone and, if you have iCloud turned on, in your private iCloud too. We can’t see it.")}
{faq("What if I switch iPhones?", "Sign in with the same Apple Account and install Yornal: your data arrives from iCloud. The first time can take a little while, so do it with an internet connection.")}
{faq("Can I keep a separate backup?", "Yes. In Settings, export a backup: it’s one file with everything. When you import it, it replaces whatever is in the app.")}
<h2>Subscription</h2>
{faq("How much does it cost?", f"The first 2 weeks are free. Then it’s {PRICE['en']} in the United States. In other countries, it’s the price you see in the app before you subscribe.")}
{faq("How do I cancel?", "On your iPhone: Settings → your name → Subscriptions → Yornal. To avoid being charged for the next period, do it at least 24 hours before it starts. That goes for the free trial too.")}
{faq("Do I lose my data if I cancel?", "No. You can view and export it whenever you like. You just can’t log anything new.")}
{faq("I switched iPhones and it asks me to subscribe", "Tap “Restore purchase” on the subscription screen, using the same Apple Account you paid with.")}
{faq("How do I get a refund?", 'Apple handles payments and refunds. You can request one at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.')}
</article>"""

PRIVACY["es"] = f"""<article class="wrap doc">
<h1>Política de privacidad</h1>
<p class="fecha">Última actualización: {UPDATED["es"]}</p>
<p class="entradilla">Yornal no recoge tus datos. Lo que apuntas se queda en tu iPhone y en tu propio iCloud, y nosotros no podemos verlo.</p>
<h2>Responsable</h2>
<p>Light Side Studio, estudio dirigido por Lucas Longueira. Para cualquier cuestión de privacidad: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Qué guarda la app y dónde</h2>
<p>Lo que apuntas cada día, tus servicios y precios, los datos que pongas de tu negocio (nombre, NIF, dirección, logo y fotos), el email de tu asesoría y tu objetivo se guardan <strong>en tu iPhone</strong>.</p>
<p>Si tienes iCloud activado, la app guarda además una copia en la <strong>base de datos privada de iCloud de tu cuenta de Apple</strong>, para que tus datos vuelvan si cambias de iPhone. Esa copia la gestiona Apple según sus condiciones y solo se abre con tu cuenta.</p>
<p>No tenemos servidores ni cuentas de usuario. La app no nos envía nada: ni lo que apuntas, ni estadísticas de uso, ni identificadores.</p>
<h2>Fotos</h2>
<p>Al poner tu logo o las fotos de tu local, la app solo recibe las imágenes que eliges. No ve el resto de tu galería.</p>
<h2>La suscripción</h2>
<p>El pago lo hace Apple con tu cuenta. No vemos tu nombre, tu email ni tu tarjeta. Apple nos da cifras de ventas que no te identifican. Para saber si la suscripción está activa, la app se lo pregunta a Apple desde tu iPhone.</p>
<h2>Lo que compartes tú</h2>
<p>Los informes, justificantes y copias que mandas van a donde tú elijas (correo, mensajes, archivos…). A partir de ahí, se aplican las condiciones de esa app y de quien los recibe. Si apuntas el nombre y el NIF de un cliente para pedir una factura, solo se usan para escribir ese mensaje.</p>
<h2>Publicidad y seguimiento</h2>
<p>Yornal no lleva anuncios ni herramientas de analítica o seguimiento de terceros.</p>
<h2>Si nos escribes, y esta web</h2>
<p>Si nos mandas un correo, usamos tu dirección solo para responderte. Esta web no usa cookies ni analítica. Está alojada en GitHub, que puede registrar tu dirección IP por seguridad, según <a href="https://docs.github.com/es/site-policy/privacy-policies/github-general-privacy-statement">su política</a>.</p>
<h2>Tus derechos</h2>
<p>Como no guardamos datos tuyos, los borras tú: elimina la app y, para quitar la copia, entra en Ajustes del iPhone → tu nombre → iCloud → Gestionar almacenamiento → Yornal. Si tienes dudas o quieres que borremos un correo que nos mandaste, escríbenos. También puedes reclamar ante la <a href="https://www.aepd.es">Agencia Española de Protección de Datos</a> o ante la autoridad de tu país.</p>
<h2>Menores</h2>
<p>Yornal es una herramienta de trabajo y no está dirigida a menores.</p>
<h2>Cambios</h2>
<p>Si esta política cambia, se actualizará aquí con su fecha.</p>
</article>"""

PRIVACY["en"] = f"""<article class="wrap doc">
<h1>Privacy policy</h1>
<p class="fecha">Last updated: {UPDATED["en"]}</p>
<p class="entradilla">Yornal doesn’t collect your data. What you log stays on your iPhone and in your own iCloud, and we can’t see it.</p>
<h2>Who is responsible</h2>
<p>Light Side Studio, a studio run by Lucas Longueira. For any privacy question: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>What the app saves and where</h2>
<p>What you log each day, your services and prices, the details you add about your business (name, tax ID, address, logo and photos), your accountant’s email and your goal are saved <strong>on your iPhone</strong>.</p>
<p>If you have iCloud turned on, the app also keeps a copy in your <strong>Apple Account’s private iCloud database</strong>, so your data comes back if you switch iPhones. Apple manages that copy under its own terms, and only your account can open it.</p>
<p>We have no servers and no user accounts. The app sends us nothing: not what you log, not usage statistics, not identifiers.</p>
<h2>Photos</h2>
<p>When you add your logo or photos of your place, the app only receives the pictures you choose. It doesn’t see the rest of your library.</p>
<h2>The subscription</h2>
<p>Apple takes the payment through your account. We don’t see your name, your email or your card. Apple gives us sales figures that don’t identify you. To know whether the subscription is active, the app asks Apple from your iPhone.</p>
<h2>What you share</h2>
<p>The reports, receipts and backups you send go wherever you choose (mail, messages, files…). From then on, the terms of that app and of whoever receives them apply. If you enter a customer’s name and tax ID to ask for an invoice, they are only used to write that message.</p>
<h2>Ads and tracking</h2>
<p>Yornal has no ads and no third-party analytics or tracking tools.</p>
<h2>If you write to us, and this website</h2>
<p>If you email us, we use your address only to reply. This website uses no cookies or analytics. It is hosted on GitHub, which may log your IP address for security, under <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">its policy</a>.</p>
<h2>Your rights</h2>
<p>Since we don’t hold your data, you’re the one who deletes it: remove the app and, to remove the copy, go to iPhone Settings → your name → iCloud → Manage Storage → Yornal. If you have questions or want us to delete an email you sent us, write to us. You can also complain to the <a href="https://www.aepd.es/en">Spanish Data Protection Agency</a> or to the authority in your country.</p>
<h2>Children</h2>
<p>Yornal is a work tool and is not aimed at children.</p>
<h2>Changes</h2>
<p>If this policy changes, it will be updated here with its date.</p>
</article>"""

page("es", "home", "Yornal: tu negocio al día, sin líos",
     f"Apunta con un toque lo que haces en tu negocio y mira cómo vas. Para peluquerías, estética, fisioterapia, clases, cafeterías y más. 2 semanas gratis; después, {PRICE['es']}.",
     home("es"), script=True)
page("es", "privacy", "Política de privacidad · Yornal",
     "Yornal no recoge tus datos. Lo que apuntas se queda en tu iPhone y en tu propio iCloud.", PRIVACY["es"])
page("es", "support", "Soporte · Yornal", "Ayuda de Yornal: apuntar, informes, tus datos y la suscripción.", SUPPORT["es"])
page("en", "home", "Yornal: your day’s sales, no fuss",
     f"Log what you do at your business with one tap and see how you’re doing. For barbers, salons, physios, tutors, coffee shops and more. 2 weeks free, then {PRICE['en']}.",
     home("en"), script=True)
page("en", "privacy", "Privacy policy · Yornal",
     "Yornal doesn’t collect your data. What you log stays on your iPhone and in your own iCloud.", PRIVACY["en"])
page("en", "support", "Support · Yornal", "Help with Yornal: logging, reports, your data and the subscription.", SUPPORT["en"])
print("Páginas generadas.")
