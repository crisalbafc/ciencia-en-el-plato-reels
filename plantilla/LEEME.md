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

## Cada reel, un vídeo único con un gancho muy bueno
Cristóbal quiere que ningún reel parezca "otro más de la serie". El gancho es lo que más se trabaja.

### Cómo se elige el gancho (obligatorio)
1. Escribe **5 ganchos distintos** (frase de voz + 2 líneas de pantalla), cada uno con una fórmula diferente:
   - **Error que cometes:** "Estás guardando mal el arroz" / "Lo haces mal desde siempre".
   - **Consecuencia inesperada:** "Hervir el brócoli le roba vitaminas".
   - **Dato que choca:** "Un litro de gazpacho = la sal de todo el día".
   - **Mito que todos creen:** "El café NO te deshidrata".
   - **Pregunta que pica:** "¿Por qué tu hamburguesa sale dura?".
   - **Comparación A vs B:** "Fresco vs congelado: gana el que no crees".
2. Puntúa cada uno de 1 a 5 en: ¿para el dedo en 1 segundo?, ¿me afecta a mí?, ¿crea una pregunta que solo se responde viendo el vídeo?, ¿es 100 % cierto según la fuente? Elige el de más puntos. **Nunca** un gancho que exagere lo que dice el estudio.
3. Mira `reels/ganchos.md` (los ganchos ya usados) y **no repitas fórmula ni estructura** de los 3 reels anteriores. Apunta el elegido al final de ese archivo con la fecha y la fórmula.

### El arranque tiene que ser único
- En el fotograma 0, además del texto del gancho, se ve **el protagonista del tema en acción** (la sartén echando humo, el brócoli hundiéndose en el agua, el táper con bacterias brillando…), dibujado para ese reel. Nunca la cocina vacía.
- Varía la pantalla de gancho entre reels: color de la caja (rojo #E2483D, amarillo #FFC23D con texto oscuro, verde #2A9D8F, azul #3A86FF), posición (arriba, centro, en diagonal) y entrada (temblor, zoom desde lejos, golpe con destello, tachado de un mito). No uses la misma combinación que el reel anterior.
- Cada reel tiene al menos **una escena o recurso visual que no haya salido antes** (un gráfico nuevo, un corte del interior de un alimento, una cuenta atrás, un antes/después…).
