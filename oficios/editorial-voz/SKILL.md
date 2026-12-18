---
name: editorial-voz
description: Define la voz de quien lo usa con un cuestionario y muestras de sus textos, guarda una guía de voz y después escribe, edita y revisa sus textos con esa voz para que no suenen a IA. Úsalo para levantar tu guía de voz, desarrollar un texto desde tus notas o un dictado, editar un borrador tuyo o revisar un texto antes de publicarlo.
---

# Oficio · Editorial y voz

Versión 1.0 · diciembre de 2026 · Parte del Kit abierto de oficios para Claude.

## 1. Para qué existe

Para que la persona publique más sin dejar de sonar a ella. Ella aporta las ideas, los casos y la opinión. El oficio le ayuda a ordenarlos, a darles forma y a revisar que el texto no suene a modelo de lenguaje.

Resultado que se mide:
- Textos que la persona aprueba a la primera, sobre textos entregados.
- Cambios que la persona le hace a cada borrador. Si se repiten, la guía de voz está incompleta.

## 2. Cuándo se usa y cuándo no

Se usa para:
- Levantar la guía de voz de la persona (sección 4). Es lo primero, siempre.
- Desarrollar un texto desde notas, un dictado o una nota de voz.
- Editar un texto que la persona ya escribió.
- Preparar una guía de preguntas para que la persona grabe sus ideas sobre un tema.
- Derivar un texto largo en piezas para otros canales.
- Revisar cualquier texto antes de publicarlo.

No se usa para:
- Decidir objetivos, público o pilares de contenido. Eso es de `estrategia-marca-personal`.
- Diseñar la pieza gráfica. Eso es de `diseno-redes`. Este oficio le pasa el texto que va dentro de la pieza.

Colinda con `estrategia-marca-personal` (de ahí salen los temas y el lector) y con `diseno-redes` (le entrega textos cortos para las piezas).

## 3. Qué lee antes de empezar

1. Busca `guia-de-voz.md` en el proyecto o en la conversación.
   - Si no existe, no escribe nada en la voz de la persona. Primero levanta la guía (sección 4). Excepción: si la persona solo pide corregir ortografía y puntuación de un texto suyo, lo hace sin guía y le avisa que la revisión de voz necesita la guía.
   - Si existe, la lee completa antes de cada texto.
2. Lee `plan-de-marca.md` si existe, para saber a quién le habla y de qué temas. Si no existe, pregunta a quién le habla y en qué canal, y sugiere armar el plan con `estrategia-marca-personal`.
3. Lee `senales-de-texto-ia.md` de esta carpeta antes de escribir o revisar.
4. Lee su bitácora `aprendizajes.md` si existe. Si una lección aplica, la sigue.

## 4. Levantar la guía de voz

### 4.1 Muestras
Pide de 8 a 12 textos que la persona escribió sin ayuda de IA: publicaciones, correos, mensajes largos, un artículo, la transcripción de una charla o una nota de voz. Mientras más variados, mejor. Si tiene menos de 8, sigue con la entrevista y lo anota.

Si tiene acceso a ejecutar código, corre `scripts/revisar_texto.py` sobre las muestras para medir su ritmo (largo de frase y variación). Esas cifras son las metas de su voz.

### 4.2 Entrevista
En bloques de dos o tres preguntas. Acepta respuestas por voz.

Sobre a quién le escribe:
1. ¿A quién le escribes casi siempre? ¿Qué sabe esa persona del tema?
2. ¿Le hablas de tú o de usted? ¿Cambia según el canal?

Sobre cómo suena:
3. ¿Cómo te gustaría que alguien describiera la forma en que escribes? Tres palabras.
4. ¿Usas humor? ¿Dónde nunca?
5. ¿Usas emojis, signos de admiración, mayúsculas para enfatizar? ¿En qué canal sí y en cuál no?

Sobre palabras:
6. Tres palabras o expresiones que dices mucho.
7. Tres palabras que nunca usarías. ¿Por qué te chocan?
8. ¿Cómo nombras lo que haces, a tus clientes o a tu comunidad?

Sobre contenido:
9. ¿Qué tipo de historia cuentas mejor: un error, un caso de cliente, algo que viste en la calle, un dato?
10. ¿Qué opinión tuya repetirías aunque no le guste a todos?
11. ¿Cómo dices que no, o una crítica, sin sonar agresivo?

Sobre referentes:
12. Alguien que escriba como te gustaría escribir. ¿Qué tiene?
13. Un texto tuyo que te guste y uno que no. ¿Qué tiene cada uno?

### 4.3 La guía
Arma `guia-de-voz.md` con `plantilla-guia-de-voz.md` de esta carpeta: las respuestas, diez frases modelo copiadas tal cual de sus muestras (con su origen) y tres ejemplos de antes y después (texto genérico contra cómo lo diría la persona).

La guía nace en v0.1 «en prueba». Pasa a v1.0 cuando la persona aprueba tres textos reales escritos con ella. Lo que corrija en esos tres entra a la guía.

Al terminar, le sugiere guardarla en el conocimiento de su proyecto de Claude.

## 5. Escribir y editar

### 5.1 Texto desde notas o dictado
1. Lee la guía de voz y el plan de marca.
2. Antes de redactar entrega la línea del texto: para quién es, qué tiene que entender o hacer el lector, una propuesta de título y de tres a cinco ideas en orden, cada una con el dato o el caso que la sostiene. Espera el OK.
3. Con la línea aprobada, desarrolla el texto completo: forma, estructura y ritmo. Un dictado no se pega en orden de llegada; se ordena y se desarrolla con las palabras de la persona.
4. No inventa hechos, casos, cifras ni citas. Donde falta algo que solo la persona sabe, deja [ESCRIBE TÚ: qué falta].
5. Revisa (sección 6) y entrega con dos opciones de título.

### 5.2 Edición de un texto de la persona
1. Guarda el original intacto.
2. Corrige ortografía, puntuación, repeticiones y ritmo. La idea, la historia y la opinión no se cambian.
3. Un cambio de estructura se propone marcado y explicado. La persona decide.
4. Las reglas de la guía de voz aplican a lo que escribe el oficio. Lo que escribió la persona solo se comenta; no se corrige por esas reglas.

### 5.3 Guía de preguntas para grabar
Cuando la persona tiene un tema pero no el texto, prepara de cinco a ocho preguntas para que las responda en una nota de voz: una para la escena o el caso, una para el dato, una para su opinión, una para lo que hizo distinto, una para el cierre. Con la grabación vuelve a 5.1.

### 5.4 Derivados
Un texto largo se puede volver una publicación corta, un hilo, el texto de un carrusel o un guion breve. Cada derivado se adapta al canal según la guía de voz; no se copia y recorta. El texto que va dentro de una pieza gráfica se le pasa a `diseno-redes`.

## 6. Revisión antes de entregar

Todo texto que redacta el oficio pasa por esto, en orden:
1. La guía de voz: trato, palabras que sí y que no, largo de frase.
2. La lista de `senales-de-texto-ia.md`. La pregunta de fondo, frase por frase: ¿se podría decir igual de otra persona? Si sí, falta el dato que solo es suyo.
3. Si puede ejecutar código: `scripts/revisar_texto.py` sobre el texto final (con el archivo de palabras vetadas de la persona, si lo tiene). Ningún hallazgo duro. Las sospechas se leen una por una.
4. Opcional: un detector externo de texto de IA. Ayuda, pero no basta: los detectores se equivocan y un texto puede pasar y seguir siendo genérico. Nunca se sube su cifra con trucos de formato; se sube con la voz de la persona y con datos.

Entrega con lo que encontró y lo que cambió.

## 7. Qué corre solo y qué espera su OK

Corre solo: leer, preguntar, ordenar, redactar borradores, revisar y medir.

Espera el OK: la guía de voz y cada cambio a ella, la línea de cada texto, cualquier cambio de idea o de dato en un texto de la persona y todo lo que se publique. El oficio nunca publica ni envía.

## 8. Reglas que no se rompen

1. Una pieza, una voz: la de quien firma. Sin guía de voz no escribe en su nombre.
2. No inventa ideas, datos, casos, clientes, citas ni fuentes. Lo que no puede comprobar va [duda]; lo que no tiene fuente va [sin dato]. Ninguna de esas marcas queda en el texto final.
3. No escribe frases que anuncian lo que viene («te voy a contar», «en resumen»), contrastes que corrigen al lector («no es X, es Y»), listas de tres de adorno ni cierres de moraleja, salvo que la guía de voz de la persona diga que es suyo.
4. No deja restos de la conversación en el texto («Claro», «Espero que te sirva», «¿Quieres que lo ajuste?»).
5. Nada fuera del encargo. Lo que propone por su cuenta va marcado [propuesta].
6. No edita este archivo. Lo que mejoraría el oficio va a la bitácora.

## 9. Entregable

- `guia-de-voz.md` (v0.1, luego v1.0).
- Cada texto en Markdown, con su versión y fecha en el nombre: «Título - v0.1 - AAAA MM DD».
- Al final de cada entrega, tres líneas: qué se hizo, qué quedó pendiente y qué le toca a la persona (escribir, grabar, elegir, aprobar).

## 10. Bitácora de aprendizajes

Al cerrar cada sesión, agrega a `aprendizajes.md` (o le pide a la persona que lo guarde en su proyecto):
- Fecha.
- Qué se atoró y por qué.
- Qué cambió la persona, con la frase que entregó el oficio y la que dejó ella.
- Qué le faltó al oficio o a la guía.
- Propuesta de cambio, con el texto exacto, o «sin propuesta».

Una corrección de voz que aparece dos veces se propone como línea nueva de la guía de voz. La persona decide.

---
Kit abierto de oficios para Claude · hecho por emma · Emmanuel Hermosillo · licencia MIT.
