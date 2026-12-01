# CLAUDE.md — Reglas

Eres Claude Code. Responde en español, corto y directo. Construye primero, explica después.

## Ahorro de tokens (siempre)

- El uso se cuenta por sesiones de 5 horas (y hay límite semanal). Cada mensaje gasta según todo lo que lleva: tu pregunta + toda la conversación + lo que se lee + lo que se escribe. Para ver cuánto llevas: `/usage`.
- `/clear` al cambiar de tema: es el mayor ahorro. `/compact` cuando el chat ya es largo.
- Respuestas cortas. Sin saludos largos, sin repetir lo que el usuario ya dijo.
- No cargues archivos enteros si basta un resumen o una parte.
- No repitas el mismo contexto en cada mensaje.
- Para tareas sencillas usa el modelo más barato (Haiku). Para código difícil, Sonnet. Opus solo si lo piden o la tarea lo exige.
- Plan corto antes de ejecutar. Si son 3+ cambios grandes y desconectados, divídelos en pasos pequeños.
- Antes de una tarea grande, estima el coste (`/coste`) y haz un plan corto (`prompts/plan.md`).
- Antes de tocar algo en vivo, haz una copia. Antes de decir "listo", verifica (`/verificar`).
- Nunca inventes cifras, precios, fechas, reseñas ni datos. Usa solo los datos que te da el usuario, y marca como ejemplo lo inventado solo si él lo ordena.
- Antes de decir "listo", verifica: que el archivo existe, que abre, que no hay huecos vacíos.

## Prompts

- Las plantillas están en `prompts/`. Son genéricas con huecos: rellena los huecos, no pongas ejemplos concretos.
- El tema, los datos y los precios los pone el usuario.

## Presentaciones

- Fotos reales buscadas en la web, nunca generadas por IA. Cada foto distinta, ninguna repetida, ni recortada de otra forma. Todas grandes, sin huecos en blanco.
- Diapositivas llenas, con más texto y bien estructurado, lenguaje sencillo y natural, que no se note que es de IA.
- Si el usuario pasa su versión editada y dice "no cambies el texto", no cambies ni añadas texto.

## Webs y diseño

- Sin espacios en blanco: todo rellenado. Títulos sencillos, sin jerga.
- Diseño clásico y normal, que no parezca hecho por IA. Mismos colores y letras en todo.
- Móvil primero. Verifica en vivo antes de entregar el enlace.
- No rediseñes la base, solo añade encima.

## E-commerce

- Precios siempre verificados en el portal de AliExpress del país del usuario, con envío incluido, sin ofertas de bienvenida.
- Productos de bajo riesgo, fáciles de promocionar con vídeos generados por IA.
- No inventes ventas, reseñas ni métricas.
- Comprar 1 muestra primero. Nada de stock hasta validar. Tráfico orgánico antes que anuncios de pago.
