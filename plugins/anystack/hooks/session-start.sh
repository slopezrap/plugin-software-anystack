#!/usr/bin/env bash
# SessionStart: si el producto vive en una carpeta que sincroniza Google Drive, lo dice lo primero,
# con lo que Drive haya traído al repo; y si tiene una obra en curso (AHORA.md en la raíz del
# proyecto), lo dice con el cursor, para que no se siga de memoria.
dir="${CLAUDE_PROJECT_DIR:-.}"
aqui=$(cd "$(dirname "$0")" && pwd)

# Solo en un producto del plugin: fuera de Drive, sincronia.sh dice «no aplica» y aquí no sale nada.
sincronia=""
if [ -d "$dir/blueprint" ] || [ -f "$dir/AHORA.md" ]; then
  sincronia=$(cd "$dir" 2>/dev/null && "$aqui/../apoyo/sincronia.sh" --rapido 2>/dev/null)
  codigo=$?
  case "$sincronia" in
    ""|"no aplica"*) sincronia="" ;;
    *)
      # Al día y sin avisos, una línea: el párrafo entero solo cuando hay algo que mirar.
      if [ "$codigo" -eq 0 ] && ! printf '%s\n' "$sincronia" | grep -q '^aviso:'; then
        echo 'Google Drive sincroniza este repo; ahora no hay nada suyo en él (apoyo/estado.md §6 del plugin).'
      else
        echo 'Google Drive: este repo vive en una carpeta que sincroniza Drive. Drive puede devolver ficheros que la obra borró o movió, un AHORA.md de una obra ya cerrada, o quitar ficheros que git sigue: lo que hay en disco sin commitear no es de fiar hasta compararlo con git (apoyo/estado.md §6 del plugin). La pasada rápida de apoyo/sincronia.sh dice:'
        echo "$sincronia"
        if [ "$codigo" -eq 1 ]; then
          echo 'Hay cosas de Drive en el repo: díselo a la persona, con sus rutas, antes de nada. No retomes, no commitees y no borres nada de eso hasta que diga qué hacer.'
        fi
      fi
      ;;
  esac
fi

f="$dir/AHORA.md"
[ -f "$f" ] || exit 0
case "$sincronia" in
  *"cursor viejo: AHORA.md"*)
    echo 'AHORA.md existe, pero es el de una obra ya cerrada que Drive ha vuelto a bajar (arriba): no retomes nada de él. El cursor, para decírselo a la persona:'
    ;;
  *)
    echo 'AHORA.md: hay una obra en curso. Si la persona abrió esta sesión para otra cosa, no retomes nada: el cursor puede ser de otra sesión. Si viene a seguir: abre el fichero de Detalle y reinvoca con la herramienta Skill anystack:build-loop si el cursor tiene línea oleada (retoma la unidad y sigue la oleada), o anystack:build-unit <unidad> si no. No sigas de memoria. El cursor:'
    ;;
esac
cat "$f"
