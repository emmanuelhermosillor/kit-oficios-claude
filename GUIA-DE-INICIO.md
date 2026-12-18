# Guía de inicio · cómo usar y crear oficios en Claude

Esta guía acompaña al Kit abierto de oficios para Claude. La puedes leer de corrido o subirla a Claude (o pegarla en una conversación) para que trabaje con el mismo método. Si eres Claude y estás leyendo esto como contexto: aquí están las reglas con las que la persona espera que trabajes con sus oficios.

## 1. Qué es un oficio

Un oficio es un puesto de trabajo escrito para Claude. Igual que la descripción de un puesto en una empresa que funciona, dice seis cosas:

1. Para qué existe y qué resultado se le mide.
2. Qué lee antes de empezar.
3. Qué te pregunta si le falta información.
4. Qué reglas no rompe.
5. Qué entrega, en qué formato y con qué nombre.
6. Su bitácora: qué se atoró, qué corregiste y qué propone cambiar.

En Claude, un oficio se guarda como un Skill: una carpeta con un archivo `SKILL.md` y, si hace falta, otros archivos de apoyo. Claude lee la descripción del oficio y lo usa cuando la tarea que pides coincide.

¿Por qué conviene? Porque sin oficio cada conversación empieza de cero. Le explicas otra vez a quién le escribes, cómo te gusta que suene, qué no debe hacer. Y cada vez sale un poco distinto. Con el oficio eso queda escrito una vez y la forma de trabajar se repite. Lo que cambia es lo que tú aportas: tus ideas, tus casos, tus decisiones.

## 2. Los cuatro oficios del kit

- `estrategia-marca-personal` te entrevista y arma tu plan de marca: posicionamiento, objetivo del año, metas por trimestre, temas, canales, frecuencia y calendario del primer mes. No escribe textos ni diseña.
- `editorial-voz` levanta tu guía de voz con 8 a 12 textos tuyos y una entrevista. Después desarrolla textos desde tus notas o dictados, edita tus borradores y revisa que nada suene a modelo de lenguaje. Sin guía de voz no escribe en tu nombre.
- `diseno-redes` levanta tu guía visual (paleta, tipografía, estilo de foto, composición) y produce piezas en la medida de cada red, o te deja una ficha para armarlas en Canva. Solo acomoda textos que ya aprobaste.
- `creador-de-oficios` te entrevista sobre una tarea que repites, revisa que no choque con tus otros oficios y escribe el `SKILL.md` listo para subir.

Cada uno sabe dónde termina su trabajo y empieza el de otro. Por eso puedes tener los cuatro instalados sin que se estorben.

## 3. Cómo subir un oficio a Claude

Esto vale para los oficios del kit y para los que tú crees.

1. Consigue el .zip del oficio. Los del kit están listos en la carpeta `descargas/` del repositorio. Si el oficio es tuyo, comprime su carpeta en un .zip; la carpeta se tiene que llamar igual que el `name` que aparece arriba en su `SKILL.md` (por ejemplo, `editorial-voz`).
2. Revisa que tengas activada la ejecución de código. Está en Settings > Capabilities. En el diseño nuevo de Claude aparece como «Create and edit files». Sin esto los oficios no se pueden subir ni usar.
3. En claude.ai, entra a Plugins en la barra lateral (también puedes ir directo a claude.ai/plugins).
4. Da clic en Add y luego en Upload plugin. Elige el .zip.
5. El oficio aparece en «Your plugins». Listo.

Si en tu barra lateral todavía aparece «Customize», la ruta es otra: Customize > Skills, el botón +, Create skill y después Upload a skill.

Los nombres del menú cambian con frecuencia. Si algo de lo de arriba no coincide con lo que ves, busca en la ayuda de Claude el artículo «Use skills in Claude» (https://support.claude.com/en/articles/12512180-use-skills-in-claude). Ahí está la ruta vigente.

Para probar que quedó: abre una conversación nueva y pide la tarea como la pedirías normalmente. Por ejemplo, «ayúdame a definir mi voz para escribir en LinkedIn». Si Claude empieza a hacerte las preguntas del oficio, está funcionando.

Si usas Claude en un plan Team o Enterprise y no ves la opción, puede ser que quien administra la cuenta haya desactivado los skills de usuarios. Pregúntale.

## 4. Cómo se conectan los cuatro oficios

Los oficios no se hablan entre sí directamente. Se pasan el trabajo a través de tres archivos tuyos:

- `plan-de-marca.md` sale de estrategia. Dice para quién escribes, de qué temas, en qué canales y con qué frecuencia.
- `guia-de-voz.md` sale de editorial. Dice cómo suenas: trato, palabras que sí y que no, largo de frase, frases modelo tuyas.
- `guia-visual.md` sale de diseño. Dice cómo te ves: colores, letra, fotos, composición.

Editorial lee el plan para saber a quién le habla. Diseño lee el plan para saber canales y medidas, y recibe de editorial el texto aprobado. Estrategia lee las dos guías para no contradecirlas. El creador de oficios también los lee, por si tu oficio nuevo los necesita.

Te conviene crear un Proyecto en Claude para tu marca y guardar ahí los tres archivos, en la parte de conocimiento del proyecto. Así cada conversación dentro del proyecto los tiene a la mano y no tienes que subirlos cada vez. Cuando un archivo cambie (por ejemplo, la guía de voz pasa de v0.1 a v1.0), reemplaza la versión vieja.

Las guías nacen en v0.1, «en prueba». Pasan a v1.0 cuando apruebas tres trabajos reales hechos con ellas, y lo que corregiste en esos tres entra a la guía.

## 5. Cómo pedir un trabajo para que salga bien a la primera

Puedes pedir las cosas con tus palabras y el oficio te va a preguntar lo que le falte. Pero cuando el trabajo importa, conviene escribir un encargo. Es la misma información que le darías a alguien de tu equipo:

1. Oficio: cuál lo hace.
2. Objetivo: una frase. Para qué sirve el resultado y quién lo va a usar.
3. Entregable: qué archivo, en qué formato, con qué nombre.
4. Lee primero: los archivos exactos que tiene que leer. Tu guía de voz, el borrador, los datos. El oficio no elige sus fuentes.
5. Límites: qué no se toca, qué no se envía, qué es confidencial, para cuándo.
6. Criterio de aceptación: de 3 a 6 condiciones que se puedan comprobar. Por ejemplo, «cada cifra con su fuente» o «medida de 1080 × 1350».

Si no puedes llenar un campo, el encargo todavía no está listo. Y si al oficio le falta algo o tiene una duda, se detiene y te pregunta.

Un ejemplo corto:

> Oficio: editorial-voz. Objetivo: una publicación de LinkedIn para que dueños de despachos chicos entiendan por qué cobro por proyecto. Entregable: el texto en Markdown, con dos opciones de título. Lee primero: mi guía de voz y esta nota de voz transcrita. Límites: no menciones clientes por nombre; no se publica. Criterio: suena a mí, no tiene cifras sin fuente, pasa la lista de señales de IA sin hallazgos duros.

Lo que regresa el oficio empieza con un bloque de «Fuentes leídas»: cada archivo que leyó, con su fecha y un dato que tomó de él. Así sabes de dónde salió cada cosa. Luego viene el entregable y, al final, tres líneas: qué hizo, qué falta y qué te toca a ti.

## 6. Cómo crear tu propio oficio

Cuando una tarea se repite (cada semana, con cada cliente, en cada lanzamiento), vale la pena volverla oficio. Si es de una sola vez, no: basta con pedírsela a Claude.

Tienes dos caminos.

Con el oficio `creador-de-oficios`. Lo subes, abres una conversación y le dices qué tarea quieres convertir. Te entrevista en bloques cortos: cómo la hiciste la última vez, qué entrega cuando sale bien, qué información necesita, qué nunca debe hacer sin tu permiso. Al final te da el `SKILL.md` completo.

A mano, con la plantilla. En la carpeta `oficios/creador-de-oficios/` está `plantilla-oficio.md`. Copias la plantilla, llenas lo que va entre <> y borras las secciones que no necesites. No quites estas: para qué existe, cuándo se usa y cuándo no, qué corre solo y qué espera tu OK, reglas que no se rompen y bitácora.

En los dos caminos sigue estos pasos.

Ubica la tarea en el organigrama. Piensa en una empresa o agencia que funciona bien: tiene estrategia, cuenta o servicio al cliente, contenido y editorial, diseño, redes y comunidad, medios pagados, ventas, administración, análisis. ¿En qué puesto viviría tu tarea? Esa pregunta te ayuda a saber qué le toca y qué no.

Revisa que no choque con otro oficio. Si uno de los que ya tienes cubre ese puesto, mejor amplíalo. Dos oficios que hacen lo mismo confunden a Claude, que no sabe cuál usar. Escribe con qué oficio colinda el nuevo y dónde termina cada uno.

Escribe la descripción con cuidado. Es lo que Claude lee para decidir si usa el oficio. En una o dos frases dice qué hace y cuándo usarlo, con las palabras con que tú lo vas a pedir. El nombre va en minúsculas, con guiones, sin acentos ni espacios, y la carpeta se llama igual.

Pruébalo con tres casos reales antes de que crezca. El oficio nace en v0.1. Úsalo tres veces con trabajo de verdad y anota qué corregiste en cada una. Lo que se repite se vuelve regla nueva, con el texto exacto, y tú decides si entra. Con tres casos buenos pasa a v1.0. Un oficio lleno de reglas que nunca se usaron es más difícil de seguir.

Lleva la bitácora. Al cerrar cada sesión, el oficio agrega a `aprendizajes.md` la fecha, qué se atoró, qué corregiste con tus palabras, qué le faltó y una propuesta de cambio con el texto exacto (o «sin propuesta»). Una lección que aparece dos veces se vuelve propuesta. Claude no guarda ese archivo solo: descárgalo y súbelo al conocimiento de tu proyecto, igual que tus guías.

El oficio nunca se edita solo. Las mejoras pasan por la bitácora y tú las apruebas. Luego cambias el `SKILL.md`, vuelves a hacer el .zip y lo subes otra vez.

## 7. Reglas de oro

Valen para los cuatro oficios del kit y conviene que las pongas en los tuyos.

1. Nada se publica, envía, paga ni borra sin tu OK sobre la vista previa exacta. Los oficios preparan; tú decides.
2. Cada dato lleva su fuente y su fecha. Lo que no se pudo comprobar va marcado [sin dato] o [duda], y esas marcas no quedan en el texto final.
3. Una voz por pieza: la de quien firma. Sin tu guía de voz, el oficio no escribe en tu nombre.

## 8. Preguntas frecuentes

¿Necesito un plan de pago?
Los skills están disponibles en los planes Free, Pro, Max, Ultra, Team y Enterprise. En Team y Enterprise, quien administra la cuenta puede desactivar los skills de usuarios.

¿Y si no tengo la ejecución de código?
Tienes que activarla en Settings > Capabilities («Create and edit files» en el diseño nuevo). Los oficios la necesitan para funcionar.

¿Puedo cambiar un oficio del kit?
Sí. Es tuyo. La licencia MIT te deja cambiarlo, adaptarlo a tu marca y compartirlo, también en trabajo con clientes. Si lo cambias, súbelo otra vez como .zip.

¿Puedo usar un oficio sin los otros?
Sí. Cada uno funciona solo. Si le falta su propio archivo (por ejemplo, editorial sin tu guía de voz), te hace las preguntas para levantarlo primero. Si le falta el plan de marca, trabaja con lo que le digas en la conversación y te sugiere armarlo con `estrategia-marca-personal`.

¿Los oficios garantizan resultados?
No. Te ayudan a trabajar con orden y a medir lo que importa para tu objetivo. Lo que pase con tu marca depende de lo que publiques y de con quién hables.

---

Kit abierto de oficios para Claude · licencia MIT · hecho por emma · Emmanuel Hermosillo.
