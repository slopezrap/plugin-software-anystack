#!/usr/bin/env bash
# PreCompact: si hay una obra en curso, pide que el resumen conserve el cursor de AHORA.md.
f="${CLAUDE_PROJECT_DIR:-.}/AHORA.md"
[ -f "$f" ] || exit 0
echo 'Si esta sesión seguía /build-loop o /build-unit: conserva en el resumen lo que dice AHORA.md tal cual —las líneas de oleada y, si hay unidad activa, su fase y su paso—, y que lo primero al continuar es releer AHORA.md y volver a invocar esa skill. Si seguía otra cosa, el cursor es de otra sesión: conserva tu skill y su paso.'
