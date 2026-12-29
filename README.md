# Yornal · web pública

Portada, soporte y política de privacidad de la app Yornal (Light Side Studio):
<https://lightsidestudio.github.io/yornal-web/>

Las URL que van en App Store Connect:

Español:

- Marketing: `https://lightsidestudio.github.io/yornal-web/`
- Soporte: `https://lightsidestudio.github.io/yornal-web/soporte.html`
- Privacidad: `https://lightsidestudio.github.io/yornal-web/privacidad.html` (también la enlaza la app)

Inglés (mismas páginas, en `en/`):

- Marketing: `https://lightsidestudio.github.io/yornal-web/en/`
- Soporte: `https://lightsidestudio.github.io/yornal-web/en/support.html`
- Privacidad: `https://lightsidestudio.github.io/yornal-web/en/privacy.html`

Las páginas salen de `tools/build.py` (no se editan a mano):

```bash
python3 tools/build.py
```

La imagen que sale al compartir el enlace la hace `tools/og.py` (necesita Pillow). Las capturas están en `assets/capturas/` y `assets/capturas/en/`.

Al publicar la app, su enlace va en `APPSTORE_URL` y el botón se activa solo.
