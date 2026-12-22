#!/usr/bin/env bash
# PreToolUse(Bash) guardrail.
# Denies destructive recursive-force removals (rm -rf / rm -fr / rm -r --force ...)
# before the Bash tool runs. Hooks are session-wide, so this also guards every
# subagent Bash call. La decision la toma block_rm.py, al lado.
#
# Dos miradas, y basta con que una lo vea. La de siempre parte la orden por los operadores de shell
# sin respetar comillas, asi que un borrado citado DENTRO de una cadena, tras uno de esos operadores,
# tambien bloquea. Es un falso positivo fail-closed: impide algo inocuo en lugar de dejar pasar un
# borrado real. Para un guardarrail esa es la direccion correcta, y por eso no se "arregla". La otra lee
# la orden como la consola, y solo suma: $( ), ( ), bash -c, eval, find -exec, sudo con sus opciones,
# ssh, docker exec, una ruta absoluta a rm.
#
# Limitacion conocida y aceptada: lo que no se ve en la orden no se caza. Una variable, un guion que ya
# existe, un alias, un trap, un programa que ejecuta lo que se le da entre comillas y empieza por el
# borrado. No sustituye a mirar lo que se borra.
#
# Se registra sin "if" en hooks/hooks.json a proposito. A nivel de matcher ese campo se
# ignora en silencio; a nivel de handler, Bash(rm *) solo casa comandos que EMPIEZAN
# por rm, y dejaria escapar un borrado precedido de sudo o encadenado tras un
# operador de shell, que este script si detecta. El filtrado vive aqui, y por eso el
# hook corre en cada llamada a Bash.
#
# Y la ruta va ENTRE COMILLAS en hooks/hooks.json ("${CLAUDE_PLUGIN_ROOT}"/...): el plugin puede
# vivir en una carpeta con espacios, y sin comillas la shell parte la ruta, no encuentra
# este script y sale con 127 —«PreToolUse:Bash hook failed» en cada llamada, y el
# guardarrail apagado sin que nada lo diga—. Medido: asi estuvo hasta 2026-11-29.
set -uo pipefail

python3 "$(cd "$(dirname "$0")" && pwd)/block_rm.py"
exit 0
