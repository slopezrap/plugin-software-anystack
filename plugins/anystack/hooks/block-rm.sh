#!/usr/bin/env bash
# PreToolUse(Bash) guardrail.
# Denies destructive recursive-force removals (rm -rf / rm -fr / rm -r --force ...)
# before the Bash tool runs. Hooks are session-wide, so this also guards every
# subagent Bash call. La decision la toma block_rm.py, al lado.
#
# Lee la orden como la consola: respeta las comillas —un mensaje de commit o un grep que
# nombra el borrado no bloquea— y mira tambien lo que se ejecuta desde dentro: $( ), ( ),
# bash -c, eval, find -exec, xargs, sudo con sus opciones, una ruta absoluta a rm.
#
# Limitacion conocida y aceptada: un texto que se escribe en un fichero con <<FIN se mira
# linea a linea, asi que una linea que empiece por el borrado bloquea. Es un falso positivo
# fail-closed. Al reves, lo que no se ve en la orden no se caza: una variable, un guion que
# ya existe, un alias. No sustituye a mirar lo que se borra.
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
