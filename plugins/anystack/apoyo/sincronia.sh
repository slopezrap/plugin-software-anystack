#!/usr/bin/env bash
# Si el repo vive en una carpeta que sincroniza Google Drive para Escritorio (macOS), que Drive no
# haya cambiado lo que hay en disco a espaldas de git: una copia en conflicto («nombre (1).ext»),
# un fichero que la obra borró o movió y Drive volvió a bajar, un AHORA.md de una obra ya cerrada,
# o ficheros que git sigue y Drive quitó. Si el repo no está en Drive, dice «no aplica» y sale con 0.
#
# Uso, desde cualquier sitio dentro del repo:
#   "${CLAUDE_PLUGIN_ROOT}"/apoyo/sincronia.sh            entera
#   "${CLAUDE_PLUGIN_ROOT}"/apoyo/sincronia.sh --rapido   la del hook de inicio de sesión: sin recorrer
#                                                         lo que git ignora ni contar lo que Drive
#                                                         tiene por subir, que solo importa al commitear
#
# Sale con 0 si no hay nada de Drive en el repo (o no aplica), con 1 si lo hay, y con 2 si Drive
# está en la máquina y no ha podido averiguar qué sincroniza: sin comprobar, que no es «al día».
# Solo lee: no borra, no mueve y no toca Drive. Lo que encuentra lo decide la persona.
#
# Lo que mira:
#   conflicto     un fichero sin seguir y no ignorado con « (n)» en su nombre
#   resucitado    un fichero sin seguir y no ignorado cuya ruta borró o movió un commit, y que es
#                 anterior a ese commit —Drive conserva la fecha vieja— o, con la fecha de ahora,
#                 idéntico a una versión que ya tuvo esa ruta —Drive lo bajó al resolver un
#                 conflicto—. El que escribe de nuevo una unidad que se rehace tiene fecha posterior
#                 y no cuenta; y por contenido no se mira la evidence/<ID>/ de la unidad del cursor
#                 —un log corto puede salir igual que el de antes— ni un fichero vacío
#   cursor viejo  AHORA.md de una oleada cuyo resumen ya está commiteado, o de una unidad firmada o
#                 bloqueada después de escribirse el cursor, con otros commits de la obra detrás: git lo
#                 ignora, y es quien dice qué retomar. Si detrás no hay ninguno de la obra, es solo un
#                 aviso: lo dejara una sesión que murió o lo devolviera Drive, se suelta y se sigue
#   aviso         ficheros que git sigue y faltan en disco sin que nadie haya preparado su borrado;
#                 un fichero seguido con « (n)» en su nombre; lo que Drive aún no ha subido; y, en
#                 la pasada entera, las copias « (n)» dentro de lo que git ignora
#
# ANYSTACK_SINCRONIA_FORZAR=1 se salta la pregunta de si el repo está en Drive: solo para probar
# el propio script en un repo de usar y tirar.

set -u

rapido=0
[ "${1:-}" = "--rapido" ] && rapido=1

repo=$(git rev-parse --show-toplevel 2>/dev/null) || { echo "no aplica: no es un repo de git"; exit 0; }
real=$(cd "$repo" && pwd -P)
drivefs="$HOME/Library/Application Support/Google/DriveFS"
preferencias="$drivefs/root_preference_sqlite.db"

sqlite=/opt/homebrew/opt/sqlite/bin/sqlite3
[ -x "$sqlite" ] || sqlite=sqlite3
leer() { "$sqlite" -readonly "file:$1?immutable=1" "$2" 2>/dev/null; }

# ¿Sincroniza Drive esta carpeta? Las que refleja (state 2: activas; su ruta puede acabar en
# espacio) o, en modo de transmisión, lo que cuelga de ~/Library/CloudStorage/GoogleDrive-*.
cuenta=""
raiz=""
if [ "${ANYSTACK_SINCRONIA_FORZAR:-}" = 1 ]; then
  raiz="(forzado, para probar)"
else
  case "$real/" in
    "$HOME/Library/CloudStorage/GoogleDrive"*) raiz="$HOME/Library/CloudStorage" ;;
  esac
  if [ -z "$raiz" ]; then
    if [ ! -f "$preferencias" ]; then
      echo "no aplica: Google Drive para Escritorio no está en esta máquina"
      exit 0
    fi
    if ! filas=$(leer "$preferencias" "SELECT account_token || '|' || last_seen_absolute_path FROM roots WHERE state = 2"); then
      echo "sin comprobar: Google Drive está en esta máquina y no he podido leer qué carpetas sincroniza (¿falta sqlite3?, ¿cambió su base de datos?). No sé si el repo está en una de ellas: míralo a mano"
      exit 2
    fi
    while IFS='|' read -r token ruta; do
      [ -n "$ruta" ] || continue
      case "$real/" in
        "$ruta"/*) cuenta=$token; raiz=$ruta ;;
      esac
    done <<< "$filas"
  fi
fi
if [ -z "$raiz" ]; then
  echo "no aplica: el repo no está en una carpeta que sincronice Google Drive"
  exit 0
fi
echo "Drive sincroniza el repo desde «${raiz}»: lo que hay en disco puede no ser lo que dejó git"

problemas=0
cd "$real" || exit 1

# Primero la forma de GNU: allí `stat -f` es otra cosa —el sistema de ficheros— y sale con 0.
fecha_de() { stat -c %Y "$1" 2>/dev/null || stat -f %m "$1" 2>/dev/null; }
lista() { git -c core.quotepath=false ls-files "$@"; }
con_numero() { [[ "${1##*/}" =~ \ \([0-9]+\)(\.[^.]*)?$ ]]; }
campo() { sed -n "s/^$1: *//p" AHORA.md | head -1; }

# La unidad que se está construyendo, si el cursor nombra una: su evidencia no se mira por contenido.
en_curso=""
[ -f AHORA.md ] && en_curso=$(campo unidad)
[ "$en_curso" = "—" ] && en_curso=""

# Lo que git no sigue ni ignora: copias en conflicto y ficheros resucitados. Con -z: sin él, git
# entrecomilla un nombre con comillas o barra invertida, y esa ruta no existe.
while IFS= read -r -d '' f; do
  [ -n "$f" ] || continue
  if con_numero "$f"; then
    echo "conflicto: $f"
    problemas=$((problemas + 1))
    continue
  fi
  borrado=$(git --literal-pathspecs log -1 --format='%h %ct' --diff-filter=D -- "$f" 2>/dev/null)
  [ -n "$borrado" ] || continue
  suya=$(fecha_de "$f")
  if [ -n "$suya" ] && [ "$suya" -lt "${borrado#* }" ]; then
    echo "resucitado: $f (lo borró o movió ${borrado%% *}, y el fichero es anterior: Drive lo ha vuelto a bajar)"
    problemas=$((problemas + 1))
    continue
  fi
  # Con la fecha de ahora: ¿es, byte a byte, una versión que ya tuvo esa ruta?
  [ -s "$f" ] || continue
  if [ -n "$en_curso" ]; then
    case "$f" in "evidence/$en_curso/"*) continue ;; esac
  fi
  huella=$(git hash-object -- "$f" 2>/dev/null)
  [ -n "$huella" ] || continue
  if git --literal-pathspecs log --format= --raw --no-abbrev --no-renames -- "$f" 2>/dev/null | grep -q -- "$huella"; then
    # El código de la unidad en curso puede ser suyo: lo acaba de escribir igual que estaba
    if [ -n "$en_curso" ]; then
      case "$f" in evidence/* | history/* | blueprint/* | design/*) ;; *)
        echo "aviso: $f es idéntico a una versión que borró o movió ${borrado%% *}. Si no lo acaba de escribir $en_curso, lo ha vuelto a bajar Drive, y no va en su commit"
        continue ;;
      esac
    fi
    echo "resucitado: $f (lo borró o movió ${borrado%% *}, y es idéntico a una versión que ya tuvo esa ruta, aunque su fecha sea de ahora: Drive lo ha vuelto a bajar)"
    problemas=$((problemas + 1))
  fi
done < <(lista -z --others --exclude-standard)

# El cursor: git lo ignora, y es lo primero que lee quien retoma.
if [ -f AHORA.md ]; then
  oleada=$(campo oleada)
  desde=$(campo desde)
  fase=$(campo fase)
  unidad=$(campo unidad)
  viejo=""
  if [ -n "$oleada" ] && [ -n "$desde" ]; then
    resumen=$(git log -1 --format=%h -- "evidence/OLEADA-$oleada-$desde/resumen.md" 2>/dev/null)
    if [ -n "$resumen" ]; then
      if [ "$fase" != "subir" ]; then
        viejo="el resumen de esa oleada ya está commiteado ($resumen) y el cursor dice fase: $fase"
      elif [ -n "$(git log "$resumen..HEAD" --format=%h -- 'evidence/OLEADA-*/resumen.md' 2>/dev/null | head -1)" ]; then
        viejo="después del resumen de esa oleada ($resumen) ya se cerró otra"
      fi
    fi
  fi
  if [ -z "$viejo" ] && [ -n "$unidad" ] && [ "$unidad" != "—" ]; then
    cierre=$(git log -1 --format='%h %ct' --grep="^$unidad: firmada" --grep="^$unidad: bloqueada" 2>/dev/null)
    suya=$(fecha_de AHORA.md)
    if [ -n "$cierre" ] && [ -n "$suya" ] && [ "$suya" -lt "${cierre#* }" ]; then
      # Solo cuentan los commits que hace la obra cuando ya nadie tiene ese cursor. Uno de la persona no
      # dice que alguien siguiera, ni un reslice:, un new-unit: o un RETRO-, que corren con el cursor puesto.
      if [ -z "$(git log -1 -E --format=%h --grep='^([A-Z]+-[A-Za-z0-9-]+|contrato|higiene|oleada|design-ref|init-build): ' --grep='^AUDIT-' "${cierre%% *}..HEAD" 2>/dev/null)" ]; then
        echo "aviso: AHORA.md nombra $unidad, y esa unidad ya está hecha: su firma o su bloqueo es lo último que commiteó la obra (${cierre%% *}). O la sesión se cortó antes de soltar el cursor, o Drive lo ha vuelto a bajar. En los dos casos se retoma igual: /build-loop, o /build-unit con ella, lo suelta y sigue"
      else
        viejo="$unidad se firmó o se bloqueó después (${cierre%% *}) de escribirse el cursor"
      fi
    fi
  fi
  if [ -n "$viejo" ]; then
    echo "cursor viejo: AHORA.md — $viejo. No se retoma: Drive lo ha vuelto a bajar"
    problemas=$((problemas + 1))
  fi
fi

# Avisos. Lo que git sigue y falta en disco sin borrado preparado: o lo quitó la unidad en curso, o Drive.
faltan=$(lista --deleted | wc -l | tr -d ' ')
if [ "$faltan" -gt 0 ]; then
  echo "aviso: faltan en disco $faltan ficheros que git sigue, sin su borrado preparado. Si no los quitó la obra en curso, los quitó Drive: siguen en git (git ls-files --deleted; git restore -- <ruta>):"
  lista --deleted | head -5 | sed 's/^/  /'
  [ "$faltan" -gt 5 ] && echo "  … y $((faltan - 5)) más"
fi
# Un solo filtro sobre la lista entera: un proceso por fichero seguido tarda minutos en un repo grande.
while IFS= read -r f; do
  [ -n "$f" ] || continue
  echo "aviso: git sigue un fichero con « (n)» en su nombre, que es como llama Drive a sus copias: $f"
done < <(lista --cached | grep -E ' \([0-9]+\)(\.[^./]*)?$')
if [ "$rapido" -eq 0 ] && [ -n "$cuenta" ] && [ -f "$drivefs/$cuenta/mirror_sqlite.db" ]; then
  pendientes=$(leer "$drivefs/$cuenta/mirror_sqlite.db" "SELECT (SELECT count(*) FROM pending_uploads) + (SELECT count(*) FROM pending_deletes) + (SELECT count(*) FROM queued_uploads)")
  if [ -n "$pendientes" ] && [ "$pendientes" -gt 0 ] 2>/dev/null; then
    echo "aviso: Drive aún tiene $pendientes cambios por sincronizar en toda la cuenta, no solo en este repo; si vas a commitear, espera y repite"
  fi
fi
# Las copias en lo que git ignora (var/, un perfil de Chrome), sin bajar a dependencias ni a .git.
# Recorre también las carpetas de compilación: es lo lento, y --rapido se lo salta.
if [ "$rapido" -eq 0 ]; then
  ignoradas=0
  while IFS= read -r f; do
    [ -n "$f" ] || continue
    if git check-ignore -q -- "$f"; then
      [ "$ignoradas" -eq 0 ] && echo "aviso: copias « (n)» de Drive en lo que git ignora (no entran en el repo):"
      echo "  $f"
      ignoradas=$((ignoradas + 1))
    fi
  done < <(find . \( -name .git -o -name node_modules -o -name .venv \) -prune -o \
    -regex '.* ([0-9][0-9]*)\(\.[^./]*\)\{0,1\}' -print 2>/dev/null | sed 's|^\./||')
fi

if [ "$problemas" -gt 0 ]; then
  echo "sincronía: $problemas cosa(s) de Drive en el repo. No se commitean, no se retoman y no se borran sin más: que la persona diga qué hacer"
  echo "si dice que se borren: Drive puede tratar la copia vieja y la que git movió —evidence/<ID>/ y su history/<ID>/— como el mismo fichero, y al borrar una quitar la otra. Por eso, en este orden: git push de lo commiteado; borrar lo que trajo Drive; esperar un par de minutos a que Drive lo propague; git ls-files --deleted y git restore -- <ruta> de lo que falte y no borrara la obra; y esta orden otra vez"
  exit 1
fi
if [ "$faltan" -gt 0 ]; then
  echo "sincronía: nada que Drive haya traído al repo; mira el aviso de lo que falta antes de seguir"
else
  echo "sincronía: al día, nada de Drive en el repo"
fi
exit 0
