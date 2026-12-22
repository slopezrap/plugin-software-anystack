#!/bin/sh
# Corre una orden y guarda su salida entera como evidencia: la primera línea del registro es la orden
# exacta y la última, su código de salida. Sale con el código de la orden.
# Uso: sh obra/evidencia.sh evidence/<ID>/<nombre>.log <orden> [argumentos…]
# Una orden con tuberías, con una variable delante o que es más de una vive en un guion o en una orden
# de obra/stack.md, y es ésa la que se corre con esto. Los argumentos quedan escritos: un secreto, en
# un fichero de var/vivo/, nunca en ellos.
set -u
log="${1:?falta el fichero donde se guarda}"
# Sin el fichero, la orden perdería su primera palabra y podría salir con 0 sin haber corrido.
case "$log" in
  evidence/* | */evidence/* | var/* | */var/*) ;;
  *) echo "«${log}» no está en evidence/ ni en var/: falta el fichero donde se guarda" >&2; exit 2 ;;
esac
shift
[ "$#" -gt 0 ] || { echo "falta la orden" >&2; exit 2; }
mkdir -p "$(dirname "$log")"
# La orden, con sus comillas: así se puede copiar y repetir tal cual.
{
  printf '$'
  for a in "$@"; do
    case "$a" in
      "" | *[!A-Za-z0-9_@%+=:,./-]*) printf " '%s'" "$(printf '%s' "$a" | sed "s/'/'\\\\''/g")" ;;
      *) printf ' %s' "$a" ;;
    esac
  done
  echo
} > "$log"
"$@" >> "$log" 2>&1
codigo=$?
# Si la orden no acaba en salto de línea, su exit= se quedaría pegado a la última palabra.
[ -n "$(tail -c 1 "$log")" ] && echo >> "$log"
printf 'exit=%s\n' "$codigo" >> "$log"
echo "exit=$codigo"
exit "$codigo"
