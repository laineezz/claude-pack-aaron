# claude-pack-aaron

Pack pequeño y limpio para Claude Code, hecho para Aarón.
Para presentaciones, webs y e-commerce (INFANEX), gastando pocos tokens.

**No es una copia de claude-power-pack.** Ese repo tiene 102 MB y 4.436 archivos, y carga 800-4.000 tokens por tarea solo con sus reglas. Este pack son 8 archivos cortos, menos de 20 KB en total. No trae scripts, ni hooks, ni nada que se ejecute solo.

## Qué hay dentro

| Archivo | Para qué |
| --- | --- |
| `CLAUDE.md` | Reglas que Claude Code lee en cada proyecto |
| `.claude/skills/ahorro-tokens/SKILL.md` | Cómo gastar menos tokens en todo |
| `.claude/skills/presentaciones/SKILL.md` | Presentaciones de clase (TAFAD) |
| `.claude/skills/webs/SKILL.md` | Webs (Lainez IA, curso, etc.) |
| `.claude/skills/ecommerce/SKILL.md` | INFANEX / Shopify / dropshipping |
| `.claude/commands/presentacion.md` | `/presentacion <tema>` |
| `.claude/commands/web.md` | `/web <qué quieres>` |
| `.claude/commands/ecommerce.md` | `/ecommerce <qué quieres>` |

## Cómo instalarlo en Claude Code (Windows)

1. En tu PC, abre una terminal en el proyecto donde quieras usarlo, por ejemplo Lainez IA.
2. Copia la carpeta `.claude` y el archivo `CLAUDE.md` de este repo dentro de ese proyecto.
3. Reinicia Claude Code.
4. Listo. No hay que correr ningún instalador.

Para usarlo en todos los proyectos, copia `.claude` y `CLAUDE.md` a tu carpeta de usuario de Claude Code (`%USERPROFILE%\.claude\` en Windows).

## Cómo se usa

- Escribe normal, Claude Code ya lee las reglas.
- O usa un comando: `/presentacion La fotosíntesis`, `/web landing de INFANEX`, `/ecommerce ficha de la mochila gris`.
- Si una tarea es sencilla, di “usa Haiku” o “responde corto”.

## Ahorro de tokens, en una frase

Respuestas cortas, sin repetir el contexto, sin cargar archivos enteros si basta un resumen, y con el modelo más barato que sirva para esa tarea. Todo el detalle está en `.claude/skills/ahorro-tokens/SKILL.md`.

## Origen

Hecho desde cero para Aarón (17 años, 2º de TAFAD, Madrid).
Inspirado en la idea de claude-power-pack (carga por niveles, plan antes de ejecutar, verificar antes de decir “listo”), pero sin copiar ninguno de sus archivos, sin su “Council of 5” y sin sus 130+ módulos.
