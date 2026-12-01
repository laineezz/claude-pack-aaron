# Plugins recomendados

Estos 5 plugins NO vienen dentro del pack: son proyectos aparte y se instalan en Claude Code, en tu ordenador. Aquí está qué hace cada uno, cuándo usarlo y cómo instalarlo.

## 1. Playwright — probar tu web como un usuario

- Qué hace: le da a Claude un navegador de verdad. Abre páginas, clica, rellena formularios y hace capturas.
- Cuándo: para probar una web antes de entregarla, ver si algo se rompe o hacer capturas.
- Instalar (dentro de Claude Code): `/plugin install playwright@claude-plugins-official`
- Necesita: Node.js.
- Es el plugin oficial de Anthropic.

## 2. OmniRoute — usar Claude Code con modelos de otros

- Qué hace: pasarela que corre en tu PC. Conectas proveedores (OpenRouter, Groq, Mistral...) y Claude Code usa esos modelos con un solo endpoint y una sola clave. Si un modelo se queda sin cuota o falla, pasa solo al siguiente.
- Cuándo: si quieres probar otros modelos o seguir trabajando cuando uno se queda sin cuota.
- Instalar: `npm install -g omniroute` y luego `omniroute`.
- Necesita: Node.js y una clave de algún proveedor.
- Ojo: NO da Claude gratis. Solo cambia el modelo que hay detrás. Tus claves pasan por esa pasarela.

## 3. Headroom (Apertur3) — saber si te queda uso antes de empezar

- Qué hace: lee los límites de uso (5 horas, semanal, mensual) y dice si puedes empezar un trabajo o mejor esperar. Pone el porcentaje en la barra de estado.
- Cuándo: antes de una tarea grande, para no quedarte a medias.
- Instalar: `npm install -g headroomd`, luego en Claude Code: `claude plugin marketplace add Apertur3/headroom` y `claude plugin install headroom@headroom`.
- Necesita: Node.js 22.13 o más.
- Ojo: hay OTRO proyecto con el mismo nombre (headroomlabs-ai) que es un proxy que comprime lo que lee Claude para gastar menos tokens. No es el mismo: ese se instala con `pip install "headroom-ai[all]"` y se usa con `headroom wrap claude`.

## 4. Palacio mental (MemPalace) — memoria que no se pierde entre sesiones

- Qué hace: guarda lo importante de tus proyectos y conversaciones en un "palacio" local y buscable, para que Claude lo recuerde en la siguiente sesión.
- Cuándo: si un trabajo dura muchas sesiones y no quieres reexplicarlo todo.
- Instalar (en Claude Code): `claude plugin marketplace add MemPalace/mempalace` y `claude plugin install --scope user mempalace`, luego `/mempalace:init`.
- Necesita: Python 3.10 o más.
- Ojo: es pesado (47 herramientas). Para trabajos cortos basta con la skill `sesion` de este pack.

## 5. Frontend design — webs que no parezcan hechas por IA

- Qué hace: skill oficial de Anthropic. Le dice a Claude cómo diseñar: desde el tema, planificar colores y letras antes de programar, y evitar los looks típicos de IA.
- Cuándo: al hacer una web o rediseñar una.
- Instalar (en Claude Code): `/plugin install frontend-design@claude-plugins-official`
- También se puede copiar la carpeta en `~/.claude/skills/`.

## Regla

- Estos plugins se instalan en tu ordenador, no se copian en este repo.
- 4 de los 5 ya vienen activados en `.claude/settings.json`: al copiar la carpeta `.claude` en un proyecto, Claude Code los instala la primera vez (te pedirá confirmarlo). Si no quieres alguno, borra su línea de ese archivo.
- OmniRoute NO es un plugin: no puede ir en ese archivo. Se instala aparte con `npm install -g omniroute`.
- Antes de instalar uno, lee qué pide y qué necesita. Si pide claves, no las pegues en el chat ni en el repo.
