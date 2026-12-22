#!/usr/bin/env bash
# SessionStart: si el producto vive en una carpeta que sincroniza Google Drive y Drive ha traído algo al
# repo, lo dice lo primero; y si tiene una obra en curso (AHORA.md en la raíz del proyecto), lo dice
# con el cursor, para que no se siga de memoria.
#
# Lo que hay que obedecer va antes que las listas, y las listas van recortadas: de una salida de más
# de 10.000 caracteres Claude Code deja ver los 2.000 primeros, y con una evidence/ devuelta por Drive
# se perdían la orden de no retomar y el cursor.
dir="${CLAUDE_PROJECT_DIR:-.}"
aqui=$(cd "$(dirname "$0")" && pwd)

# Un subagente que compacta también dispara este hook, y su entrada trae agent_id; la de la sesión, no.
# El cursor no es suyo, y quien revisa no debe recibir la versión de quien construye.
entrada=""
[ -t 0 ] || entrada=$(cat)
case "$entrada" in *'"agent_id"'*) exit 0 ;; esac

# Las líneas de sincronia.sh, hasta donde caben; cuántas faltan; su línea final; y, si hay algo que borrar,
# en qué orden: borrado de golpe, Drive puede llevarse también la copia que git movió.
recorta() {
  awk '
    /^Drive sincroniza el repo desde / { next }
    /^si dice que se borren: / { borrar = $0; next }
    /^sincronía: / { final = $0; next }
    { n++; t += length($0) + 1; if (n <= 12 && t <= 3500) print; else faltan++ }
    END {
      if (faltan) print "… y " faltan " líneas más: las dice todas apoyo/sincronia.sh del plugin"
      if (final) print final
      if (borrar) print borrar
    }'
}

# El cursor son dieciséis líneas como mucho (apoyo/estado.md §1). Si alguien lo hizo crecer, el principio.
cursor() {
  awk '
    { n++; t += length($0) + 1; if (n > 30 || t > 3000) { largo = 1; exit } print }
    END { if (largo) print "… AHORA.md sigue: pasa de lo que le toca, 16 líneas. Léelo con Read; lo que no sea el cursor va a la bitácora de su unidad o de su pasada." }' "$1"
}

# Solo en un producto del plugin: fuera de Drive, sincronia.sh dice «no aplica» y aquí no sale nada.
sincronia=""
codigo=0
if [ -d "$dir/blueprint" ] || [ -f "$dir/AHORA.md" ]; then
  sincronia=$(cd "$dir" 2>/dev/null && "$aqui/../apoyo/sincronia.sh" --rapido 2>/dev/null)
  codigo=$?
  case "$sincronia" in ""|"no aplica"*) sincronia="" ;; esac
fi
if [ -n "$sincronia" ] && [ "$codigo" -eq 1 ]; then
  echo 'Google Drive ha traído cosas a este repo (abajo): díselo a la persona, con sus rutas, antes de nada. No retomes, no commitees y no borres nada de eso hasta que diga qué hacer.'
fi

f="$dir/AHORA.md"
if [ -f "$f" ]; then
  case "$sincronia" in
    *"cursor viejo: AHORA.md"*)
      echo 'AHORA.md existe, pero es el de una obra ya cerrada que Drive ha vuelto a bajar: no retomes nada de él. El cursor, para decírselo a la persona:'
      ;;
    *)
      echo 'AHORA.md: hay una obra en curso. Si la persona abrió esta sesión para otra cosa, no retomes nada: el cursor puede ser de otra sesión. Si viene a seguir: abre el fichero de Detalle y reinvoca con la herramienta Skill anystack:build-loop si el cursor tiene línea oleada (retoma la unidad y sigue la oleada), o anystack:build-unit <unidad> si no. No sigas de memoria. El cursor:'
      ;;
  esac
  cursor "$f"
fi

if [ -n "$sincronia" ]; then
  # Al día y sin avisos, una línea: el párrafo entero solo cuando hay algo que mirar.
  if [ "$codigo" -eq 0 ] && ! printf '%s\n' "$sincronia" | grep -q '^aviso:'; then
    echo 'Google Drive sincroniza este repo; ahora no hay nada suyo en él (apoyo/estado.md §6 del plugin).'
  else
    echo 'Google Drive: este repo vive en una carpeta que sincroniza Drive. Drive puede devolver ficheros que la obra borró o movió, un AHORA.md de una obra ya cerrada, o quitar ficheros que git sigue: lo que hay en disco sin commitear no es de fiar hasta compararlo con git (apoyo/estado.md §6 del plugin). La pasada rápida de apoyo/sincronia.sh dice:'
    printf '%s\n' "$sincronia" | recorta
  fi
fi
exit 0
