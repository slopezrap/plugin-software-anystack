"""Lo que decide hooks/block-rm.sh: ¿esta orden de consola borra a la fuerza y en cascada?

Dos miradas, y basta con que una lo vea:

- la regla de siempre (como_siempre): parte la orden por sus operadores, sin respetar comillas, y mira qué
  trozo empieza por el borrado. Frena de más —un mensaje de commit con «; rm -rf x»— a propósito, y no se
  «arregla»: cada excepción que se le puso dejó pasar un borrado de verdad;
- un lector que entiende la orden como la consola —comillas, $( ), textos con <<FIN— y añade lo que esa
  regla no ve: bash -c, eval, find -exec, sudo con opciones, ssh, /bin/rm. Solo suma: nunca quita un freno.

En un fichero aparte, y no en un «python3 -c», para que un json.py o un re.py del producto no se cuele en
lugar de los de Python: con -c, la primera carpeta en que busca es la de trabajo.
"""
import json
import re
import shlex
import sys


# ─── La regla de siempre ───

def como_siempre(texto):
    """Tal cual ha sido siempre: es la que manda, y aquí no se le ponen excepciones."""
    if not re.search(r"\brm\b", texto):
        return False
    previos = {"sudo", "command", "exec", "nohup", "time", "env", "xargs", "then", "do"}
    for trozo in re.split(r"&&|\|\||[;|\n]", texto):
        try:
            palabras = shlex.split(trozo)
        except ValueError:
            palabras = trozo.split()
        i = 0
        while i < len(palabras) and ("=" in palabras[i] or palabras[i] in previos):
            i += 1
        if i >= len(palabras) or palabras[i] != "rm":
            continue
        opciones = [p for p in palabras[i + 1:] if p.startswith("-") and p != "--"]
        cascada = any(o == "--recursive" or (not o.startswith("--") and re.search(r"[rR]", o[1:])) for o in opciones)
        fuerza = any(o == "--force" or (not o.startswith("--") and re.search(r"[fF]", o[1:])) for o in opciones)
        if cascada and fuerza:
            return True
    return False


# ─── El lector ───

# Palabras de la consola: justo detrás empieza la orden de verdad.
RESERVADAS = {"then", "do", "else", "elif", "if", "while", "until", "!", "{"}
# Lanzan otra orden, pero con opciones suyas por medio (sudo -u root, xargs -0, timeout 5): lo que va detrás
# se mira desde cada palabra.
ENVOLTORIOS = {
    "sudo", "doas", "command", "builtin", "exec", "nohup", "time", "env", "xargs", "nice", "ionice",
    "timeout", "gtimeout", "stdbuf", "setsid", "caffeinate", "busybox",
}
# Igual, y además les vale una orden entera en un argumento: tmux new 'cd a; …'. A flock y script, tras -c.
CON_ORDEN_ENTERA = {"tmux", "screen", "parallel", "flock", "script"}
CONSOLAS = {"sh", "bash", "zsh", "dash", "ksh", "fish"}
# Juntan sus palabras con espacios, ya sin comillas, y las ejecuta una consola: como eval. Con las opciones
# suyas que llevan un valor detrás.
A_DISTANCIA = {"ssh": "bcDEeFIiJLlmOopQRSWw", "adb": "sPH", "watch": "nq"}
# Llevan otra orden detrás de exec o run y del nombre del contenedor. Su «rm» es otra cosa.
CONTENEDORES = {"docker", "podman", "nerdctl", "kubectl"}
# Tienen un «rm» suyo, o sus argumentos son texto: detrás de un envoltorio, no se busca más allá.
AJENAS = CONTENEDORES | {
    "git", "npm", "pnpm", "yarn", "hg", "svn", "gh", "echo", "printf", "grep", "egrep", "fgrep", "rg",
    "ugrep", "ack", "ag", "jq", "sed", "awk", "test", "[",
}
# Lo que sigue a éstas es un usuario o un grupo, no la orden: sudo -u git rm …
PIDEN_NOMBRE = {"-u", "-g", "-U", "-h", "--user", "--group", "--host"}
HONDURA = 6


class Orden:
    """Una orden simple: sus palabras sin comillas, lo que se ejecuta dentro de ella y lo que le entra."""

    def __init__(self):
        self.palabras, self.dentro, self.textos, self.cadenas = [], [], [], []
        self.espera = False  # un <<FIN suyo, cuyo cuerpo viene en las líneas siguientes

    def vacia(self):
        return not (self.palabras or self.dentro or self.textos or self.cadenas or self.espera)


class Lector:
    def __init__(self, texto):
        self.t, self.i, self.n = texto, 0, len(texto)

    def guion(self, cierre=None):
        """Las tuberías —listas de órdenes— hasta `cierre` o hasta el final."""
        t, tuberias, tuberia, orden = self.t, [], [], Orden()
        palabra, destino, pendientes, tras_tubo, casos = None, None, [], False, 0

        def cierra_palabra():
            nonlocal palabra, destino
            if palabra is None:
                return
            if destino == "<<<":
                orden.cadenas.append(palabra)
            elif destino is None:
                orden.palabras.append(palabra)
            palabra = destino = None

        def cierra_orden():
            nonlocal orden, destino, casos
            cierra_palabra()
            destino = None
            casos = max(0, casos + abre_case(orden.palabras))
            if orden.vacia():
                return False
            tuberia.append(orden)
            orden = Orden()
            return True

        def cierra_tuberia():
            nonlocal tuberia
            cierra_orden()
            if tuberia:
                tuberias.append(tuberia)
                tuberia = []

        while self.i < self.n:
            c = t[self.i]
            # Entre case y esac, un ) es el de un patrón y no cierra el $( ).
            if c == cierre and (c != ")" or casos + abre_case(orden.palabras + [palabra or ""]) <= 0):
                self.i += 1
                cierra_tuberia()
                return tuberias
            if c == "\\":
                if self.i + 1 < self.n and t[self.i + 1] != "\n":
                    palabra = (palabra or "") + t[self.i + 1]
                self.i += 2
            elif c == "'":
                escapes = palabra is not None and palabra.endswith("$")
                palabra = (palabra[:-1] if escapes else palabra or "") + self.simples(escapes)
            elif c == '"':
                palabra = (palabra or "") + self.dobles(orden)
            elif c == "`" or t.startswith("$(", self.i):
                palabra = palabra or ""
                self.sustitucion(orden)
            elif c == "#" and palabra is None:
                fin = t.find("\n", self.i)
                self.i = self.n if fin < 0 else fin
            elif c == "\n":
                self.i += 1
                # Tras un | sin nada detrás, la tubería sigue en la línea siguiente.
                sigue = not cierra_orden() and tras_tubo
                lista, pendientes = pendientes, []
                for de_quien, marca, literal, con_tabuladores in lista:
                    de_quien.textos.append((self.cuerpo(marca, con_tabuladores, cierre), literal))
                if not sigue:
                    cierra_tuberia()
                    tras_tubo = False
            elif c in "<>":
                if palabra is not None and palabra.isdigit():
                    palabra = None
                cierra_palabra()
                if t.startswith("<<<", self.i):
                    self.i += 3
                    destino = "<<<"
                elif t.startswith("<<", self.i):
                    m = re.compile(r"<<(-?)[ \t]*((?:'[^'\n]*'|\"[^\"\n]*\"|\\.|[^\s'\"\\;|&()<>])+)").match(t, self.i)
                    if m:
                        marca = re.sub(r"['\"\\]", "", m.group(2))
                        orden.espera = True
                        pendientes.append((orden, marca, marca != m.group(2), bool(m.group(1))))
                        self.i = m.end()
                    else:
                        self.i += 2
                elif t.startswith(("<(", ">("), self.i):
                    self.i += 2
                    orden.dentro.append(self.guion(")"))
                    palabra = ""
                else:
                    self.i += 1
                    while self.i < self.n and t[self.i] in ">&|":
                        self.i += 1
                    destino = ">"
            elif c == "(":
                asigna = palabra is not None and palabra.endswith("=")
                fin = self.aritmetica(self.i) if palabra is None else None
                if fin is not None:
                    self.expandido(t[self.i + 2:fin - 2], orden)
                    self.i = fin
                    palabra = ""
                    continue
                self.i += 1
                sub = self.guion(")")
                if asigna:
                    # a=(rm -rf x) es una lista de palabras: de ella solo se ejecutan sus $( ).
                    orden.dentro.extend(d for u in sub for o in u for d in o.dentro)
                else:
                    # Un ( ) suelto, o los de f() { …: lo que sigue es otra orden. Tras otra palabra, en zsh,
                    # es un patrón: rm -rf (dist|build).
                    if palabra is None and orden.palabras:
                        orden.palabras.append("(…)")
                    orden.dentro.append(sub)
                    cierra_orden()
            elif c == "&" and t.startswith("&>", self.i):
                cierra_palabra()
                self.i += 2
                while self.i < self.n and t[self.i] == ">":
                    self.i += 1
                destino = ">"
            elif c == "|" and not t.startswith("||", self.i):
                cierra_orden()
                tras_tubo = True
                self.i += 2 if t.startswith("|&", self.i) else 1
            elif c in ";&|)":
                cierra_tuberia()
                tras_tubo = False
                self.i += 1
            elif c in " \t\r":
                cierra_palabra()
                self.i += 1
            else:
                palabra = (palabra or "") + c
                self.i += 1
        cierra_tuberia()
        return tuberias

    def simples(self, escapes):
        """Lo de entre comillas simples; con $'…', la barra protege a la comilla."""
        j = self.i + 1
        while j < self.n and self.t[j] != "'":
            j += 2 if escapes and self.t[j] == "\\" else 1
        dentro, self.i = self.t[self.i + 1:j], j + 1
        return dentro

    def dobles(self, orden):
        t, hecho = self.t, []
        self.i += 1
        while self.i < self.n:
            c = t[self.i]
            if c == '"':
                self.i += 1
                break
            if c == "`" or t.startswith("$(", self.i):
                self.sustitucion(orden)
            elif c == "\\" and self.i + 1 < self.n:
                sig = t[self.i + 1]
                hecho.append("" if sig == "\n" else sig if sig in '$`"\\' else c + sig)
                self.i += 2
            else:
                hecho.append(c)
                self.i += 1
        return "".join(hecho)

    def sustitucion(self, orden):
        """$( ), $(( )) o ` `: lo de dentro se ejecuta."""
        t = self.t
        if t[self.i] == "`":
            j = self.i + 1
            while j < self.n and t[j] != "`":
                j += 2 if t[j] == "\\" else 1
            orden.dentro.append(Lector(re.sub(r"\\([`\\$])", r"\1", t[self.i + 1:j])).guion())
            self.i = j + 1
            return
        fin = self.aritmetica(self.i + 1)
        if fin is not None:
            self.expandido(t[self.i + 3:fin - 2], orden)
            self.i = fin
            return
        self.i += 2
        orden.dentro.append(self.guion(")"))

    def aritmetica(self, j):
        """Si en j empieza (( … )), dónde acaba: ahí un << desplaza bits y un # es una base."""
        if not self.t.startswith("((", j):
            return None
        abiertos, k = 0, j
        while k < min(self.n, j + 400) and self.t[k] != "\n":
            if self.t[k] == "(":
                abiertos += 1
            elif self.t[k] == ")":
                abiertos -= 1
                if abiertos == 1:  # si no cierra con )) seguidos, son dos ( ) y no una cuenta
                    return k + 2 if self.t.startswith("))", k) else None
            k += 1
        return None

    @staticmethod
    def expandido(texto, orden):
        """Un texto que la consola expande sin ejecutar: solo cuentan sus $( ) y sus acentos graves."""
        otro = Lector(texto)
        while otro.i < otro.n:
            if texto[otro.i] == "`" or texto.startswith("$(", otro.i):
                otro.sustitucion(orden)
            else:
                otro.i += 2 if texto[otro.i] == "\\" else 1

    def cuerpo(self, marca, con_tabuladores, cierre):
        """Las líneas de un <<FIN, y deja la lectura detrás de su marca."""
        lineas = []
        while self.i < self.n:
            fin = self.t.find("\n", self.i)
            fin = self.n if fin < 0 else fin
            linea = self.t[self.i:fin]
            sola = linea.lstrip("\t") if con_tabuladores else linea
            if sola.rstrip("\r") == marca:
                self.i = min(fin + 1, self.n)
                break
            # $(cat <<FIN … FIN): bash lo admite con el paréntesis en la línea de la marca.
            if cierre and re.match(re.escape(marca) + r"[ \t]*" + re.escape(cierre), sola):
                self.i += len(linea) - len(sola) + len(marca)
                break
            lineas.append(linea)
            self.i = fin + 1
        return "\n".join(lineas)


def abre_case(palabras):
    """1 si la orden es un case, -1 si es su esac."""
    primera = next((p for p in palabras if p not in RESERVADAS), "")
    return (primera == "case") - (primera == "esac")


def nombre(palabra):
    return palabra.rsplit("/", 1)[-1]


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


def desde_cada(resto, hondura):
    """Tras un envoltorio no se sabe qué palabras son opciones suyas: se prueba desde cada una."""
    for k, p in enumerate(resto):
        if nombre(p) in AJENAS and not (k and resto[k - 1] in PIDEN_NOMBRE):
            return orden_destructiva(resto[k:], hondura, True)
        if orden_destructiva(resto[k:], hondura, True):
            return True
    return False


def tras_la_maquina(orden, resto):
    """Lo que ejecuta el otro lado de ssh h …, adb shell … o lo que repite watch …"""
    if orden == "adb":
        return resto[resto.index("shell") + 1:] if "shell" in resto else []
    k = 0
    while k < len(resto) and resto[k].startswith("-"):
        k += 2 if len(resto[k]) == 2 and resto[k][1] in A_DISTANCIA[orden] else 1
    return resto[k + (orden != "watch"):]


def tras_el_contenedor(resto):
    """Lo que ejecuta docker exec [opciones] nombre …: desde cada palabra de detrás del nombre."""
    k = next((k for k, p in enumerate(resto) if p in ("exec", "run")), None)
    if k is None:
        return []
    resto = resto[k + 1:]
    k = next((k for k, p in enumerate(resto) if not p.startswith("-")), len(resto))
    return resto[k + 1:]


def orden_destructiva(palabras, hondura, tras_envoltorio=False):
    i = 0
    while i < len(palabras) and (palabras[i] in RESERVADAS or re.match(r"\w+\+?=", palabras[i])):
        i += 1
    if i >= len(palabras):
        return False
    orden, resto = nombre(palabras[i]), palabras[i + 1:]
    if orden == "rm":
        return rm_a_la_fuerza(resto, tras_envoltorio)
    if orden in ENVOLTORIOS:
        # Ya se mira desde cada palabra: un segundo envoltorio entra por su propia vuelta.
        return not tras_envoltorio and desde_cada(resto, hondura)
    if orden == "eval":
        return destructiva(" ".join(resto), hondura + 1)
    if orden in A_DISTANCIA:
        return destructiva(" ".join(tras_la_maquina(orden, resto)), hondura + 1)
    if orden in CONTENEDORES:
        return desde_cada(tras_el_contenedor(resto), hondura)
    if orden == "mosh":
        return desde_cada(resto[resto.index("--") + 1:] if "--" in resto else resto[1:], hondura)
    if orden in CON_ORDEN_ENTERA:
        enteras = resto if orden not in ("flock", "script") else resto[resto.index("-c") + 1:][:1] if "-c" in resto else []
        return any(destructiva(p, hondura + 1) for p in enteras if re.search(r"\s", p)) or (
            not tras_envoltorio and desde_cada(resto, hondura))
    if orden == "find":
        return any(
            orden_destructiva(resto[k + 1:], hondura)
            for k, p in enumerate(resto) if p in ("-exec", "-execdir", "-ok", "-okdir")
        )
    if orden == "evidencia.sh":  # obra/evidencia.sh <fichero> <orden>, del molde: corre lo que le sigue
        return desde_cada(resto[1:], hondura)
    if orden in CONSOLAS or orden in ("su", "npx"):
        guion = next((k for k, p in enumerate(resto) if not p.startswith("-")), len(resto))
        con_c = any(re.fullmatch(r"-[A-Za-z]*c[A-Za-z]*|--command", p) for p in resto[:guion])
        if guion < len(resto) and not con_c and nombre(resto[guion]) == "evidencia.sh":
            return orden_destructiva(resto[guion:], hondura)
        if orden == "npx":  # su -c va antes del programa: npx jest -c es el de jest
            resto = resto[:next((k for k, p in enumerate(resto) if not p.startswith("-") and resto[k - 1] != "-c"), len(resto))]
        for k, p in enumerate(resto):
            if re.fullmatch(r"-[A-Za-z]*c[A-Za-z]*|--command", p):
                return any(destructiva(q, hondura + 1) for q in resto[k + 1:])
    return False


def es_consola(palabras):
    """¿Ejecuta lo que le entra? Una consola —sin -n, que solo lo comprueba—, sola, tras un envoltorio, en un
    contenedor o al otro lado de ssh. No un programa que la nombra: shellcheck -s bash."""
    lanza = False
    for k, p in enumerate(palabras):
        if p in RESERVADAS or re.match(r"\w+\+?=", p):
            continue
        if nombre(p) in ("ssh", "mosh", "su"):
            return True
        if nombre(p) in CONSOLAS:
            return not any(re.fullmatch(r"-[A-Za-z]*n[A-Za-z]*", q) for q in palabras[k + 1:])
        lanza = lanza or nombre(p) in ENVOLTORIOS | CONTENEDORES | CON_ORDEN_ENTERA
        if not lanza:
            return False
    return False


def tuberias_destructivas(tuberias, hondura, a_consola=False):
    """`a_consola`: lo que escriben lo ejecuta una consola, bash <( … ) o ( … ) | bash."""
    for tuberia in tuberias:
        ejecuta = a_consola or any(es_consola(o.palabras) for o in tuberia)
        for o in tuberia:
            if orden_destructiva(o.palabras, hondura) or any(tuberias_destructivas(d, hondura, ejecuta) for d in o.dentro):
                return True
            if ejecuta:
                # Lo que le entra a una consola: <<< "…", un <<FIN, y lo que imprime echo '…' | bash.
                impreso = o.palabras[1:] if o.palabras and nombre(o.palabras[0]) in ("echo", "printf") else []
                if any(destructiva(c, hondura + 1) for c in o.cadenas + impreso + [x for x, _ in o.textos]):
                    return True
            for texto, literal in o.textos:
                if not literal:  # sin comillas en la marca, sus $( ) se ejecutan ya, los reciba quien los reciba
                    suelta = Orden()
                    Lector.expandido(texto, suelta)
                    if any(tuberias_destructivas(d, hondura + 1) for d in suelta.dentro):
                        return True
    return False


def destructiva(texto, hondura=0):
    if hondura > HONDURA or not re.search(r"r[\\'\"]*m", texto.replace("\\\n", "")):
        return False
    return tuberias_destructivas(Lector(texto).guion(), hondura)


def frena(orden):
    if como_siempre(orden):
        return True
    try:
        return destructiva(orden)
    except Exception:  # RecursionError incluido. El lector solo suma, y la regla de siempre ya ha mirado
        return False


def main():
    try:
        orden = (json.load(sys.stdin).get("tool_input") or {}).get("command")
    except Exception:
        return
    if isinstance(orden, str) and frena(orden):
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
