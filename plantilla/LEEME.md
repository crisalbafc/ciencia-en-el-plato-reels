# Cómo se hace un reel de "Cuchara de Ciencia"

Estilo: ilustración vectorial a pantalla completa (SVG), cocina con luz y degradados,
personaje fijo (chico de camiseta azul), etiquetas en fuente mono con borde de color,
subtítulos tipo karaoke abajo (caja oscura, palabra actual en amarillo #FFC23D),
marca "CUCHARA DE CIENCIA" arriba a la izquierda y pastilla del tema arriba a la derecha.
Formato 1080x1920, 30 fps, duración objetivo 50-60 s, un cambio de plano cada 4-8 s.

## Pasos
1. Guion por escenas (una frase o dos por escena, 6-9 escenas), cada dato con su estudio.
2. Voz con vidIQ: `vidiq_voiceover_generate` con `scriptLines` (una línea por escena),
   voz Antonio `9iaRiYAiGlZImkI1Ruyh` (castellano). Guardar starts/duraciones de cada línea.
3. Generar `tim.json` con los tiempos de cada palabra (repartidos por longitud dentro de cada línea),
   como en `ejemplo-arroz-tim.json`.
4. Copiar `ejemplo-arroz.html` como base y redibujar las escenas del tema nuevo
   (reutilizar defs, cocina, personaje, etiquetas, tarjetas, karaoke y la función render).
5. Fotogramas de prueba: `python3 film.py stills 3 9 ... reel.html` y revisarlos.
6. Render: `python3 film.py video salida.mp4 reel.html` (Playwright + Chrome).
7. Subir el mp4 a `reels/` de este repo, y pasar a vidIQ con `vidiq_video_upload`
   (url raw.githubusercontent.com), luego `vidiq_compose` con la voz (`voiceover.audioUrl` = mcpJobId)
   y `captions.style: "none"`.

## Marca
- Nombre de la cuenta: **Cuchara de Ciencia** (Instagram @cucharadeciencia).
- En el vídeo: "CUCHARA DE CIENCIA" (CIENCIA en rojo #E2483D) arriba a la izquierda y en la escena final.
- Cierre de voz: "Sígueme para más cucharadas de ciencia" o "Sígueme para comer con ciencia".

## Los 3 primeros segundos (lo más importante)
Dato del primer reel: la mitad de la gente se fue en los primeros 5 s, y quien pasó de ahí se quedó casi hasta el final.
Por eso todos los reels empiezan así:
- **Pantalla de gancho desde el fotograma 0** (grupo `hook` de la plantilla): dos líneas cortas en MAYÚSCULAS
  sobre la caja roja, la primera en blanco y la segunda en amarillo, de 2 a 4 palabras cada una
  (p. ej. "EL ARROZ DE AYER" / "PUEDE INTOXICARTE"). Es también la portada del reel.
  Se escribe en `hook.json` junto al reel: `["LÍNEA 1", "LÍNEA 2"]`. Se ve hasta ~2,8 s y luego sale.
- La caja tiembla y late desde el primer fotograma: nunca una escena quieta al empezar.
- **Primera frase de la voz de menos de 2 s** y el dato sorprendente antes del segundo 5. Nada de introducciones.
- Durante todo el vídeo, algo cambia cada 3-4 s (zoom, objeto que entra, etiqueta), no solo al cambiar de escena.
- El cierre ("Sígueme…") corto: ahí se va todo el mundo.
