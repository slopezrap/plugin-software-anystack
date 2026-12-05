---
name: arranque
description: Prepara un repo para construir un producto nuevo con anystack — copia el CLAUDE.md, las reglas, los permisos y el blueprint en blanco, e instala las skills de diseño si habrá pantallas. Se ejecuta una vez, antes de /blueprint.
disable-model-invocation: true
argument-hint: "[web | movil | web+movil | sin-pantallas]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(git *), Bash(npx *), Bash(ls *)
---

# /arranque

Deja el repo listo para que las demás skills funcionen. No escribe producto ni decide nada de
él. `$ARGUMENTS` dice si el producto tendrá pantallas, y de qué clase.

Un plugin no puede traer el `CLAUDE.md`, las reglas por ruta ni los permisos de un proyecto:
los moldes de `${CLAUDE_PLUGIN_ROOT}/templates/` se copian al repo una vez, de uno en uno,
leyendo cada uno con `Read` y escribiéndolo con `Write`.

**Nunca pisa lo que ya existe.** Si un destino ya está, se deja como está y se dice; lo único
que se funde es `settings.json`, `settings.local.json` y `.gitignore`, como dice el paso 2.

## 1. Mirar dónde estamos

- ¿Es un repositorio de git? `git rev-parse --show-toplevel` tiene que responder la carpeta
  actual. Si no hay repo, `git init -b main`. Si responde una carpeta de más arriba, para y
  dilo: el producto tiene que ser la raíz de su repo.
- ¿Ya está arrancado? Si existen `blueprint/README.md`, `obra/stack.md` y
  `.claude/settings.json`, esto ya corrió: completa lo que falte de los pasos 2 y 3, dilo, y
  sigue en el 4.
- ¿Hay ya código de producto? Dilo y sigue: qué se hace con él lo decide `/blueprint`.
- ¿Habrá pantallas? Si `$ARGUMENTS` no lo dice, pregúntalo, y solo eso: web, móvil, las dos o
  ninguna. De ello depende qué servidores y qué skills de diseño se instalan.

## 2. El molde del producto

| Molde, en `templates/producto/` | Destino en el repo |
|---|---|
| `CLAUDE.md` | `CLAUDE.md` |
| `obra/stack.md` | `obra/stack.md` |
| `obra/stack-infra.md` | `obra/stack-infra.md` |
| `rules/testing.md` | `.claude/rules/testing.md` |
| `rules/engines-pipelines.md` | `.claude/rules/engines-pipelines.md` |
| `settings.json` | `.claude/settings.json` |
| `settings.local.json` | `.claude/settings.local.json` |
| `mcp.json` | `.mcp.json` |
| `gitignore` | `.gitignore` |

- Escribir en `.claude/` y `.mcp.json` pide permiso a la persona fichero a fichero, y no se
  puede aprobar de antemano. Si la sesión lo deniega, **no lo escribas por otra vía**: di
  cuáles faltan y que se relance en una sesión interactiva; esto no pisa lo que ya existe y
  copiará solo ésos.
- `.claude/settings.json`: si ya existe, no se sustituye: se le añaden las claves del molde
  que le falten, sin tocar las suyas.
- La regla de lectura. Las skills leen sus ficheros de apoyo y sus moldes de la carpeta del
  plugin, que queda fuera del repo; sin permiso, esa lectura se deniega en cuanto la sesión se
  reanuda. El molde trae `Read(~/.claude/plugins/**)`, que cubre un plugin instalado. La
  carpeta de este plugin es `${CLAUDE_PLUGIN_ROOT}`: **si no cuelga de `~/.claude/plugins/`**
  —se cargó con `--plugin-dir`—, añade a `permissions.allow` una segunda regla con su ruta
  absoluta, que se escribe con dos barras al principio: `Read(//ruta/absoluta/al/plugin/**)`.
- **Los servidores con los que se verifica**, según las pantallas:

  ```
     web                  chrome-devtools y browser-mcp, en .mcp.json; y Claude in Chrome
     móvil en Flutter     dart, en .mcp.json —si aún no se sabe que es Flutter, lo añade
                          /init-build cuando lo decida—
     web y móvil          los tres de .mcp.json, y Claude in Chrome
     sin pantallas        ninguno: no se crea .mcp.json
  ```

  Claude in Chrome no va en `.mcp.json`: es la extensión de Chrome, y un proyecto no la puede
  encender. Se enciende por máquina —`/chrome`, eligiendo que esté siempre— o por sesión, con
  `claude --chrome`. Si este producto tiene web y no está encendida, díselo a la persona.
- `.claude/settings.local.json`: que cada sesión cargue solo los servidores de este producto.
  El molde apaga los conectores de claude.ai, los plugins que traen MCP y no se usan, y los
  servidores de esta máquina que ningún producto necesita. **Añade a su `deniedMcpServers` los
  de la tabla que este producto no lleva** —`dart` en uno solo web; `chrome-devtools`,
  `browser-mcp` y `claude-in-chrome` en uno solo móvil; los cuatro sin pantallas—, y cualquier otro servidor MCP de
  tu listado de herramientas que el producto no use. Si ya existe, se le añaden las entradas
  que falten. Es de esta máquina: no se commitea.
- `.gitignore`: si ya existe, se le añaden las líneas del molde que no tenga.

## 3. El blueprint en blanco

| Molde, en `templates/blueprint/` | Destino |
|---|---|
| `README.md` | `blueprint/README.md` |
| `ORIGINAL.md` | `blueprint/ORIGINAL.md` |
| `PRODUCT.md` | `blueprint/PRODUCT.md` |
| `DECISIONS.md` | `blueprint/DECISIONS.md` |
| `comun/reglas.md`, `acceso.md`, `errores.md`, `armazon.md` | `blueprint/comun/` |

Los moldes de `compartido/` y de `unidades/` no se copian: los abre quien escribe cada
fichero —`/blueprint`, o una persona, desde `${CLAUDE_PLUGIN_ROOT}/templates/blueprint/`—.
`comun/armazon.md` se copia también sin pantallas.

## 4. Las skills de diseño, si habrá pantallas

Son de terceros y se instalan en el repo, no vienen en el plugin.

1. Copia `templates/producto/skills-lock.json` a la raíz del repo.
2. `npx skills install -a claude-code` — las restaura desde ese fichero.
3. `npx impeccable install --project --no-hooks -y`.
4. Mira `.claude/skills/` con `ls`: lo que haya es lo que quedó instalado.

Si una orden falla con `ETARGET` o un 403 del registro, dilo con la orden exacta para que la
persona la lance con el registro público («Trampas medidas» de `obra/stack-infra.md`). Si no se
puede instalar —sin red, sin `npx`—, no es un bloqueo: dilo al cerrar como pendiente, con la
orden exacta para lanzarla después.

Sin pantallas, este paso no corre.

## 5. Cerrar

Un commit `arranque: molde de anystack` con lo que escribiste, ruta a ruta —nunca `-A`—:
`CLAUDE.md`, `obra/`, `.claude/rules/`, `.claude/settings.json`, `.mcp.json`, `.gitignore`,
`blueprint/`, y `skills-lock.json`, `.claude/skills/` y los agentes que su instalación deje
en `.claude/agents/`, si se instalaron. `.claude/settings.local.json`, no: es de esta máquina.

Di, corto: qué se copió y qué ya estaba, si las skills de diseño quedaron instaladas, y dos cosas:

- **Sal de la sesión y vuelve a entrar**: `CLAUDE.md`, las reglas, los permisos, los
  servidores de `.mcp.json` y los que apaga `.claude/settings.local.json` se cargan al arrancar.
- Lo siguiente es `/anystack:blueprint <dónde está la idea>` —o rellenar `blueprint/` a mano
  desde los moldes— y, en una sesión nueva, `/anystack:audit-blueprint`.

Para aquí.
