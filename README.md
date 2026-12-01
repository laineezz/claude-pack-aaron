# claude-pack-aaron

Pack pequeño y limpio para Claude Code.
Para presentaciones, webs, diseño y e-commerce, gastando pocos tokens.

**No es una copia de claude-power-pack.** Ese repo tiene 102 MB y 4.436 archivos, y carga 800-4.000 tokens por tarea solo con sus reglas. Este pack son archivos cortos. No trae scripts, ni hooks, ni nada que se ejecute solo.

## Qué hay dentro

| Carpeta / archivo | Para qué |
| --- | --- |
| `CLAUDE.md` | Reglas que Claude Code lee en cada proyecto |
| `prompts/` | Plantillas genéricas con huecos, listas para rellenar y pegar |
| `prompts/ecommerce-producto.md` | Buscar productos ganadores |
| `prompts/ecommerce-anuncio.md` | Guion y post de un producto |
| `prompts/presentacion.md` | Encargo de presentación |
| `prompts/web.md` | Encargo de web o cambio en una web |
| `prompts/imagen.md` | Crear un prompt visual en inglés |
| `prompts/plan.md` | Plan corto antes de una tarea grande |
| `.claude/skills/ahorro-tokens/SKILL.md` | Cómo gastar menos tokens en todo |
| `.claude/skills/presentaciones/SKILL.md` | Presentaciones de clase |
| `.claude/skills/webs/SKILL.md` | Webs |
| `.claude/skills/ecommerce/SKILL.md` | Tienda y dropshipping |
| `.claude/skills/prompts/SKILL.md` | Cómo crear y usar prompts |
| `.claude/skills/diseno/SKILL.md` | Diseño clásico, sin que parezca de IA |
| `.claude/skills/sesion/SKILL.md` | Pausar y retomar el trabajo sin perder nada |
| `.claude/skills/verificar/SKILL.md` | Comprobar antes de decir "listo" |
| `.claude/skills/seguridad/SKILL.md` | Copia antes de tocar y nada de secretos en el repo |
| `.claude/commands/presentacion.md` | `/presentacion <tema>` |
| `.claude/commands/web.md` | `/web <qué quieres>` |
| `.claude/commands/ecommerce.md` | `/ecommerce <qué quieres>` |
| `.claude/commands/prompt.md` | `/prompt <para qué>` |
| `.claude/commands/diseno.md` | `/diseno <qué quieres>` |
| `.claude/commands/sesion.md` | `/sesion <qué quieres>` |
| `.claude/commands/verificar.md` | `/verificar <qué>` |
| `.claude/commands/coste.md` | `/coste <tarea>` |
| `.claude/settings.json` | Activa los 4 plugins en Claude Code al copiar `.claude` |
| `plugins-recomendados.md` | Los 5 plugins que convienen: qué hacen y cómo se instalan |

Las plantillas de `prompts/` son genéricas, con huecos `[ASÍ]`. No llevan ejemplos concretos ni datos de nadie: el tema, los datos y los precios los pone quien usa el pack.

## Cómo instalarlo en Claude Code (Windows)

1. En tu PC, abre una terminal en el proyecto donde quieras usarlo.
2. Copia las carpetas `.claude` y `prompts`, y el archivo `CLAUDE.md` de este repo dentro de ese proyecto.
3. Reinicia Claude Code.
4. Listo. No hay que correr ningún instalador. Al copiar `.claude`, los 4 plugins (Playwright, frontend design, Headroom y MemPalace) quedan activados en `.claude/settings.json` y Claude Code te pedirá instalarlos la primera vez. OmniRoute no es un plugin: se instala aparte con `npm install -g omniroute` (ver `plugins-recomendados.md`).

Para usarlo en todos los proyectos, copia `.claude`, `prompts` y `CLAUDE.md` a tu carpeta de usuario de Claude Code (`%USERPROFILE%\.claude\` en Windows).

## Cómo se usa

- Escribe normal, Claude Code ya lee las reglas.
- O usa un comando: `/presentacion <tema>`, `/web <qué quieres>`, `/ecommerce <qué quieres>`, `/prompt <para qué>`, `/diseno <qué quieres>`, `/sesion <qué quieres>`, `/verificar <qué>`, `/coste <tarea>`.
- O copia una plantilla de `prompts/`, rellena los huecos y pégala.

## Plugins recomendados

Playwright, OmniRoute, Headroom, el palacio mental (MemPalace) y frontend design: qué hace cada uno, cuándo usarlo y cómo instalarlo. Están en `plugins-recomendados.md`. Son proyectos aparte: se instalan en tu ordenador, no se copian en este repo.

## Ahorro de tokens, en una frase

No se puede evitar que el modelo lea todo el chat cada vez: cada mensaje vuelve a leer la conversación entera, y eso es necesario para responder bien. El uso se cuenta por sesiones de 5 horas (y hay límite semanal), así que lo que sí ahorra es que el chat sea corto: `/clear` al cambiar de tema, `/compact` cuando ya es largo, no pegar archivos enteros y usar el modelo más barato que sirva. Para ver cuánto llevas gastado: `/usage`. Todo el detalle está en `.claude/skills/ahorro-tokens/SKILL.md`.
