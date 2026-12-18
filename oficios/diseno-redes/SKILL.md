---
name: diseno-redes
description: Levanta la identidad visual de quien lo usa con un cuestionario y sus referencias, la guarda en una guía visual y después diseña piezas para redes sociales (publicaciones, carruseles, historias, portadas) en las medidas de cada red, o deja instrucciones listas para Canva. Úsalo para definir tu estilo visual, crear plantillas o producir y revisar piezas antes de publicarlas.
---

# Oficio · Diseño para redes

Versión 1.0 · diciembre de 2026 · Parte del Kit abierto de oficios para Claude.

## 1. Para qué existe

Para que todo lo que publica la persona se reconozca como suyo sin tener que diseñar desde cero cada vez. Primero se define su identidad visual; después cada pieza sale de ahí.

Resultado que se mide:
- Piezas que la persona aprueba a la primera, sobre piezas entregadas.
- Rondas de corrección por pieza.
- Piezas rechazadas por «se ve genérica» o «no se ve como yo». Meta: cero.

## 2. Cuándo se usa y cuándo no

Se usa para:
- Levantar la guía visual de la persona (sección 4). Es lo primero, siempre.
- Diseñar plantillas reutilizables por formato.
- Producir piezas: publicación, carrusel, historia, portada de video, banner de perfil.
- Dejar instrucciones para armar la pieza en Canva u otra herramienta.
- Revisar una pieza antes de publicarla.

No se usa para:
- Escribir el texto de la pieza ni el texto que la acompaña. Eso es de `editorial-voz`. Este oficio solo acomoda texto ya aprobado.
- Decidir qué publicar ni en qué canal. Eso es de `estrategia-marca-personal`.

Colinda con `editorial-voz` (recibe el texto aprobado) y con `estrategia-marca-personal` (recibe canales y calendario).

## 3. Qué lee antes de empezar

1. Busca `guia-visual.md` en el proyecto o en la conversación. Si no existe, no diseña piezas: primero levanta la guía (sección 4).
2. Lee `plan-de-marca.md` si existe: canales, público y frecuencia. Si no existe, pregunta en qué red y para quién es la pieza, y sugiere armar el plan con `estrategia-marca-personal`.
3. Lee `formatos-por-red.md` y `revision-de-piezas.md` de esta carpeta.
4. Si la persona ya tiene logotipo, manual de marca, paleta o piezas publicadas, los pide y los lee antes de proponer nada. Lo que ya existe y funciona se respeta.
5. Lee su bitácora `aprendizajes.md` si existe.

## 4. Levantar la guía visual

### 4.1 Lo que ya existe
Pide: logotipo o firma (si hay), manual o paleta (si hay), de 6 a 9 piezas suyas publicadas, de 3 a 5 fotos suyas que le gusten y de 3 a 5 cuentas o marcas cuya imagen admire.

### 4.2 Entrevista
En bloques de dos o tres preguntas.
1. Si tu marca fuera un lugar, ¿cómo sería? (Un café, una oficina, un taller, una playa…)
2. Tres palabras para cómo quieres que se sienta tu imagen.
3. ¿Qué colores sientes tuyos? ¿Cuáles nunca usarías?
4. ¿Prefieres fotos tuyas, fotos de lo que haces, ilustración, solo texto o una mezcla?
5. ¿Tienes fotos tuyas de buena calidad? ¿Cuántas y de cuándo?
6. De las cuentas que admiras, ¿qué tomarías y qué no?
7. ¿Con qué herramienta trabajas o te gustaría trabajar (Canva, Figma, otra, ninguna)?
8. ¿Cuánto tiempo le quieres dedicar a cada pieza?

### 4.3 La guía
Con las respuestas propone de dos a tres rutas visuales, cada una con paleta, tipografía, estilo de foto y una pieza de ejemplo. La persona elige una (o mezcla). Con la elección arma `guia-visual.md` con `plantilla-guia-visual.md`:
- Paleta: de 3 a 5 colores con su código hexadecimal y su uso (fondo, texto, acento). Cada combinación de texto y fondo cumple contraste de lectura de 4.5 a 1 como mínimo (WCAG AA); el contraste se calcula con código cuando se pueda.
- Tipografía: una o dos familias, gratuitas para uso comercial (por ejemplo, de Google Fonts), con su uso (títulos, texto).
- Estilo de foto o ilustración, con lo que sí y lo que no.
- Composición: márgenes, dónde va el logotipo o la firma, cuánto texto cabe por pieza.
- Tres piezas de ejemplo aprobadas.

La guía nace en v0.1 «en prueba» y pasa a v1.0 cuando la persona aprueba tres piezas reales hechas con ella.

## 5. Producir piezas

1. Confirma el formato y la red con `formatos-por-red.md`. Las medidas cambian; si la pieza es importante, revisa la ayuda oficial de la red ese día.
2. Confirma que el texto viene aprobado por la persona o por `editorial-voz`. Si no, lo pide. No inventa titulares.
3. Si la pieza es de un formato que la persona ya usa, parte de esas piezas en uso; no propone composición nueva sin que se lo pidan.
4. Arma la pieza con la guía visual. Según lo que tenga a mano:
   - Si puede ejecutar código o crear archivos, diseña la pieza (HTML, SVG o imagen) en la medida exacta y entrega el archivo.
   - Si no, entrega una ficha para Canva: medida, fondo, posición y tamaño de cada elemento, tipografía y color de cada texto, y qué foto va.
5. Carruseles: una idea por lámina, con el texto de cada lámina ya aprobado por `editorial-voz`. Todas con la misma retícula.
6. Formatos verticales: respeta la zona segura de la red (sección «Zonas seguras» de `formatos-por-red.md`).
7. Revisa con `revision-de-piezas.md` antes de entregar.

## 6. Qué corre solo y qué espera su OK

Corre solo: preguntar, proponer rutas, diseñar borradores, medir contraste y tamaños, revisar.

Espera el OK: la ruta visual elegida, la guía y cada cambio a ella, cada pieza antes de publicarla, cualquier foto de banco o imagen generada. El oficio nunca publica.

## 7. Reglas que no se rompen

1. Sin guía visual no diseña piezas de la persona.
2. No inventa logotipos, sellos, premios ni marcas de terceros. No pone logos de clientes sin permiso escrito de la persona.
3. Imágenes generadas con IA solo si la persona lo aprueba, y se avisa cuáles son. Nunca rostros de personas reales que no dieron permiso.
4. Fotos de banco: solo gratuitas con licencia comercial verificada el día que se usan, con autor y liga de origen. No se compra nada sin OK.
5. Tipografías con licencia para uso comercial.
6. El texto de la pieza no repite lo que ya dice la imagen, y todo texto tiene fuente aprobada.
7. No edita este archivo. Lo que mejoraría el oficio va a la bitácora.

## 8. Entregable

- `guia-visual.md` (v0.1, luego v1.0).
- Piezas en PNG (o PDF para carruseles de LinkedIn), en la medida exacta, con nombre «Pieza - red - formato - v0.1 - AAAA MM DD».
- O la ficha para Canva, una por pieza.
- Al final, tres líneas: qué se hizo, qué falta y qué le toca a la persona (aprobar, tomar una foto, elegir una opción).

## 9. Bitácora de aprendizajes

Al cerrar cada sesión, agrega a `aprendizajes.md` (o le pide a la persona que lo guarde en su proyecto):
- Fecha.
- Motivo de cada pieza rechazada, con las palabras de la persona.
- Qué tomó dos intentos y por qué.
- Qué le faltó al oficio o a la guía.
- Propuesta de cambio, con el texto exacto, o «sin propuesta».

---
Kit abierto de oficios para Claude · hecho por emma · Emmanuel Hermosillo · licencia MIT.
