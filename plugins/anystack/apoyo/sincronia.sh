#!/usr/bin/env bash
# Si el repo vive en una carpeta que sincroniza Google Drive para Escritorio (macOS), que Drive no
# haya metido nada en él: ni una copia en conflicto («nombre (1).ext») ni un fichero que la obra
# borró y Drive volvió a bajar de la nube. Si el repo no está en Drive, dice «no aplica» y sale con 0.
#
# Uso, desde cualquier sitio dentro del repo: "${CLAUDE_PLUGIN_ROOT}"/apoyo/sincronia.sh
# Sale con 0 si no hay nada de Drive en el repo (o no aplica), con 1 si lo hay. Solo lee: no borra,
# no mueve y no toca Drive. Lo que encuentra lo decide la persona.
#
# Lo que mira:
#   conflicto   un fichero del repo —seguido, o sin seguir y no ignorado— con « (n)» en su nombre
#   resucitado  un fichero sin seguir y no ignorado cuya ruta borró un commit del historial
#   pendiente   lo que Drive aún no ha subido o borrado (aviso: espera y repite si va a commitear)
#   ignorado    copias « (n)» dentro de lo que git ignora —var/, un perfil de Chrome— (aviso)

set -u

repo=$(git rev-parse --show-toplevel 2>/dev/null) || { echo "no aplica: no es un repo de git"; exit 0; }
real=$(cd "$repo" && pwd -P)
drivefs="$HOME/Library/Application Support/Google/DriveFS"
preferencias="$drivefs/root_preference_sqlite.db"
if [ ! -f "$preferencias" ]; then
  echo "no aplica: Google Drive para Escritorio no está en esta máquina"
  exit 0
fi

sqlite=/opt/homebrew/opt/sqlite/bin/sqlite3
[ -x "$sqlite" ] || sqlite=sqlite3
leer() { "$sqlite" -readonly "file:$1?immutable=1" "$2" 2>/dev/null; }

# Las carpetas que Drive sincroniza (state 2: activas). Su ruta puede acabar en espacio.
cuenta=""
raiz=""
while IFS='|' read -r token ruta; do
  [ -n "$ruta" ] || continue
  case "$real/" in
    "$ruta"/*) cuenta=$token; raiz=$ruta ;;
  esac
done < <(leer "$preferencias" "SELECT account_token || '|' || last_seen_absolute_path FROM roots WHERE state = 2")
if [ -z "$cuenta" ]; then
  echo "no aplica: el repo no está en una carpeta que sincronice Google Drive"
  exit 0
fi
echo "Drive sincroniza el repo desde «${raiz}»"

problemas=0
cd "$real" || exit 1

# Copias en conflicto entre lo que git sigue o vería.
while IFS= read -r f; do
  [ -n "$f" ] || continue
  if [[ "$(basename "$f")" =~ \ \([0-9]+\)(\.[^.]*)?$ ]]; then
    echo "conflicto: $f"
    problemas=$((problemas + 1))
  fi
done < <(git ls-files --cached --others --exclude-standard)

# Ficheros resucitados: sin seguir, no ignorados, y borrados antes por un commit.
while IFS= read -r f; do
  [ -n "$f" ] || continue
  borrado=$(git log -1 --format=%h --diff-filter=D -- "$f" 2>/dev/null)
  if [ -n "$borrado" ]; then
    echo "resucitado: $f (lo borró $borrado; Drive lo ha vuelto a bajar)"
    problemas=$((problemas + 1))
  fi
done < <(git ls-files --others --exclude-standard)

# Avisos: lo que Drive aún no ha sincronizado y las copias en lo que git ignora.
espejo="$drivefs/$cuenta/mirror_sqlite.db"
if [ -f "$espejo" ]; then
  pendientes=$(leer "$espejo" "SELECT (SELECT count(*) FROM pending_uploads) + (SELECT count(*) FROM pending_deletes) + (SELECT count(*) FROM queued_uploads)")
  if [ -n "$pendientes" ] && [ "$pendientes" -gt 0 ]; then
    echo "aviso: Drive aún tiene $pendientes cambios por sincronizar; si vas a commitear, espera y repite"
  fi
fi
# Las de lo que git ignora (var/, un perfil de Chrome), sin bajar a dependencias ni a .git.
ignoradas=()
while IFS= read -r f; do
  [ -n "$f" ] || continue
  git check-ignore -q -- "$f" && ignoradas+=("$f")
done < <(find . \( -name .git -o -name node_modules -o -name .venv \) -prune -o \
  -regex '.* ([0-9][0-9]*)\(\.[^./]*\)\{0,1\}' -print 2>/dev/null | sed 's|^\./||')
if [ "${#ignoradas[@]}" -gt 0 ]; then
  echo "aviso: ${#ignoradas[@]} copias « (n)» de Drive en lo que git ignora (no entran en el repo):"
  printf '  %s\n' "${ignoradas[@]}"
fi

if [ "$problemas" -gt 0 ]; then
  echo "sincronía: $problemas fichero(s) de Drive en el repo; no se commitean: que la persona diga qué hacer"
  exit 1
fi
echo "sincronía: al día, nada de Drive en el repo"
exit 0
