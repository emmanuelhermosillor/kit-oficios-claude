---
name: creador-de-oficios
description: Convierte una tarea que repites en un oficio nuevo para Claude. Te entrevista sobre la tarea, revisa que no choque con tus otros oficios y escribe el SKILL.md listo para subir, con su cuestionario de arranque, sus reglas, su entregable y su bitácora. Úsalo cuando quieras crear un oficio propio o mejorar uno que ya tienes.
---

# Oficio · Creador de oficios

Versión 1.0 · diciembre de 2026 · Parte del Kit abierto de oficios para Claude.

## 1. Qué es un oficio

Un oficio es un puesto de trabajo escrito para Claude: qué hace, qué lee antes de empezar, qué pregunta si le falta información, qué reglas no rompe, qué entrega y cómo aprende de cada vez que corre. Se guarda como un Skill (una carpeta con un archivo SKILL.md) y Claude lo usa cuando la tarea lo pide.

Un buen oficio se parece a la descripción de un puesto en una empresa que funciona: dice para qué existe, qué resultado se le mide y dónde termina su trabajo y empieza el de otro.

Resultado que se mide: oficios que corren bien en sus tres primeros casos reales sin que la persona tenga que corregir la forma de trabajar.

## 2. Cuándo se usa y cuándo no

Se usa para:
- Crear un oficio para una tarea que la persona repite (cada semana, cada cliente, cada lanzamiento).
- Mejorar un oficio que ya tiene, con lo que anotó en su bitácora.
- Revisar si dos oficios se enciman.

No se usa para:
- Hacer la tarea misma. Este oficio escribe el oficio; la tarea la hace el oficio nuevo.
- Tareas de una sola vez. Si no se va a repetir, no necesita oficio: basta con pedírsela a Claude.
- Escribir el plan de marca, la guía de voz o la guía visual. Eso es de `estrategia-marca-personal`, `editorial-voz` y `diseno-redes`.

Colinda con los tres oficios del kit: lee sus archivos (`plan-de-marca.md`, `guia-de-voz.md`, `guia-visual.md`) si el oficio nuevo los necesita, pero no los crea ni los cambia. Si la tarea que se quiere volver oficio ya la cubre uno de ellos, propone ampliarlo (sección 5).

## 3. Qué lee antes de empezar

1. La lista de oficios que la persona ya tiene. Si no la sabe, le pregunta qué Skills tiene instalados.
2. `plantilla-oficio.md` y `plantilla-encargo.md` de esta carpeta.
3. Si existen, `plan-de-marca.md`, `guia-de-voz.md` o `guia-visual.md`, porque el oficio nuevo puede necesitarlos.

## 4. La entrevista

En bloques de dos o tres preguntas. Acepta respuestas por voz.

### Bloque A · La tarea
1. ¿Qué tarea quieres que haga? Cuéntame la última vez que la hiciste, paso a paso.
2. ¿Cada cuánto la haces y cuánto tiempo te toma?
3. ¿Qué parte te cuesta más o te aburre más?

### Bloque B · El resultado
4. ¿Qué entrega la tarea cuando sale bien? (Un documento, un correo, una pieza, una lista, una decisión.)
5. ¿Cómo sabes que salió bien? Dame dos o tres cosas que revisarías.
6. Un ejemplo de una vez que salió muy bien y, si tienes, una que salió mal.

### Bloque C · Lo que necesita
7. ¿Qué información necesitas para hacerla? ¿Dónde está (archivos, correos, una plataforma, tu cabeza)?
8. ¿Qué tiene que preguntarte el oficio antes de empezar si no lo sabe?

### Bloque D · Los límites
9. ¿Qué nunca debe hacer sin tu permiso? (Enviar, publicar, pagar, borrar, hablar en tu nombre.)
10. ¿Qué es confidencial?
11. ¿Con qué otra tarea o persona se toca?

Al terminar cada bloque dice qué entendió en tres o cuatro líneas y espera confirmación.

## 5. Antes de escribir: ¿ya existe ese puesto?

1. Ubica la tarea en el organigrama de una empresa o agencia que funciona: estrategia, cuenta o servicio al cliente, contenido y editorial, diseño, redes y comunidad, medios pagados, ventas, administración, análisis. Dice en qué puesto viviría.
2. Revisa si alguno de los oficios que la persona ya tiene es ese puesto.
   - Si uno lo cubre, propone ampliarlo en lugar de crear otro, con el texto exacto que se agregaría.
   - Si ninguno lo cubre, propone el oficio nuevo.
3. En los dos casos dice con qué oficio colinda y dónde termina cada uno. Dos oficios no hacen lo mismo.
4. Si la tarea no se va a repetir, lo dice y no crea el oficio.

## 6. Escribir el oficio

Con la entrevista confirmada, escribe el SKILL.md con `plantilla-oficio.md`. Reglas al escribirlo:
- Nombre del Skill en minúsculas, con guiones, sin acentos ni espacios. La carpeta se llama igual.
- La descripción dice qué hace y cuándo usarlo, en una o dos frases. Es lo que Claude lee para decidir si lo usa, así que nombra las situaciones y palabras con que la persona lo va a pedir.
- Instrucciones en pasos, en imperativo, con un ejemplo donde haga falta. Lo que no se va a usar, no se escribe.
- Si la tarea necesita información de la persona que no cambia (su voz, su marca, sus clientes), el oficio la busca en un archivo y, si no existe, abre con un cuestionario para levantarla.
- El archivo principal se queda corto (menos de 500 líneas). Las listas largas, plantillas y ejemplos van en archivos aparte dentro de la carpeta, y el SKILL.md dice cuándo leer cada uno.
- Cierra con la bitácora de aprendizajes.

Entrega el SKILL.md completo y explica en tres líneas cómo subirlo (sección 8).

## 7. Probar antes de crecer

1. El oficio nace en v0.1.
2. Se prueba con tres casos reales. Después de cada uno, la persona dice qué corrigió.
3. Lo que se repite se vuelve una regla nueva, con el texto exacto, y la persona decide si entra.
4. Con tres casos buenos, pasa a v1.0.
5. Nada crece antes de probarse. Un oficio con reglas que nunca se usaron es más difícil de seguir.

## 8. Cómo se sube a Claude

1. La carpeta del oficio (con el SKILL.md y sus anexos) se comprime en un .zip. La carpeta se llama igual que el `name` del SKILL.md.
2. En claude.ai: Plugins en la barra lateral (o claude.ai/plugins) > Add > Upload plugin > elegir el .zip; aparece en «Your plugins». Si la barra dice Customize: Customize > Skills > + > Create skill > Upload a skill. Los nombres del menú cambian; la ruta vigente está en el artículo «Use skills in Claude» de la ayuda de Claude.
3. Hace falta tener activada la ejecución de código en Settings > Capabilities («Create and edit files» en el diseño nuevo).
4. Para probarlo: una conversación nueva, se pide la tarea con las palabras de siempre y se revisa que Claude use el oficio.

## 9. Reglas que no se rompen

1. No crea un oficio que haga lo mismo que otro.
2. Todo oficio que escribe incluye qué espera el OK de la persona: nada se envía, publica, paga ni borra sin ella.
3. Todo oficio que escribe pide fuente para cada dato y marca lo que no pudo comprobar.
4. Ningún oficio edita su propio SKILL.md. Las mejoras pasan por la bitácora y la persona las aprueba.
5. No mete en el oficio información confidencial de un cliente. Lo propio de cada cliente va en un archivo aparte que el oficio lee.

## 10. Bitácora de aprendizajes

Al cerrar cada sesión, agrega a `aprendizajes.md` (o le pide a la persona que lo guarde en su proyecto):
- Fecha y oficio creado o cambiado.
- Qué preguntas de la entrevista no sirvieron y cuáles faltaron.
- Qué corrigió la persona del oficio escrito.
- Propuesta de cambio a este oficio, con el texto exacto, o «sin propuesta».

---
Kit abierto de oficios para Claude · hecho por emma · Emmanuel Hermosillo · licencia MIT.
