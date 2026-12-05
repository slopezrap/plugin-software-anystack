#!/usr/bin/env bash
# PreToolUse(Bash) guardrail.
# Denies destructive recursive-force removals (rm -rf / rm -fr / rm -r --force ...)
# before the Bash tool runs. Hooks are session-wide, so this also guards every
# subagent/lens Bash call.
#
# Inspecciona solo los segmentos rm del comando y solo tokens de opcion reales
# (los que empiezan por "-"), de modo que una ruta que simplemente contenga letras
# parecidas no dispara.
#
# Limitacion conocida y aceptada: parte el comando por los operadores de shell sin
# respetar comillas, asi que un borrado recursivo citado DENTRO de una cadena, tras
# uno de esos operadores, tambien bloquea. Es un falso positivo fail-closed: impide
# algo inocuo en lugar de dejar pasar un borrado real. Para un guardarrail esa es la
# direccion correcta, y por eso no se "arregla".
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

python3 -c '
import json, re, shlex, sys

try:
    payload = json.load(sys.stdin)
except Exception:
    sys.exit(0)

cmd = (payload.get("tool_input") or {}).get("command", "") or ""
if not re.search(r"\brm\b", cmd):
    sys.exit(0)

# Split into command segments on shell operators; inspect each rm invocation.
segments = re.split(r"&&|\|\||[;|\n]", cmd)
PREFIX = {"sudo", "command", "exec", "nohup", "time", "env", "xargs", "then", "do"}

def is_destructive(seg):
    try:
        toks = shlex.split(seg)
    except Exception:
        toks = seg.split()
    i = 0
    while i < len(toks) and ("=" in toks[i] or toks[i] in PREFIX):
        i += 1
    if i >= len(toks) or toks[i] != "rm":
        return False
    opts = [t for t in toks[i + 1:] if t.startswith("-") and t != "--"]
    recursive = any(
        o == "--recursive" or (not o.startswith("--") and re.search(r"[rR]", o[1:]))
        for o in opts
    )
    force = any(
        o == "--force" or (not o.startswith("--") and re.search(r"[fF]", o[1:]))
        for o in opts
    )
    return recursive and force

if any(is_destructive(seg) for seg in segments):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": (
                "Destructive recursive-force rm blocked by orchestrator hook. "
                "Run it manually or wrap it in a reviewed script if it is truly required."
            ),
        }
    }))
'
exit 0
