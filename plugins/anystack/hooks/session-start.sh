#!/usr/bin/env bash
# SessionStart: si el producto tiene una obra en curso (AHORA.md en la raíz del proyecto),
# lo dice al empezar la sesión, con el cursor, para que no se siga de memoria.
f="${CLAUDE_PROJECT_DIR:-.}/AHORA.md"
[ -f "$f" ] || exit 0
echo 'AHORA.md: hay una obra en curso. Si la persona abrió esta sesión para otra cosa, no retomes nada: el cursor puede ser de otra sesión. Si viene a seguir: abre el fichero de Detalle y reinvoca con la herramienta Skill anystack:build-loop si el cursor tiene línea oleada (retoma la unidad y sigue la oleada), o anystack:build-unit <unidad> si no. No sigas de memoria. El cursor:'
cat "$f"
