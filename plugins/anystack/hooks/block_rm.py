"""Lo que decide hooks/block-rm.sh: ¿esta orden de consola borra a la fuerza y en cascada?

Lee la orden como la leería la consola: parte por sus operadores respetando las comillas, y mira
también dentro de lo que se ejecuta desde ella —$( ), acentos graves, ( ), bash -c, eval, find
-exec, xargs, sudo—. En un fichero aparte, y no en un «python3 -c», para que un json.py o un re.py
del producto no se cuele en lugar de los de Python: con -c, la primera carpeta en que busca es
la de trabajo.
"""
import json
import re
import sys

# Palabras de la consola: justo detrás empieza la orden de verdad.
RESERVADAS = {"then", "do", "else", "elif", "if", "while", "until", "!", "{"}
# Lanzan otra orden, pero con opciones suyas por medio (sudo -u root, xargs -0, timeout 5): lo que va
# detrás se mira desde cada palabra.
ENVOLTORIOS = {
    "sudo", "doas", "command", "builtin", "exec", "nohup", "time", "env", "xargs", "nice", "ionice",
    "timeout", "gtimeout", "stdbuf", "setsid", "caffeinate", "parallel", "busybox",
}
CONSOLAS = {"sh", "bash", "zsh", "dash", "ksh"}
# Reciben una orden entera como argumento, también detrás de un envoltorio.
A_DISTANCIA = {"ssh", "su", "docker", "podman", "kubectl", "watch"}
# Tienen un «rm» suyo, que no es éste.
CON_SU_RM = {"git", "docker", "podman", "npm", "pnpm", "yarn", "hg", "svn", "kubectl"}
# Sus argumentos son texto, no órdenes: un mensaje de commit o un patrón que nombra rm -rf.
TEXTO = {"git", "gh", "echo", "printf", "grep", "egrep", "fgrep", "rg", "ugrep", "jq", "sed", "awk", "test", "["}
HONDURA = 6


def ordenes(texto, literal):
    """(órdenes simples, textos que se ejecutan dentro). Cada orden, su lista de palabras sin comillas; cada
    texto, con si es literal: el de un <<'FIN' con comillas no ejecuta sus $( ) ni sus acentos graves."""
    hechas, dentro, palabras, palabra, pendientes = [], [], [], None, []
    i, n = 0, len(texto)

    def cierra_palabra():
        nonlocal palabra
        if palabra is not None:
            palabras.append(palabra)
            palabra = None

    def cierra_orden():
        nonlocal palabras
        cierra_palabra()
        if palabras:
            hechas.append(palabras)
            palabras = []

    def hasta_parentesis(j):
        """Índice del ) que cierra el ( anterior a j, saltando comillas."""
        abiertos = 1
        while j < n:
            c = texto[j]
            if c == "\\":
                j += 1
            elif c == "'":
                j = texto.find("'", j + 1)
                if j < 0:
                    return n
            elif c == '"':
                j += 1
                while j < n and texto[j] != '"':
                    j += 2 if texto[j] == "\\" else 1
            elif c == "(":
                abiertos += 1
            elif c == ")":
                abiertos -= 1
                if not abiertos:
                    return j
            j += 1
        return n

    def sustitucion(j):
        """Si en j empieza $( ) o ` `, apunta lo de dentro y devuelve dónde sigue; si no, None."""
        if literal:
            return None
        if texto.startswith("$(", j):
            fin = hasta_parentesis(j + 2)
            dentro.append((texto[j + 2:fin], False))
            return fin + 1
        if texto[j] == "`":
            fin = j + 1
            while fin < n and texto[fin] != "`":
                fin += 2 if texto[fin] == "\\" else 1
            dentro.append((texto[j + 1:fin].replace("\\`", "`"), False))
            return fin + 1
        return None

    while i < n:
        c = texto[i]
        if c == "\\":
            if i + 1 < n and texto[i + 1] != "\n":
                palabra = (palabra or "") + texto[i + 1]
            i += 2
        elif c == "'":
            con_escapes = i > 0 and texto[i - 1] == "$"
            j = i + 1
            while j < n and texto[j] != "'":
                j += 2 if con_escapes and texto[j] == "\\" else 1
            palabra = (palabra or "") + texto[i + 1:j]
            i = j + 1
        elif c == '"':
            i += 1
            palabra = palabra or ""
            while i < n and texto[i] != '"':
                sigue = sustitucion(i)
                if sigue is not None:
                    i = sigue
                elif texto[i] == "\\" and i + 1 < n:
                    if texto[i + 1] != "\n":
                        palabra += texto[i + 1] if texto[i + 1] in '$`"\\' else texto[i:i + 2]
                    i += 2
                else:
                    palabra += texto[i]
                    i += 1
            i += 1
        elif not literal and (c == "`" or texto.startswith("$(", i)):
            palabra = palabra or ""
            i = sustitucion(i)
        elif c == "#" and palabra is None:
            i = texto.find("\n", i)
            if i < 0:
                i = n
        elif texto.startswith("<<", i) and not texto.startswith("<<<", i):
            cierra_palabra()
            m = re.compile(r"<<-?[ \t]*(['\"]?)([^\s'\";|&()<>]+)\1").match(texto, i)
            if m:
                pendientes.append((m.group(2).replace("\\", ""), bool(m.group(1)) or "\\" in m.group(2)))
                i = m.end()
            else:
                i += 2
        elif c == "\n":
            cierra_orden()
            i += 1
            while pendientes:
                marca, entre_comillas = pendientes.pop(0)
                while i < n:
                    fin = texto.find("\n", i)
                    fin = n if fin < 0 else fin
                    linea = texto[i:fin]
                    i = fin + 1
                    if linea.strip() == marca:
                        break
                    dentro.append((linea, entre_comillas))
        elif c in ";&|()":
            cierra_orden()
            i += 1
        elif c in " \t\r":
            cierra_palabra()
            i += 1
        else:
            palabra = (palabra or "") + c
            i += 1
    cierra_orden()
    return hechas, dentro


def rm_a_la_fuerza(resto, tras_envoltorio):
    """Con -r y -f juntos, y con algo que borrar: «rm -rf» a secas no borra nada, salvo que se lo dé xargs."""
    cascada = fuerza = False
    con_ruta = tras_envoltorio
    for k, o in enumerate(resto):
        if o == "--":
            con_ruta = con_ruta or k + 1 < len(resto)
            break
        if o.startswith("--"):
            cascada = cascada or (len(o) > 4 and "--recursive".startswith(o))
            fuerza = fuerza or (len(o) > 3 and "--force".startswith(o))
        elif o.startswith("-") and len(o) > 1:
            cascada = cascada or "r" in o or "R" in o
            fuerza = fuerza or "f" in o
        else:
            con_ruta = True
    return cascada and fuerza and con_ruta


def orden_destructiva(palabras, hondura, tras_envoltorio=False):
    i = 0
    while i < len(palabras) and (palabras[i] in RESERVADAS or re.match(r"\w+=", palabras[i])):
        i += 1
    if i >= len(palabras):
        return False
    orden, resto = palabras[i].rsplit("/", 1)[-1], palabras[i + 1:]
    if orden == "rm":
        return rm_a_la_fuerza(resto, tras_envoltorio)
    if orden in ENVOLTORIOS:
        # Ya se mira desde cada palabra: un segundo envoltorio entra por su propia vuelta.
        return not tras_envoltorio and any(
            orden_destructiva(resto[k:], hondura, True)
            for k in range(len(resto)) if not (k and resto[k - 1] in CON_SU_RM)
        )
    if orden == "find":
        return any(
            orden_destructiva(resto[k + 1:], hondura)
            for k, p in enumerate(resto) if p in ("-exec", "-execdir", "-ok", "-okdir")
        )
    if orden == "eval":
        return destructiva(" ".join(resto), hondura + 1)
    if orden in TEXTO or (tras_envoltorio and orden not in CONSOLAS | A_DISTANCIA):
        return False
    # bash -c, ssh, su -c, docker exec…: un argumento con espacios puede ser otra orden entera.
    return any(destructiva(p, hondura + 1) for p in resto if orden in CONSOLAS or re.search(r"\s", p))


def destructiva(texto, hondura=0, literal=False):
    if hondura > HONDURA or not re.search(r"r\\?m", texto):
        return False
    hechas, dentro = ordenes(texto, literal)
    return any(orden_destructiva(p, hondura) for p in hechas) or any(destructiva(t, hondura + 1, q) for t, q in dentro)


def main():
    try:
        orden = (json.load(sys.stdin).get("tool_input") or {}).get("command")
    except Exception:
        return
    if isinstance(orden, str) and destructiva(orden):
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


if __name__ == "__main__":
    main()
