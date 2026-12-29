#!/usr/bin/env python3
"""Genera la web de Yornal: portada, privacidad y soporte.

    python3 tools/build.py

No edites los .html a mano: cambia los textos aquí y vuelve a generar.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://lightsidestudio.github.io/yornal-web/"
EMAIL = "yornal@lightsidestudio.com"
# Cuando la app esté publicada, su enlace aquí: el botón se activa solo.
APPSTORE_URL = ""
TERMS = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
UPDATED = "29 de diciembre de 2026"
PRICE = "9,99 €"

# Los mismos nombres, orden y colores que en la app.
KINDS = [
    ("peluqueria", "Peluquería y barbería", "C0392B"), ("estetica", "Estética", "C2256B"), ("fisio", "Fisioterapia", "0F766E"),
    ("psicologia", "Psicología", "4B45C6"), ("entrenador", "Entrenamiento personal", "8E3FA8"), ("clases", "Clases particulares", "096C9E"),
    ("canina", "Peluquería canina", "A84A06"), ("lavadoCoches", "Lavado de coches", "1D5FD1"), ("cafe", "Cafetería", "85502F"),
]


def page(file, title, description, body, script=False):
    url = BASE + ("" if file == "index.html" else file)
    js = '\n<script src="assets/site.js" defer></script>' if script else ""
    html = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Yornal">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/og.jpg">
<meta property="og:locale" content="es_ES">
<meta name="twitter:card" content="summary_large_image">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#151515">
<link rel="icon" href="assets/icon.png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<a class="saltar" href="#contenido">Ir al contenido</a>
<header class="nav wrap">
  <a href="index.html" class="marca"><img src="assets/icon.png" alt="" width="36" height="36">Yornal</a>
  <nav aria-label="Principal"><a href="index.html#precio">Precio</a><a href="soporte.html">Soporte</a></nav>
</header>
<main id="contenido">
{body}
</main>
<footer><div class="wrap">
  <p>Yornal es una app de Light Side Studio. iPhone, iCloud y App Store son marcas de Apple Inc.<br>© 2026 Light Side Studio</p>
  <nav aria-label="Pie"><a href="soporte.html">Soporte</a><a href="privacidad.html">Privacidad</a><a href="{TERMS}">Condiciones</a><a href="mailto:{EMAIL}">{EMAIL}</a></nav>
</div></footer>{js}
</body></html>
"""
    (ROOT / file).write_text(html, encoding="utf-8")


def store_button():
    if APPSTORE_URL:
        return f'<a class="boton" href="{APPSTORE_URL}">Descargar en el App Store</a>'
    return '<p class="boton pronto">Muy pronto en el App Store</p>'


def phone(src, alt, extra=""):
    return f'<div class="movil"><img src="assets/capturas/{src}.webp" alt="{alt}" width="640" height="1391"{extra}></div>'


def faq(q, *a):
    return f"<details><summary>{q}</summary>{''.join(f'<p>{x}</p>' for x in a)}</details>"


first, first_label, _ = KINDS[0]
choices = "\n".join(
    f'      <label style="--c:#{c}"><input type="radio" name="negocio" value="{k}"{" checked" if k == first else ""}><span>{label}</span></label>'
    for k, label, c in KINDS)

HOME = f"""<div class="escena" id="escena" style="--c:#{KINDS[0][2]}">
<section class="portada">
  <img class="local" id="local" src="assets/fotos/{first}.webp" alt="" width="1000" height="1000">
  <div class="wrap">
    <div class="texto">
      <h1>Tu caja del día,<br>sin líos</h1>
      <p class="entradilla">Toca un servicio cada vez que lo hagas. Yornal lleva la suma y te dice cómo vas.</p>
      {store_button()}
      <p class="nota">2 semanas gratis. Después, {PRICE} al mes.</p>
    </div>
    <div class="hueco" id="movil">{phone("hoy-" + first, f"Yornal en un iPhone, con el día de un negocio de {first_label.lower()}", ' id="hoy" fetchpriority="high"')}</div>
  </div>
</section>
<section class="bolsillo">
  <div class="wrap">
    <h2 id="elige">¿Qué negocio tienes?</h2>
    <p>Elígelo y empiezas con sus servicios y unos precios de partida. Los cambias a tu gusto.</p>
    <fieldset class="negocios" aria-labelledby="elige">
{choices}
    </fieldset>
    <p class="otro">¿No está el tuyo? Empiezas desde cero y pones lo que quieras.</p>
  </div>
</section>
</div>

<section class="wrap fila">
  <div>
    <h2>Cómo vas, de un vistazo</h2>
    <p>Hoy, la semana, el mes y el trimestre, siempre al día. Ponte un objetivo y verás cuánto te queda.</p>
    <p>¿Un precio distinto para ese cliente? Mantén pulsado el servicio. ¿Te equivocaste ayer? Abre el día y corrígelo.</p>
  </div>
  {phone("como-voy", "Pantalla Cómo voy, con lo de hoy, la semana y el mes", ' loading="lazy"')}
</section>

<section class="wrap fila inversa">
  <div>
    <h2>Los papeles, listos para mandar</h2>
    <p>Saca el mes o el trimestre en PDF o CSV y mándaselo a tu asesoría en un momento.</p>
    <p>Y si un cliente te pide un justificante, lo tiene en unos toques, con tu logo.</p>
  </div>
  {phone("informes", "Pantalla Informes, con el trimestre listo para enviar", ' loading="lazy"')}
</section>

<div class="moneda">
<section class="precio" id="precio">
  <div class="wrap">
    <h2>2 semanas gratis.<br>Después, {PRICE} al&nbsp;mes.</h2>
    <div class="letra">
      <p>Un solo precio con todo dentro. Se renueva cada mes y lo cancelas cuando quieras desde tu iPhone.</p>
      <p><strong>Si lo dejas, no pierdes nada.</strong> Podrás ver, corregir y exportar todo lo que tengas. Lo único que se para es apuntar cosas nuevas.</p>
      {store_button()}
    </div>
  </div>
</section>
</div>

<section class="wrap tuyo">
  <h2>Tus cuentas son solo tuyas</h2>
  <p>Se guardan en tu iPhone y en tu iCloud. Nosotros no podemos verlas. No hay que crear una cuenta, no hay anuncios y nadie te sigue. <a href="privacidad.html">Cómo tratamos tus datos</a></p>
</section>"""

SUPPORT = f"""<article class="wrap doc">
<h1>Soporte</h1>
<p class="entradilla">Aquí tienes lo más habitual. Si no lo encuentras, escríbenos a <a href="mailto:{EMAIL}">{EMAIL}</a> y te respondemos.</p>
<h2>Apuntar</h2>
{faq("¿Cómo apunto lo que hago?", "En Hoy, toca la tarjeta del servicio: suma uno. El botón de restar de la misma tarjeta quita uno.")}
{faq("¿Y si ese día cobro otro precio?", "Mantén pulsada la tarjeta y escribe el importe. El precio del catálogo no cambia.")}
{faq("¿Puedo corregir un día pasado?", "Sí. En Hoy, toca la fecha y elige el día. Si está cerrado, toca «Reabrir el día para corregir».")}
{faq("¿Cómo cambio mis servicios y precios?", "En Ajustes puedes cambiarlos, añadir, ocultar o quitar. Lo que ya habías apuntado se queda con el precio que tenía.")}
<h2>Informes</h2>
{faq("¿Cómo mando los informes a mi asesoría?", "Pon su email en Ajustes. Después, en Informes, elige el periodo y el formato, y toca «Enviar a la asesoría».", "Si usas la app Mail, el mensaje sale con todo puesto. Si usas otra, Yornal copia el email de la asesoría: eliges tu app y lo pegas en «Para». Los archivos ya van adjuntos.")}
<h2>Tus datos</h2>
{faq("¿Dónde se guarda lo que apunto?", "En tu iPhone y, si tienes iCloud activado, también en tu iCloud privado. Nosotros no podemos verlo.")}
{faq("¿Qué pasa si cambio de iPhone?", "Entra con la misma cuenta de Apple e instala Yornal: tus datos llegan de iCloud. La primera vez puede tardar un poco, así que hazlo con conexión.")}
{faq("¿Puedo guardar una copia aparte?", "Sí. En Ajustes, exporta una copia de seguridad: es un archivo con todo. Al importarla, sustituye lo que haya en la app.")}
<h2>Suscripción</h2>
{faq("¿Cuánto cuesta?", f"Las 2 primeras semanas son gratis. Después, {PRICE} al mes en España. En otros países, el precio que veas en la app antes de suscribirte.")}
{faq("¿Cómo la cancelo?", "En el iPhone: Ajustes → tu nombre → Suscripciones → Yornal. Para que no se cobre el siguiente periodo, hazlo al menos 24 horas antes de que empiece. También vale para la prueba gratis.")}
{faq("¿Pierdo mis datos si la cancelo?", "No. Podrás verlos, corregirlos y exportarlos cuando quieras. Solo deja de poderse apuntar.")}
{faq("He cambiado de iPhone y me pide suscribirme", "Toca «Restaurar compra» en la pantalla de la suscripción, con la misma cuenta de Apple con la que pagaste.")}
{faq("¿Cómo pido un reembolso?", 'Los pagos y las devoluciones los lleva Apple. Se piden en <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.')}
</article>"""

PRIVACY = f"""<article class="wrap doc">
<h1>Política de privacidad</h1>
<p class="fecha">Última actualización: {UPDATED}</p>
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
<p>Como no guardamos datos tuyos, los borras tú: elimina la app y, para quitar la copia, entra en Ajustes del iPhone → tu nombre → iCloud → Gestionar almacenamiento → Yornal. Si tienes dudas o quieres que borremos un correo que nos mandaste, escríbenos. También puedes reclamar ante la <a href="https://www.aepd.es">Agencia Española de Protección de Datos</a>.</p>
<h2>Menores</h2>
<p>Yornal es una herramienta de trabajo y no está dirigida a menores.</p>
<h2>Cambios</h2>
<p>Si esta política cambia, se actualizará aquí con su fecha.</p>
</article>"""

page("index.html", "Yornal: tu caja del día, sin líos",
     f"Apunta con un toque lo que haces en tu negocio y mira cómo vas. Para peluquerías, estética, fisioterapia, clases, cafeterías y más. 2 semanas gratis; después, {PRICE} al mes.",
     HOME, script=True)
page("privacidad.html", "Política de privacidad · Yornal",
     "Yornal no recoge tus datos. Lo que apuntas se queda en tu iPhone y en tu propio iCloud.", PRIVACY)
page("soporte.html", "Soporte · Yornal", "Ayuda de Yornal: apuntar, informes, tus datos y la suscripción.", SUPPORT)
print("Páginas generadas.")
