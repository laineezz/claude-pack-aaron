# Skill: ahorro-tokens

## Objetivo

Gastar menos tokens y menos uso en Muse y en Claude Code, sin perder calidad.

## Lo primero: la pregunta del chat

**¿Se puede hacer que no se lea todo el chat cada vez que le envío una pregunta? No.**

Cada mensaje que envías, el modelo vuelve a leer toda la conversación: es así como funciona, y es necesario para que responda con contexto. No hay ningún ajuste en Claude Code ni en Muse que lo apague.

Lo que sí se puede hacer es que el chat sea más corto. Ahí es donde se ahorra de verdad.

## El límite de 5 horas

- Claude cuenta el uso por sesiones de 5 horas (y además hay un límite semanal).
- Cada mensaje gasta según todo lo que lleva: tu pregunta + toda la conversación + lo que el modelo lee + lo que escribe.
- Cuando se acaba el uso de la sesión, toca esperar a la siguiente. Por eso conviene gastar poco por mensaje.
- Para ver cuánto llevas gastado: escribe `/usage` en Claude Code.
- Si te corta a mitad de un trabajo largo, divide el trabajo en partes y haz una parte por sesión, guardando cada parte antes de seguir.
- Plugin que ayuda con esto: Headroom (ver `plugins-recomendados.md`): te dice antes de empezar si te queda uso de la sesión.

## Qué gasta más

- Las conversaciones largas: cada mensaje reenvía todo el chat.
- Pegar archivos o registros enteros en el chat.
- Que lea todo el proyecto en cada pregunta.
- Usar el modelo caro (Opus) para cosas fáciles.
- Bucles largos de agente y pedirle que "piense mucho" sin necesidad.
- Pedir 10 cosas grandes en un solo mensaje.

## Qué gasta menos

1. **`/clear` al cambiar de tema.** Conversación nueva = el chat viejo deja de contarse. Es el mayor ahorro que existe.
2. **`/compact` cuando el chat ya es largo.** Resume la conversación en un resumen corto y sigue con eso.
3. **El modelo más barato que sirva:** Haiku para lo fácil, Sonnet para lo normal, Opus solo si hace falta.
4. **CLAUDE.md corto.** Se carga en cada sesión: si es largo, pagas ese coste siempre.
5. **Las skills solo cargan cuando se usan.** Por eso este pack son archivos cortos y separados, no un solo archivo enorme.
6. **No pegar archivos enteros.** Refiérete al archivo por su nombre o su ruta, y que lea solo la parte que toca.
7. **No pegar registros ni salidas largas.** Pide solo el error o la parte que importa.
8. **Un tema por chat.** No mezcles en el mismo chat el trabajo, la tienda y la clase: cada cosa en su chat, y cada chat más corto.
9. **Un cambio por vez.** Hazlo, verifica, sigue. No pidas 10 cosas grandes de golpe.
10. **Respuestas cortas.** Sin introducciones, sin repetir la pregunta, sin resumen final si no lo piden.

## Frases que activan el ahorro

- "responde corto"
- "usa Haiku"
- "sin explicaciones"
- "solo el resultado"
- "/clear" y "/compact"

## Lo que NO ahorra

- Cargar un pack de 130 archivos y 4.000 tokens por tarea.
- Revisar cada respuesta con 5 "consejeros" antes de contestar.
- Releer todo el proyecto en cada pregunta.
- Pedirle que "no lea el chat": no se puede, y sin contexto respondería mal.
- Repetir la misma pregunta con otras palabras para ver si cambia la respuesta.
