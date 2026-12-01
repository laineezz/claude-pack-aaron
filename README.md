# claude-pack-aaron

Pack pequeño y limpio para Claude Code, hecho para Aarón.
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
| `.claude/skills/ahorro-tokens/SKILL.md` | Cómo gastar menos tokens en todo |
| `.claude/skills/presentaciones/SKILL.md` | Presentaciones de clase |
| `.claude/skills/webs/SKILL.md` | Webs |
| `.claude/skills/ecommerce/SKILL.md` | Tienda y dropshipping |
| `.claude/skills/prompts/SKILL.md` | Cómo crear y usar prompts |
| `.claude/skills/diseno/SKILL.md` | Diseño clásico, sin que parezca de IA |
| `.claude/commands/presentacion.md` | `/presentacion <tema>` |
| `.claude/commands/web.md` | `/web <qué quieres>` |
| `.claude/commands/ecommerce.md` | `/ecommerce <qué quieres>` |
| `.claude/commands/prompt.md` | `/prompt <para qué>` |
| `.claude/commands/diseno.md` | `/diseno <qué quieres>` |

Las plantillas de `prompts/` son genéricas, con huecos `[ASÍ]`. No llevan ejemplos concretos: el tema, los datos y los precios los pone Aarón.

## Cómo instalarlo en Claude Code (Windows)

1. En tu PC, abre una terminal en el proyecto donde quieras usarlo.
2. Copia las carpetas `.claude` y `prompts`, y el archivo `CLAUDE.md` de este repo dentro de ese proyecto.
3. Reinicia Claude Code.
4. Listo. No hay que correr ningún instalador.

Para usarlo en todos los proyectos, copia `.claude`, `prompts` y `CLAUDE.md` a tu carpeta de usuario de Claude Code (`%USERPROFILE%\.claude\` en Windows).

## Cómo se usa

- Escribe normal, Claude Code ya lee las reglas.
- O usa un comando: `/presentacion <tema>`, `/web <qué quieres>`, `/ecommerce <qué quieres>`, `/prompt <para qué>`, `/diseno <qué quieres>`.
- O copia una plantilla de `prompts/`, rellena los huecos y pégala.

## Ahorro de tokens, en una frase

No se puede evitar que el modelo lea todo el chat cada vez: cada mensaje vuelve a leer la conversación entera, y eso es necesario para responder bien. Lo que sí ahorra es que el chat sea corto: `/clear` al cambiar de tema, `/compact` cuando ya es largo, no pegar archivos enteros y usar el modelo más barato que sirva. Todo el detalle está en `.claude/skills/ahorro-tokens/SKILL.md`.

## Origen

Hecho desde cero para Aarón (17 años, 2º de TAFAD, Madrid).
Inspirado en la idea de claude-power-pack (carga por niveles, plan antes de ejecutar, verificar antes de decir “listo”), pero sin copiar ninguno de sus archivos, sin su “Council of 5” y sin sus 130+ módulos.
