# Cómo se hace un reel de "Cuchara de Ciencia"

Estilo: ilustración vectorial a pantalla completa (SVG), cocina con luz y degradados,
personaje fijo (chico de camiseta azul), etiquetas en fuente mono con borde de color,
subtítulos tipo karaoke abajo (caja oscura, palabra actual en amarillo #FFC23D),
marca "CUCHARA DE CIENCIA" arriba a la izquierda y pastilla del tema arriba a la derecha.
Formato 1080x1920, 30 fps, duración objetivo 25-30 s (máximo 30, pedido por Cristóbal el 8/12: la gente ve de media 11-15 s), un cambio de plano cada 3-5 s.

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
- **Portada / titular desde el fotograma 0** (grupo `hook` de la plantilla): banda oscura arriba con la marca,
  la pastilla del tema y un titular de 1-2 líneas en MAYÚSCULAS, con la palabra clave resaltada en amarillo
  (estilo de portada de serie, como El Cuerpo Miente). Debajo se ve la escena del tema.
  El titular es **lo más importante del reel en 2-6 palabras** (p. ej. "EL ARROZ DE AYER" / "PUEDE *INTOXICARTE*").
  Se escribe en `hook.json`: `["LÍNEA 1", "LÍNEA 2"]`, con `*palabra*` para la palabra resaltada (una o dos por titular).
  El fotograma 0 es la portada en Instagram: tiene que leerse perfecto. La banda se ve hasta ~2,8 s y luego sube y sale.
- La escena de debajo ya se mueve desde el primer fotograma: nunca una escena quieta al empezar.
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
- La banda del titular es SIEMPRE igual (es la seña de identidad del perfil: todas las portadas en fila tienen que parecer de la misma serie). Lo que cambia en cada reel es el titular y, sobre todo, la escena de debajo: tiene que contar el tema de un vistazo, como una viñeta (el personaje haciendo algo del tema, con 1-2 etiquetas).
- Cada reel tiene al menos **una escena o recurso visual que no haya salido antes** (un gráfico nuevo, un corte del interior de un alimento, una cuenta atrás, un antes/después…).

## Formatos: el estilo se mantiene, la estructura rota
El estilo NO cambia nunca (banda de portada, colores, personaje, voz de Antonio, marca): es lo que hace reconocible la cuenta.
Lo que cambia de un reel a otro es el FORMATO (la estructura del vídeo). Elige el que mejor cuente el tema,
sin repetir el formato de los 2 reels anteriores (mira la columna de formato en `reels/ganchos.md`):

1. **A vs B** — "¿Hervido o al vapor?", "¿Fresco o congelado?". Pantalla partida en dos columnas, se comparan 2-3 datos y gana uno (con un sello o una corona).
2. **Mito vs realidad** — se enuncia el mito, cae un sello rojo "MITO", y se explica la verdad con el dato del estudio.
3. **3 errores que cometes con…** — lista rápida con cuenta atrás (3, 2, 1); el peor error al final.
4. **Qué pasa en tu cuerpo cuando…** — línea de tiempo (a los 10 min, a la hora, al día siguiente…) con el personaje y un reloj o calendario.
5. **Ranking / tier list** — 4-5 opciones colocadas de peor a mejor en una escalera o tabla S-A-B-C; la sorpresa en el puesto alto.
6. **¿Qué harías tú?** — se plantea una situación con 2-3 opciones en pantalla ("piénsalo antes de que te lo diga"), se explica y se revela la buena al final. Engancha a verlo entero.

Apunta el formato elegido en `reels/ganchos.md` junto al gancho (campo "formato: …").

## Compartir y guardar (prioridad desde el 8/12)
Dato: todos los reels se paran en ~1.200-1.300 visualizaciones porque casi nadie los comparte ni los guarda. Cristóbal no los va a mover él: el vídeo tiene que conseguirlo solo.
- **"Mándaselo a…" con una persona concreta**, dicho por la voz en el cierre y escrito en pantalla: "a tu madre, que lava el pollo", "a quien deja la olla toda la noche fuera". Nunca genérico ("a tus amigos").
- **Escena final = chuleta para guardar**: tarjeta limpia con el título del tema y 2-4 reglas cortas (sacadas de la fuente), etiqueta "📌 GUÁRDALO" arriba, franja "📤 MÁNDASELO A …" debajo y, si hay guía, "COMENTA <PALABRA>". Quieta y legible al menos 2 s: tiene que servir como captura de pantalla.
- **Filtro de tema**: si no se puede completar "Mándaselo a ____" con alguien que todos tenemos cerca, ese tema no va hoy.
- El texto de la publicación repite la chuleta ("📌 Guárdalo:") y el "📤 Mándaselo a…".

## Cierre corto (8/12)
El cierre con "Sígueme para más cucharadas de ciencia. Y comenta MITOS y te envío mi guía gratis con los 30 mitos de la comida, desmontados con estudios" duraba ~9 s (más del 20 % del vídeo). Ahora la última frase de voz dura 4 s como mucho y solo tiene:
"Mándaselo a <persona>. Comenta <PALABRA> y te mando <nombre corto de GUIAS.md>." (o, sin guía, "Mándaselo a <persona> y sígueme.").
Nada de "Sígueme para más cucharadas de ciencia" en la voz cuando hay guía: el "SÍGUEME" va solo en pantalla.
