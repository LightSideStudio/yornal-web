// Elegir negocio: el móvil se mete en el bolsillo y sale con el tuyo.
const escena = document.getElementById("escena");
const movil = document.getElementById("movil");
const hoy = document.getElementById("hoy");
const local = document.getElementById("local");
const quieto = matchMedia("(prefers-reduced-motion: reduce)");
let turno = 0;

const cargar = src => { const i = new Image(); i.src = src; return i.decode().catch(() => {}); };

async function elegir(radio) {
  const mio = ++turno;
  const k = radio.value, nombre = radio.nextElementSibling.textContent;
  const captura = hoy.src.replace(/hoy-\w+(?=\.webp)/, `hoy-${k}`), foto = local.src.replace(/\w+(?=\.webp)/, k);
  escena.style.setProperty("--c", radio.parentElement.style.getPropertyValue("--c"));
  const listas = Promise.all([cargar(captura), cargar(foto)]);
  if (!quieto.matches) {
    movil.classList.add("dentro");
    local.classList.add("fuera");
    await new Promise(r => setTimeout(r, 380));
  }
  await listas;
  if (mio !== turno) return;   // Ya se ha elegido otro.
  hoy.src = captura;
  hoy.alt = hoy.dataset.alt.replace("%", nombre.toLowerCase());
  local.src = foto;
  movil.classList.remove("dentro");
  local.classList.remove("fuera");
}

const radios = document.querySelectorAll("input[name=negocio]");
radios.forEach(r => r.addEventListener("change", () => elegir(r)));
// Al volver atrás, el navegador puede recordar otra elección.
const marcado = document.querySelector("input[name=negocio]:checked");
if (marcado && marcado !== radios[0]) elegir(marcado);
