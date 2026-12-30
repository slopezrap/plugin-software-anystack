---
name: arranque
description: Prepara un repo para construir un producto nuevo con anystack — copia el CLAUDE.md, las reglas, los permisos, los servidores MCP y el blueprint en blanco, e instala las skills de diseño si habrá pantallas. Se ejecuta una vez, antes de /blueprint.
disable-model-invocation: true
argument-hint: "[web | movil | web+movil | sin-pantallas]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(git *), Bash(npx *), Bash(ls *), Bash(grep *)
---

# /arranque

Deja el repo listo para que las demás skills funcionen. No escribe producto ni decide nada de
él. `$ARGUMENTS` dice si el producto tendrá pantallas, y de qué clase.

Un plugin no puede traer el `CLAUDE.md`, las reglas por ruta, los permisos ni los servidores MCP
de un proyecto: los moldes de `${CLAUDE_PLUGIN_ROOT}/templates/` se copian al repo una vez, de
uno en uno, leyendo cada uno con `Read` y escribiéndolo con `Write`.

**Lo que ya existe se queda como está**, y se dice. Solo se funden `CLAUDE.md`,
`settings.json`, `settings.local.json`, `.mcp.json` y `.gitignore`, como dice el paso 2.

## 1. Mirar dónde estamos

- **¿Es la raíz de un repo de git?** `git rev-parse --show-toplevel` tiene que responder la
  carpeta actual. Sin repo, `git init -b main`. Si responde una carpeta de más arriba, para y
  dilo: el producto tiene que ser la raíz de su repo.
- **¿La rama es `main`?** `git branch --show-current`. La obra trabaja y sube en `main`, y no se
  entera de que falta hasta el final de la primera oleada. Si se llama de otra forma: sin ningún
  commit, `git branch -m main`; con commits, di que hace falta y pregunta si la renombras.
- **Los nombres con tilde**: `git config core.quotepath false`, para que git los escriba tal cual.
  Si no, una ruta copiada de `git status` a otra orden no casa con nada, y sale vacío sin error.
- **¿Ya corrió?** Si existen `blueprint/README.md`, `obra/stack.md` y `.claude/settings.json`:
  completa lo que falte de los pasos 2 y 3, dilo, y sigue en el 4. Con una obra en marcha —un
  `AHORA.md`, o una `evidence/<ID>/` sin commitear—, lo que haya sin commitear es de esa unidad: no va
  al commit `punto de partida` del paso 5.
- **¿Hay ya código de producto?** Dilo y sigue: qué se hace con él lo decide `/blueprint`.
  Apunta lo que haya sin commitear: va a su propio commit en el paso 5.
- **¿Habrá pantallas?** Si `$ARGUMENTS` no lo dice, pregunta solo eso: web, móvil, las dos o
  ninguna. De ello depende si se instalan las skills de diseño.

## 2. El molde del producto

| Molde, en `templates/producto/` | Destino en el repo |
|---|---|
| `CLAUDE.md` | `CLAUDE.md` |
| `obra/stack.md` | `obra/stack.md` |
| `obra/stack-infra.md` | `obra/stack-infra.md` |
| `obra/evidencia.sh` | `obra/evidencia.sh` |
| `rules/testing.md` | `.claude/rules/testing.md` |
| `rules/engines-pipelines.md` | `.claude/rules/engines-pipelines.md` |
| `settings.json` | `.claude/settings.json` |
| `settings.local.json` | `.claude/settings.local.json` |
| `mcp.json` | `.mcp.json` |
| `gitignore` | `.gitignore` |

- **Escribir con `Write` o `Edit` en `.claude/` y `.mcp.json` pide permiso a la persona fichero
  a fichero**, y no se puede aprobar de antemano. Si la sesión lo deniega, no lo escribas por
  otra vía: di cuáles faltan y que se relance en una sesión interactiva; como no pisa lo que ya
  existe, copiará solo ésos.
- **`CLAUDE.md`**, si ya existe y no trae la línea `@obra/stack.md`: se le añade el molde entero al
  final, detrás de lo que ya dice, y se avisa a la persona de que lo repase. Sin él no se cargan ni
  las órdenes del proyecto ni las reglas de la obra.
- **`.claude/settings.json`**, si ya existe, no se sustituye: se le añaden las claves del molde que
  le falten —también las de `env` y, en `permissions.allow` y `permissions.deny`, las reglas—, sin
  tocar las suyas. Salvo una: si la orden de su `statusLine` empieza como la del molde,
  `input=$(cat);`, y nombra `oauthAccount`, la puso un molde anterior: se cambia por la de ahora, y
  se dice. Y si su `env` lleva `DO_NOT_TRACK`, dilo: lo puso un molde anterior, y apaga también
  `/ship` y otras funciones de Claude Code; la persona decide si lo quita.
- **La regla de lectura.** Las skills leen sus ficheros de apoyo y sus moldes de la carpeta del
  plugin, que queda fuera del repo; sin permiso, esa lectura se deniega en cuanto la sesión se
  reanuda. El molde trae `Read(~/.claude/plugins/**)`, que cubre un plugin instalado. **Si
  `${CLAUDE_PLUGIN_ROOT}` no cuelga de `~/.claude/plugins/`**, añade una segunda regla al
  `permissions.allow` de `.claude/settings.local.json` —es una ruta de esta máquina, y no se
  commitea—, con la ruta absoluta escrita con dos barras al principio. Si se cargó con
  `--plugin-dir`, la suya: `Read(//ruta/absoluta/al/plugin/**)`. Si está instalado en otra
  configuración —`CLAUDE_CONFIG_DIR`, `~/.claude-<cuenta>`—, la de su carpeta de plugins,
  `Read(//ruta/a/.claude-<cuenta>/plugins/**)`: la de esta versión cambia en cada actualización.
- **Los servidores MCP: siempre éstos y solo éstos**, tenga el producto web o no:

  ```
     los instala .mcp.json    browser-mcp, chrome-devtools, dart y playwright, sin versión
                              fijada (@latest)
     los trae la sesión       claude-in-chrome, claude-artifacts y
                              plugin:claude-for-nonprofits:gmail: no van en .mcp.json, y
                              no se apagan
  ```

  Si `.mcp.json` ya existe, no se sustituye: se le añaden los servidores del molde que le falten, y
  a los de esa tabla que traigan una versión fijada —un molde anterior dejó
  `chrome-devtools-mcp@1.15.0`— se les pone `@latest`. Los demás suyos no se tocan. Claude in Chrome
  es la extensión de Chrome, y un proyecto no la puede encender. Se enciende por máquina —`/chrome`,
  eligiendo que esté siempre— o por sesión, con `claude --chrome`. Si no está encendida, díselo a la
  persona.
- **`.claude/settings.local.json`**: que cada sesión cargue solo los servidores de esa tabla y los
  que este repo ya trajera en su `.mcp.json`. El molde apaga los conectores de claude.ai. Añade a su
  `deniedMcpServers` cualquier otro servidor MCP de tu listado de herramientas; si el fichero ya
  existe, se le añaden las entradas que falten. **Ninguno de la tabla va nunca a esa lista**, ni el
  `playwright` de un plugin (`plugin:playwright:playwright`): si una corrida anterior puso alguno,
  se quita. Es de esta máquina: no se commitea.
- **`.gitignore`**, si ya existe: se le añaden las líneas del molde que no tenga.

## 3. El blueprint en blanco

| Molde, en `templates/blueprint/` | Destino |
|---|---|
| `README.md` | `blueprint/README.md` |
| `ORIGINAL.md` | `blueprint/ORIGINAL.md` |
| `PRODUCT.md` | `blueprint/PRODUCT.md` |
| `DECISIONS.md` | `blueprint/DECISIONS.md` |
| `comun/reglas.md`, `acceso.md`, `errores.md`, `armazon.md` | `blueprint/comun/` |

`comun/armazon.md` se copia también sin pantallas. `comun/agentes.md` no: lo escribe quien rellena
el blueprint, si hay agentes que trabajan para una persona. Los moldes de `compartido/` y de `unidades/`
no se copian: los abre quien escribe cada fichero —`/blueprint`, o una persona, desde
`${CLAUDE_PLUGIN_ROOT}/templates/blueprint/`—.

## 4. Las skills de diseño, si habrá pantallas

Son de terceros y se instalan en el repo; no vienen en el plugin. Sin pantallas, este paso no
corre. Las instala `npx` en `.claude/skills/`, y sus agentes en `.claude/agents/`: no las
escribas a mano, y que `.claude/` pida permiso para `Write` y `Edit` (paso 2) no es motivo para
saltarte este paso.

1. Copia `templates/producto/skills-lock.json` a la raíz del repo.
2. `npx skills@latest install -a claude-code` — las restaura desde ese fichero.
3. `npx impeccable@latest install --project --no-hooks -y`.
4. Mira `.claude/skills/` con `ls`: lo que haya es lo que quedó instalado.

Si una orden falla con `ETARGET` o un 403 del registro, dilo con la orden exacta para que la
persona la lance con el registro público («Trampas medidas» de `obra/stack-infra.md`). Si no se
puede instalar —sin red, sin `npx`—, no es un bloqueo: dilo al cerrar como pendiente, con la
orden exacta para lanzarla después.

## 5. Cerrar

Primero, si en el paso 1 había algo sin commitear, un commit `punto de partida` con eso y nada
más, ya con el `.gitignore` de este molde para que no entren secretos ni dependencias: si no,
la primera unidad lo tomaría por suyo.

Después, un commit `arranque: molde de anystack` con lo que escribiste, ruta a ruta —nunca `-A`—:
`CLAUDE.md`, `obra/`, `.claude/rules/`, `.claude/settings.json`, `.mcp.json`, `.gitignore`,
`blueprint/`, y `skills-lock.json`, `.claude/skills/` y los agentes que su instalación deje
en `.claude/agents/`, si se instalaron. `.claude/settings.local.json`, no: es de esta máquina.

Di, corto: qué se copió y qué ya estaba, si las skills de diseño quedaron instaladas, y:

- **Sal de la sesión y vuelve a entrar, con los permisos saltados**:
  `claude --dangerously-skip-permissions` (el `CLAUDE.md` del producto dice por qué).
  `CLAUDE.md`, las reglas, los permisos, los servidores de `.mcp.json` y los que apaga
  `.claude/settings.local.json` se cargan al arrancar. La primera vez, Claude Code pregunta si
  se usan los servidores de `.mcp.json`: son los cuatro del paso 2, y hay que aceptarlos.
- Con web, el plugin `modern-web-guidance` queda activado en `.claude/settings.json`, pero no
  carga hasta instalarlo, una vez por clon: `claude plugin install
  modern-web-guidance@googlechrome --scope project`.
- Lo siguiente es `/anystack:blueprint <dónde está la idea>` —o rellenar `blueprint/` a mano
  desde los moldes— y, en una sesión nueva, `/anystack:audit-blueprint`.

Para aquí.
