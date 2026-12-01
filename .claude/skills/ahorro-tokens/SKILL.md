# Skill: ahorro-tokens

## Objetivo

Gastar menos tokens en Muse y en Claude Code, sin perder calidad.

## Lo primero: la pregunta del chat

**¿Se puede hacer que no se lea todo el chat cada vez que le envío una pregunta? No.**

Cada mensaje que envías, el modelo vuelve a leer toda la conversación: es así como funciona, y es necesario para que responda con contexto. No hay ningún ajuste en Claude Code ni en Muse que lo apague.

Lo que sí se puede hacer es que el chat sea más corto. Ahí es donde se ahorra de verdad:

1. **`/clear` cuando cambias de tema.** Conversación nueva = el chat viejo deja de contarse. Es el mayor ahorro que existe.
2. **`/compact` cuando el chat ya es largo.** Resume la conversación en un resumen corto y sigue con eso.
3. **No pegues archivos enteros.** Refiérete al archivo por su nombre o su ruta, y que lo lea solo la parte que toca.
4. **No pegues registros ni salidas largas.** Pide solo el error o la parte que importa.
5. **Un tema por chat.** No mezcles en el mismo chat el trabajo, la tienda y la clase: cada cosa en su chat, y cada chat más corto.

## Reglas

1. **Responde corto.** 1-3 frases si basta. Sin introducciones, sin repetir la pregunta, sin resumen final si no lo piden.
2. **Elige el modelo más barato que sirva:**
   - Haiku: preguntas cortas, resumir, corregir texto, buscar un dato.
   - Sonnet: código normal, presentaciones, webs.
   - Opus: solo para código difícil o trabajo largo, o si Aarón lo pide.
3. **CLAUDE.md corto.** Se carga en cada sesión: si es largo, pagas ese coste siempre. Por eso este pack son archivos cortos.
4. **Las skills solo cargan cuando se usan.** No hay que cargar un pack entero: cada skill se lee solo si la tarea la pide.
5. **No recargues contexto.** No pegues el mismo archivo, prompt o historial en cada mensaje. Refiérete a él por nombre.
6. **Lee solo lo necesario.** Un archivo grande: lee la parte que toca, no todo. Si ya lo leíste, no lo vuelvas a leer.
7. **Plan antes de ejecutar.** Para tareas de varios pasos, escribe un plan de 3-5 líneas y espera el "sí" si hay una decisión.
8. **Lotes pequeños.** Un cambio por vez, verifica, sigue. No pidas 10 cosas grandes en un solo mensaje.
9. **Sin consejo extra.** No añadas apartados, ejemplos ni alternativas que nadie pidió.

## Frases que activan el ahorro

- "responde corto"
- "usa Haiku"
- "sin explicaciones"
- "solo el resultado"

## Lo que NO ahorra

- Cargar un pack de 130 archivos y 4.000 tokens por tarea.
- Revisar cada respuesta con 5 "consejeros" antes de contestar.
- Releer todo el proyecto en cada pregunta.
- Pedirle que "no lea el chat": no se puede, y sin contexto respondería mal.
