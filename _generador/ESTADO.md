# Acachete Style: dónde quedamos (26 dic 2026, madrugada)

**Publicado completo:** https://acachete-style.pages.dev — 709 productos (743 fotos), todos los precios revisados a ojo (`_scripts/manual.json`). Repo foundstudiocr/acachete-style (PÚBLICO por error: el usuario dijo pasarlo a privado "después"; GitHub pide contraseña).

## Falta
1. Pasar el repo a privado (Settings → Danger Zone; pide contraseña del usuario).
2. Contarle al cliente lo de los productos 1.1 (no publicados).
3. Pedir: dirección o enlace de Waze/Maps, fotos de la tienda, si quiere dominio propio, permiso del crédito de Found Studio.
4. Revisión legal de los textos.

## Hecho
- Fotos subidas y procesadas: 386 de ~750 (bolsos, gorras, gorras premium, lentes, relojes, anillos, aretes, joyería premium, 47 de 67 cadenas).
- Precios de esas 386 revisados uno por uno a ojo (en `_scripts/manual.json`). El OCR solo no es confiable.
- Primera versión del sitio generada en `sitio/` (352 productos tras unir fotos repetidas entre tallas):
  inicio, catálogo con búsqueda, filtros y pedido por WhatsApp (8686-7580), mayoreo, emprendedores, envíos, garantía, visita, preguntas frecuentes, 6 páginas legales, 404, sitemap, robots, _headers.
- Logo recortado de la captura de Instagram (`sitio/assets/logo.*`). Fuentes Barlow / Barlow Condensed locales.
- Productos "1.1" excluidos a propósito (réplicas 1:1). Falta explicárselo al usuario.

## Falta, en orden
1. Volver a conectar la laptop (desktop-4ca2hn8, app de Claude abierta). Ver si device_bash está disponible: si sí, reducir las fotos en la laptop antes de subirlas (mucho más rápido).
2. Subir las ~360 fotos que faltan: `cd _scripts && python3 procesar.py | tail -1 && python3 lote.py 55 | tail -2` → device_stage_files con esa lista. Unos 55 MB por llamada (cadenas ~7 MB, camisas ~9 MB).
   Faltan: ~20 cadenas, dijes (184), esclavas (83), rosarios, tobilleras, body spray, perfume, camisas deportivas, shorts, suetas.
3. Revisar los precios nuevos con `hoja2.py` (precio arriba) y `hoja3.py` (dijes: precio abajo a la izquierda), y guardarlos con `fijar.py`. Hacer antes un snapshot nuevo de las claves (snap2.json).
4. `cd _generador && python3 datos.py && python3 build.py`.
5. Revisar en celular y escritorio (los nombres de las cadenas quedan como "Cartier": agregarles "Cadena").
6. Crear el repo en GitHub (privado), el proyecto en Cloudflare Pages (carpeta de salida `sitio`) y publicar. Cambiar DOM en build.py si el dominio es otro.
7. Contarle al usuario lo de los productos 1.1 y pedirle lo pendiente (fotos de la tienda, dirección o Waze exacto, si quiere dominio propio).
