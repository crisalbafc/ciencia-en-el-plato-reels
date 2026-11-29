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
