#!/usr/bin/env python3
"""Comprueba lo que un programa puede decidir del blueprint y de los .md del repo. Solo lee.

    python3 comprobar.py [--tras-init-build] [raíz del repo]        por defecto, la carpeta actual

Los huecos «la fija /init-build» y «la fija /build-unit» valen; con --tras-init-build, los primeros ya no.

Una línea por fallo, `fichero:línea: qué`, y sale con 1. Sin fallos, 0. Sin blueprint que mirar, 2.
Mira: cabeceras, `uses` y `after` —que existan, sin vueltas, y con lo que construye otra ya detrás—, cada ID
citado, y que no esté dos veces, cada BR-* con su unidad, los huecos <…>, los campos y los agentes de cada BLQ-*, y la forma y el tamaño
de cada .md del blueprint, de obra/, de CLAUDE.md y de .claude/. No mira lo que pide juicio —si una regla se puede
observar, si dos ficheros dicen lo mismo—, ni si el armazón va en el `after` de cada pantalla, ni qué no usa nadie.
Un nombre del mundo que se parece a un ID puede avisar: `BR-7` lo hace, «la N-340» no. Por lo mismo, sin comillas
invertidas, un ID de una letra o mayor de 99 puede no mirarse.
Python 3.9 o más, sin dependencias.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

MOLDES = Path(__file__).resolve().parent.parent / "templates" / "blueprint"
FICHERO = r"(?:DOM|DATA|INT|ENG|PIPE|AGT|BLQ|EST|JOUR)-[a-z0-9ñáéíóúü]+(?:-[a-z0-9ñáéíóúü]+)*"
SUELTA = r"(?:BR|CORE|PERM|ARM|AGE|Q|ERR|INV|TR|TP|VU|FI|PROMPT|F|R|T|N|E)-\d+"
TIPO_ERR = r"ERR-[a-zñ]{2,}(?:-[a-zñ]+)*"
CITA = re.compile(rf"(?<![\w/{{<-])(?:(?P<f>{FICHERO})(?P<s>(?:/{SUELTA})+)?|(?P<u>SCR-\d+)(?P<su>(?:/{SUELTA})+)?|(?P<x>{SUELTA})|(?P<t>{TIPO_ERR}))(?![\w}}>])(?!-[\w<{{*])")
GLOBAL = {"BR": "PRODUCT.md", "Q": "PRODUCT.md", "CORE": "comun/reglas.md", "PERM": "comun/acceso.md",
          "ARM": "comun/armazon.md", "AGE": "comun/agentes.md"}
HTML = re.compile(r"</?(?:br|b|i|a|p|sub|sup|kbd|details|summary|img|div|span|table|tr|td|th|ul|ol|li|code|pre|h[1-6]|main|nav|header|footer|section|article|form|button|input|label|select|option|textarea|dialog|strong|em|tbody|thead)\b[^>]*>", re.I)
LIBRES = {"ID", "n", "nn", "nnn", "slug"}      # variables de una ruta o de una orden, aunque salgan en un molde
NIEGA = re.compile(r"[`*]*\s+no (?:está|existe|aplica|se usa)\b", re.I)      # pegado detrás: «`ERR-permiso` no está»
MARCA = re.compile(r"fija /(?:init-build|build-unit)|resuelve /init-build")
CAMPOS_BLQ = ["entrada", "lee", "escribe", "mira_quien_revisa", "esquema_de_salida", "salida_sin_resultado",
              "salida_de_la_revision", "vueltas", "si_no_acaba", "necesita_antes", "a_la_vez",
              "si_cambia_el_encargo", "limites", "repetir_es_seguro", "pasos_propios", "evaluacion"]

fallos = set()
tras_init = False       # con --tras-init-build


def fallo(f, linea, que):
    fallos.add((str(f), linea, que))


def lee(p):
    return p.read_text(encoding="utf-8-sig", errors="replace")      # -sig: una marca BOM no es texto


def llano(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", re.sub(r"[*`_«»\"]", "", s)).strip()


class Doc:
    def __init__(self, ruta, raiz):
        self.ruta, self.rel = ruta, ruta.relative_to(raiz).as_posix()
        self.texto = lee(ruta)
        self.lineas = self.texto.split("\n")
        self.cab, self.fin = {}, 0          # campo -> (línea, valor); fin: última línea de la cabecera
        if self.lineas[0].strip() == "---":
            for i, l in enumerate(self.lineas[1:], 2):
                if l.strip() == "---":
                    self.fin = i
                    break
                m = re.match(r"([\w-]+):\s*(.*)$", l)
                if m:
                    self.cab[m[1]] = (i, re.sub(r"(^|\s)#.*$", "", m[2]).strip())
        self.nombre = ruta.stem
        self.defs = set()
        for l in self.lineas[self.fin:]:
            m = re.match(rf"\s*(?:#+\s+|\|\s*|[-*]\s+|\*\*)?[*`]*({SUELTA}|{TIPO_ERR}|DEC-\d+|{FICHERO})\b", l)
            if m and re.match(r"\s*(#|\||[-*]\s|\*\*)", l):
                self.defs.add(m[1])
                if l.lstrip().startswith("|"):     # `ERR-red` · `ERR-tope` | en la primera celda
                    self.defs.update(re.findall(rf"{SUELTA}|{TIPO_ERR}", l.split("|")[1]))

    def repetidos(self):
        """El mismo ID definido dos veces: en dos títulos, o en dos filas de las tablas cuya primera columna es «ID»."""
        titulos, vistas, filas, valla = {}, {}, None, False
        for n, l in enumerate(self.lineas[self.fin:], self.fin + 1):
            if l.lstrip().startswith("```"):
                valla = not valla
            if valla:
                continue
            m = re.match(rf"#+\s+[*`]*({SUELTA}|DEC-\d+)\b", l)
            if m:
                if m[1] in titulos:
                    fallo(self.rel, n, f"{m[1]} ya está definido en la línea {titulos[m[1]]}")
                titulos.setdefault(m[1], n)
            if not l.lstrip().startswith("|"):
                filas = None
            elif filas is None:
                filas = vistas if re.match(r"\s*\|\s*\**ID\**\s*\|", l) else False
            elif filas is not False:
                m = re.match(rf"\s*\|\s*[*`]*({SUELTA}|DEC-\d+)[*`]*\s*\|", l)
                if m:
                    if m[1] in filas:
                        fallo(self.rel, n, f"{m[1]} ya tiene su fila en la línea {filas[m[1]]}")
                    filas.setdefault(m[1], n)

    def lista(self, campo):
        """Los elementos de una lista en una línea; None si está partida o no es una lista."""
        if campo not in self.cab:
            return None
        v = self.cab[campo][1]
        if not v:
            return []
        m = re.fullmatch(r"\[(.*)\]", v)
        return [x.strip().strip("\"'") for x in m[1].split(",") if x.strip()] if m else None


def bloque_yaml(doc):
    """El primer bloque ```yaml: campo de primer nivel -> (línea, valor sin comentario, con lo anidado)."""
    campos, dentro, actual = {}, False, None
    for i, l in enumerate(doc.lineas, 1):
        if not dentro:
            dentro = l.strip() == "```yaml"
            continue
        if l.startswith("```"):
            break
        limpia = re.sub(r"\s+#[^\"']*$", "", l)
        m = re.match(r"([a-z_]+):\s*(.*)$", limpia)
        if m:
            actual = m[1]
            campos[actual] = (i, m[2].strip())
        elif actual and l.startswith(" "):
            n, v = campos[actual]
            campos[actual] = (n, (v + "\n" + limpia.strip()).strip())
    return campos


def vacio(v):
    return llano(v).strip("[]{} ") in ("", "null", "~", "ninguno", "nadie")


# ---------------------------------------------------------------- cabeceras y grafo

def cabeceras(docs, por_nombre):
    for d in docs:
        zona = d.rel.split("/")[1] if d.rel.count("/") > 1 else ""
        if d.nombre != "PRODUCT" and zona not in ("comun", "compartido", "unidades"):
            continue
        if not d.fin:
            fallo(d.rel, 1, "no empieza por su cabecera entre ---")
            continue
        n, v = d.cab.get("redactado_por", (1, ""))
        if not v.strip("\"'") or "<" in v:
            fallo(d.rel, n, "sin `redactado_por`")
        if zona in ("compartido", "unidades"):
            n, v = d.cab.get("id", (1, ""))
            v = v.strip("\"'")
            suyo = re.match(r"SCR-\d+", d.nombre)
            suyo = suyo[0] if suyo else d.nombre
            if v != suyo:
                fallo(d.rel, n, f"su `id` es «{v}» y el fichero se llama {d.nombre}")
        for campo in ("uses", "after", "pantallas"):
            if campo not in d.cab:
                if zona == "unidades" and campo in ("uses", "after") or zona == "compartido" and campo == "uses":
                    fallo(d.rel, 1, f"sin `{campo}` en la cabecera")
                continue
            n = d.cab[campo][0]
            xs = d.lista(campo)
            if xs is None:
                fallo(d.rel, n, f"`{campo}` no es una lista en una sola línea")
                continue
            for x in xs:
                if x not in por_nombre:
                    fallo(d.rel, n, f"`{campo}` nombra {x}, que no existe")
                elif campo == "uses" and "/compartido/" not in por_nombre[x].rel:
                    fallo(d.rel, n, f"`uses` nombra {x}, que no es un fichero de compartido/: una unidad va en `after`")
                elif campo != "uses" and not x.startswith("SCR-"):
                    fallo(d.rel, n, f"`{campo}` nombra {x}, que no es una unidad")


def grafo(unidades):
    ids = {re.match(r"SCR-\d+", u.nombre)[0]: u for u in unidades if re.match(r"SCR-\d+", u.nombre)}
    despues = {k: [x for x in (u.lista("after") or []) if x in ids] for k, u in ids.items()}

    def orden(u):
        try:
            return float(u.cab["order"][1])
        except (KeyError, ValueError):
            return None

    for k, u in ids.items():
        if orden(u) is None:
            fallo(u.rel, u.cab.get("order", (1, ""))[0], "`order` no es un número")
        for x in despues[k]:
            a, b = orden(ids[x]), orden(u)
            if a is not None and b is not None and a >= b:
                fallo(u.rel, u.cab["order"][0], f"va antes, o a la vez, que {x}, que está en su `after` ({b:g} y {a:g})")
    estado = {}
    for raiz in sorted(ids):                # sin recursión: un plan largo no la agota
        if raiz in estado:
            continue
        pila = [(raiz, iter(despues[raiz]))]
        estado[raiz] = 1
        while pila:
            k, it = pila[-1]
            x = next(it, None)
            if x is None:
                estado[k] = 2
                pila.pop()
            elif x not in estado:
                estado[x] = 1
                pila.append((x, iter(despues[x])))
            elif estado[x] == 1:
                camino = [p[0] for p in pila]
                camino = camino[camino.index(x):] + [x]
                fallo(ids[k].rel, ids[k].cab["after"][0], "`after` da la vuelta: " + " → ".join(camino))


def construido(unidades, por_nombre):
    """Lo que la unidad usa, ¿lo dejan hecho las de su `after`? Solo donde no hay duda de quién lo construye:
    un ENG-* o un PIPE-* con su fundación, y el BLQ-* que otro necesita antes."""
    ids = {re.match(r"SCR-\d+", u.nombre)[0]: u for u in unidades if re.match(r"SCR-\d+", u.nombre)}

    def orden(k):
        try:
            return float(ids[k].cab["order"][1])
        except (KeyError, ValueError):
            return float("inf")

    detras = {}
    for k in ids:
        vistas, pila = set(), list(ids[k].lista("after") or [])
        while pila:
            x = pila.pop()
            if x in ids and x not in vistas:
                vistas.add(x)
                pila.extend(ids[x].lista("after") or [])
        detras[k] = vistas
    en_orden = sorted(ids, key=orden)
    funda, primera = {}, {}
    for k in en_orden:
        es_fundacion = ids[k].cab.get("kind", (0, ""))[1].strip("\"'") == "foundation"
        for x in ids[k].lista("uses") or []:
            if es_fundacion and x.startswith(("ENG-", "PIPE-")):
                funda.setdefault(x, k)
            if x.startswith("BLQ-"):
                primera.setdefault(x, k)
    for k in en_orden:
        n = ids[k].cab.get("uses", (1, ""))[0]
        pide = {x: x for x in ids[k].lista("uses") or []}
        for b in [x for x in pide if primera.get(x) == k and x in por_nombre]:
            pide.update({x: f"{x}, por {b}," for x in por_nombre[b].lista("uses") or [] if x not in pide})
            y = bloque_yaml(por_nombre[b])
            for x in re.findall(r"BLQ-[a-z0-9-]+", y.get("necesita_antes", (0, ""))[1]):
                if x in primera and primera[x] != k and primera[x] not in detras[k]:
                    fallo(ids[k].rel, n, f"{b} necesita antes {x}, de {primera[x]}, que no está detrás en su `after`")
        for x, dicho in pide.items():
            if x in funda and funda[x] != k and funda[x] not in detras[k]:
                fallo(ids[k].rel, n, f"usa {dicho} que construye {funda[x]}, y no lo lleva en su `after`, ni a través de otra")


# ---------------------------------------------------------------- los ID citados

def citas(docs, por_nombre):
    deci = por_nombre.get("DECISIONS")
    errores = por_nombre.get("errores")
    comunes = {k: next((d for d in docs if d.rel == "blueprint/" + v), None) for k, v in GLOBAL.items()}
    agts = [d for d in docs if d.nombre.startswith("AGT-")]
    ests = [d for d in docs if d.nombre.startswith("EST-")]
    propias = {x for d in docs if d.rel.startswith("blueprint/unidades/")
               for l in d.lineas if re.match(r"#+\s+Lo propio", l) for x in re.findall(FICHERO, l)}

    nombres_molde = {x for f in (MOLDES.rglob("*.md") if MOLDES.is_dir() else []) for x in re.findall(FICHERO, lee(f))}

    def definida(doc, s):
        return doc is not None and s in doc.defs

    def cargados(d):
        """Lo que se lee al construir una unidad: su `uses`, y lo que ésos usan."""
        vistos, pila = set(), list(d.lista("uses") or [])
        while pila:
            x = pila.pop()
            if x in por_nombre and x not in vistos:
                vistos.add(x)
                pila.extend(por_nombre[x].lista("uses") or [])
        return vistos

    for d in docs:
        if d.nombre in ("README", "ORIGINAL", "DECISIONS"):
            continue        # DECISIONS es historia: puede nombrar lo que ya no está
        usados = [por_nombre[x] for x in (d.lista("uses") or []) if x in por_nombre]
        carga = cargados(d) if d.rel.startswith("blueprint/unidades/") and d.lista("uses") is not None else None
        valla = ""          # la que está abierta: dentro de ```yaml sí se mira; de las demás, no
        ultimo = None       # el último fichero nombrado con su regla: «DOM-x/VU-1, VU-2»
        for n, l in enumerate(d.lineas, 1):
            if n <= d.fin:
                continue
            if l.startswith("```"):
                valla = "" if valla else l.strip()
                continue
            if valla and valla != "```yaml":
                continue
            if not l.strip() or re.match(r"\s*([-*]|\d+\.|\|)\s", l) or l.startswith("#"):
                ultimo = None
            l = re.sub(r"\[inferido[^\]]*\]", "", l)          # lo que se cita de otro repo no es de éste
            for x in re.findall(r"(?<![\w-])DEC-\d+", l):
                if deci is None or x not in deci.defs:
                    fallo(d.rel, n, f"cita {x}, que no está en DECISIONS.md")
            for m in CITA.finditer(l):
                f, s, u, x, t = m["f"], m["s"], m["u"], m["x"], m["t"]
                if u:
                    if u not in por_nombre:
                        fallo(d.rel, n, f"cita {u}, que no existe")
                        continue
                    for r in (m["su"] or "").split("/")[1:]:
                        if not definida(por_nombre[u], r):
                            fallo(d.rel, n, f"cita {u}/{r}, y {u} no lo tiene")
                elif t:
                    if (errores is None or t not in errores.defs) and not NIEGA.match(l, m.end()):
                        fallo(d.rel, n, f"cita {t}, que no está en comun/errores.md")
                elif f:
                    destino = por_nombre.get(f)
                    if destino is None:
                        # «escribe `DOM-encargo`, `BLQ-*`…» habla de clases de fichero, no de uno de aquí
                        de_clases = f in nombres_molde and re.search(r"\b[A-Z]{2,5}-\*", l)
                        if f not in propias and not de_clases and not (MOLDES / "compartido" / f"{f}.md").is_file():
                            fallo(d.rel, n, f"cita {f}, que no existe")
                        continue
                    ultimo = destino
                    if not s:
                        continue
                    for r in s.split("/")[1:]:
                        if not definida(destino, r):
                            fallo(d.rel, n, f"cita {f}/{r}, y {f} no lo tiene")
                    if carga is not None and f not in carga and not f.startswith("JOUR-"):
                        fallo(d.rel, n, f"cita {f}{s}, y {f} no está en su `uses`, ni en el de lo que usa")
                else:
                    clase, num = x.rsplit("-", 1)
                    if definida(d, x):
                        continue
                    if l[:m.start()].count("`") % 2 == 0:       # fuera de `…`, puede ser del mundo: «la N-340», «ARM-64»
                        if int(num) > 99 or x in ("ARM-32", "ARM-64"):
                            continue
                        if len(clase) == 1 and clase != "Q" and not any(
                                y.startswith(clase + "-") for o in [d, ultimo] + usados if o for y in o.defs):
                            continue
                    if clase in GLOBAL:
                        if comunes[clase] is None or x not in comunes[clase].defs:
                            fallo(d.rel, n, f"cita {x}, que no está en {GLOBAL[clase]}")
                        continue
                    if clase == "PROMPT":
                        vale = any(x in a.texto for a in agts)
                    elif clase == "FI":
                        vale = any(definida(e, x) for e in ([e for e in usados if e in ests] or ests))
                    elif clase == "ERR":        # el de otra unidad, nombrada en la misma línea; y donde se explica qué son
                        vale = d.nombre == "errores" or any(
                            definida(por_nombre.get(o), x) for o in re.findall(r"SCR-\d+", l))
                    else:
                        vale = definida(ultimo, x) or any(definida(o, x) for o in usados)
                    if not vale:
                        fallo(d.rel, n, f"cita {x}, que no está aquí ni en lo que usa")


def reglas_sin_unidad(docs, unidades):
    producto = next((d for d in docs if d.rel == "blueprint/PRODUCT.md"), None)
    if producto is None or not unidades:
        return
    todo = "\n".join(u.texto for u in unidades)
    for n, l in enumerate(producto.lineas, 1):
        m = re.match(r"#+\s+(BR-\d+)\b", l)
        if m and not re.search(rf"\b{m[1]}\b", todo) and "anulad" not in l.lower():
            fallo(producto.rel, n, f"{m[1]} no la cita ninguna unidad")


# ---------------------------------------------------------------- los huecos

def pegado(texto, a, b):
    """El hueco con lo que lleva pegado: «/pedidos/<id>», «DOM-<entidad>»."""
    corta = " \t\n`\"'|·,()[]{}«»"
    while a > 0 and texto[a - 1] not in corta:
        a -= 1
    while b < len(texto) and texto[b] not in corta:
        b += 1
    return texto[a:b]


def huecos_de_los_moldes():
    """Los textos de sus huecos, y cada hueco de una palabra con lo que lleva pegado."""
    textos, trozos = set(), set()
    for f in MOLDES.rglob("*.md") if MOLDES.is_dir() else []:
        t = lee(f)
        for m in re.finditer(r"<([^<>]{1,600})>", t):
            h = re.sub(r"\s+", " ", m[1])
            if h in LIBRES or h.startswith("COMMAND_"):
                continue
            textos.add(h)
            trozos.add(pegado(t, *m.span()))
    return textos, trozos


def huecos(docs):
    textos, trozos = huecos_de_los_moldes()
    for d in docs:
        if d.nombre in ("README", "ORIGINAL"):
            continue
        desde = 0
        if d.nombre == "DECISIONS":         # lo de antes del índice explica los campos con sus <…>
            desde = max(d.texto.find("\n## Índice"), 0)
        for m in re.finditer(r"<!--\s*Para quien rellena", d.texto):
            fallo(d.rel, d.texto.count("\n", 0, m.start()) + 1, "el comentario del molde para quien rellena no se copia")
        for m in re.finditer(r"<([^\s<>=\d!/-][^<>]{0,600}|\d[^<>]*[^\W\d][^<>]*[^\s<>])>", d.texto):
            if m.start() < desde or HTML.fullmatch(m[0]) or "\n\n" in m[1]:
                continue
            if re.search(r"\w \Z", d.texto[max(m.start() - 2, 0):m.start()]) and re.match(r"\s*\d", d.texto[m.end():m.end() + 3]):
                continue        # una comparación: «x <y y z> 3»
            dentro = re.sub(r"\s+", " ", m[1])
            n = d.texto.count("\n", 0, m.start()) + 1
            linea = " ".join(d.lineas[n - 1:n + m[1].count("\n")])
            if dentro in LIBRES or dentro.startswith("COMMAND_") or re.match(r"(https?:|mailto:)", dentro):
                continue
            # la marca vale dentro del hueco, o en su línea fuera de cualquier otro
            marca = MARCA.search(dentro) or MARCA.search(re.sub(r"<[^<>]*>", "", linea))
            if marca and not (tras_init and "/init-build" in marca[0]):
                continue
            trozo = pegado(d.texto, *m.span())
            del_molde = " " in dentro and dentro in textos or trozo in trozos and trozo != f"<{dentro}>" \
                or trozo in trozos and re.search(r"[A-Z…]", dentro) \
                or trozo in trozos and re.search(rf"[a-z_]:\s*\[?\"?<{re.escape(dentro)}>", d.lineas[n - 1]) \
                or re.search(r"\b(?:DOM|DATA|INT|ENG|PIPE|AGT|BLQ|EST|JOUR|BR|CORE|PERM|ARM)-<", trozo)
            if not del_molde:
                # una variable: pegada a una ruta o a un nombre, o detrás de una orden
                orden = re.search(r"`[^`]*$", d.texto[d.texto.rfind("\n", 0, m.start()) + 1:m.start()])
                if re.search(r"[\w/.:=-]<|>[/.:-]", trozo) or orden and re.search(r"[/\w=:-]\s+$", orden[0][1:]) \
                        or re.search(r"\s--?[\w-]+\s$", d.texto[max(m.start() - 30, 0):m.start()]):
                    continue
                if " " not in dentro and re.search(rf"[\w/.-]<{re.escape(dentro)}>", d.texto) and trozo == f"<{dentro}>":
                    continue        # «`<id>` es el identificador», junto a la ruta que lo lleva
            fallo(d.rel, n, f"hueco sin rellenar: <{dentro[:60]}{'…' if len(dentro) > 60 else ''}>")
        for n, l in enumerate(d.lineas, 1):         # y los que se dejaron dichos sin <…>: «la fija /init-build»
            if tras_init and d.nombre != "DECISIONS" and re.search(r"(?:«la fija|sin fijar: lo resuelve) /init-build", re.sub(r"<[^<>]*>", "", l)):
                fallo(d.rel, n, "sin resolver: lo deja para /init-build")


# ---------------------------------------------------------------- los bloques y sus agentes

def bloques(docs, por_nombre):
    agts = [d for d in docs if d.nombre.startswith("AGT-")]
    for d in (d for d in docs if d.nombre.startswith("BLQ-") and "/compartido/" in d.rel):
        filas = {}
        for n, l in enumerate(d.lineas, 1):
            m = re.match(r"\|\s*\*\*(Hace|Comprueba el código|Revisa|Aprueba)n?\*\*\s*\|([^|]*)\|", l)
            if m:
                filas[m[1]] = (n, m[2].strip())
        y = bloque_yaml(d)
        if not y:
            fallo(d.rel, 1, "sin su bloque ```yaml")
            continue
        n_y = min(n for n, _ in y.values())
        hace = filas.get("Hace", (0, ""))[1]
        revisa = filas.get("Revisa", (0, ""))[1]
        nadie = re.compile(r"(nadie|ninguno|no hay|—|-)?$|(nadie|ninguno)\b", re.I)
        sin_hacer, sin_revisor = bool(nadie.match(llano(hace))), bool(nadie.match(llano(revisa)))
        for c in ("Hace", "Comprueba el código"):
            if c not in filas:
                fallo(d.rel, 1, f"sin la fila «{c}»")
        for c in CAMPOS_BLQ:
            if sin_hacer and c in ("salida_sin_resultado", "escribe") \
                    or sin_revisor and c in ("salida_de_la_revision", "mira_quien_revisa"):
                continue
            if c not in y:
                fallo(d.rel, n_y, f"sin el campo `{c}`")
            elif llano(y[c][1]) in ("", "null", "~"):
                fallo(d.rel, y[c][0], f"`{c}` está vacío")
        if sin_revisor and ("sin_revisor_porque" not in y or vacio(y["sin_revisor_porque"][1])):
            fallo(d.rel, filas.get("Revisa", (n_y, ""))[0], "sin quien revise, y sin `sin_revisor_porque`")
        decidido = re.compile(r"DEC-\d+")
        if "vueltas" in y and not re.match(r"[\"']?\d+\b", y["vueltas"][1]):
            fallo(d.rel, y["vueltas"][0], "`vueltas` no es un número")
        if "a_la_vez" in y and not re.search(r"\d", y["a_la_vez"][1]):
            fallo(d.rel, y["a_la_vez"][0], "`a_la_vez` no dice cuántos")
        if "limites" in y and not decidido.search(y["limites"][1]):
            for c in ("max_pasos", "presupuesto"):
                m = re.search(rf"{c}:\s*(\"[^\"]*\"|[^,}}\n]*)", y["limites"][1])
                if not m or not re.search(r"\d", m[1]):
                    fallo(d.rel, y["limites"][0], f"`limites.{c}` sin número")
        if "evaluacion" in y:
            n, v = y["evaluacion"]
            no_aplica = re.search(r"(?m)^\{?\s*no_aplica_porque:\s*(?!null)\S", v) or re.match(r"[\"']?no aplica", v)
            if not no_aplica and not re.search(r"umbral:\s*[\"']?\d", v):
                fallo(d.rel, n, "`evaluacion` sin `umbral` con número ni `no_aplica_porque`")
        if "hacia_fuera" in y and not vacio(y["hacia_fuera"][1]):
            n, v = y["hacia_fuera"]
            quien = llano(filas.get("Aprueba", (0, ""))[1])
            if nadie.match(quien) or re.match(r"el principal\.?$", quien):
                fallo(d.rel, n, "`hacia_fuera`, y en «Aprueba» no hay una persona")
            if not re.search(r"\bINT-[a-z]", v):
                fallo(d.rel, n, "`hacia_fuera` no dice por qué INT-*")
        # cada agente, con su fila
        suyos = [a for a in agts if a.nombre in (d.lista("uses") or [])]
        if not suyos:
            fallo(d.rel, d.cab.get("uses", (1, ""))[0], "su `uses` no nombra ningún AGT-*")
        agentes = {llano(re.sub(r"\(.*?\)", "", l.split("|")[1])) for a in suyos for l in tabla_de_agentes(a)}
        for c, falta in (("Hace", sin_hacer), ("Revisa", sin_revisor)):
            if falta or c not in filas or not suyos or "<" in filas[c][1]:
                continue
            quien = llano(re.split(r"[,;(—:]", filas[c][1])[0])
            if quien not in agentes and not all(x in agentes for x in re.split(r" y (?:el |la )?", quien)):
                fallo(d.rel, filas[c][0], f"«{filas[c][1][:50]}» no tiene su fila en {suyos[0].nombre}")


def unidad_entera(unidades):
    """Los apartados que el molde de la unidad exige siempre, y sus criterios: escritos, o con la marca de su oleada."""
    piden = ["Qué consigue el actor", "Cómo ocurre", "Qué usa y por qué", "Quién puede", "Qué puede fallar", "Criterios",
             "Cómo se comprueba"]
    for doc in unidades:
        hay = {llano(m[1]): i for i, l in enumerate(doc.lineas) if (m := re.match(r"## (.+)", l))}
        for x in piden:
            if not any(k.startswith(llano(x)) for k in hay):
                fallo(doc.rel, 1, f"le falta el apartado «{x}»; si no aplica, se queda y dice por qué")
        i = next((n for k, n in hay.items() if k.startswith("criterios")), None)
        if i is not None:
            fin = next((n for n in sorted(hay.values()) if n > i), len(doc.lineas))
            t = "\n".join(doc.lineas[i:fin])
            if "lo rellena el contrato de su oleada" not in t and not re.search(r"\bAC\d+\b", t):
                fallo(doc.rel, i + 1, "«Criterios» no tiene ninguno, ni la marca «lo rellena el contrato de su oleada»")


def tabla_de_agentes(agt):
    dentro = False
    for l in agt.lineas:
        if l.startswith("#"):
            dentro = llano(l).lstrip("# ").startswith("los agentes, uno a uno")
        elif dentro and l.startswith("|") and l.count("|") > 3:
            yield l


# ---------------------------------------------------------------- la forma y el tamaño de cada .md

def forma(raiz, docs):
    def tope(f, texto, maximo, que="caracteres"):
        mide = len(texto) if que == "caracteres" else texto.rstrip("\n").count("\n") + 1
        if mide > maximo:
            fallo(f, 1, f"mide {mide} {que}, y su tope es {maximo}")

    def enlaces(f, ruta, texto):
        codigo = False
        for n, l in enumerate(texto.split("\n"), 1):
            if l.lstrip().startswith("```"):
                codigo = not codigo
            if codigo:
                continue
            for m in re.finditer(r"\]\(([^)\s#]+)(?:#[^)]*)?\)", re.sub(r"`[^`]*`", "", l)):
                if not re.match(r"[a-z][a-z+.-]*:", m[1]) and "<" not in m[1] and "{" not in m[1] \
                        and not ((ruta.parent / unquote(m[1])).exists() or (raiz / unquote(m[1]).lstrip("/")).exists()):
                    fallo(f, n, f"enlaza a {m[1]}, que no existe")

    for d in docs:
        if d.nombre not in ("ORIGINAL", "DECISIONS"):        # uno es la persona, tal cual; al otro solo se añade
            tope(d.rel, d.texto, 40000)
            enlaces(d.rel, d.ruta, d.texto)
            if not re.search(r"(?m)^# \S", d.texto):
                fallo(d.rel, d.fin + 1, "sin título `# `")

    claude = raiz / "CLAUDE.md"
    if claude.is_file():
        tope("CLAUDE.md", lee(claude), 200, "líneas")
        vistos, nivel = set(), [claude]
        for salto in range(1, 6):
            otros = []
            for p in nivel:
                codigo = False
                for n, l in enumerate(lee(p).split("\n"), 1):
                    if l.lstrip().startswith("```"):
                        codigo = not codigo
                    if codigo:
                        continue
                    for x in re.findall(r"(?:^|\s)@((?:\./|\.\./|/|~/)?[\w.-]+(?:/[\w.-]+)*\.md)\b", re.sub(r"`[^`]*`", "", l)):
                        q = Path(x).expanduser() if x.startswith("~") else p.parent / x
                        rel = p.relative_to(raiz).as_posix() if raiz in p.parents else str(p)
                        if not q.is_file():
                            if not x.startswith("~"):       # lo de la carpeta personal puede faltar en otra máquina
                                fallo(rel, n, f"importa @{x}, que no existe")
                        elif salto > 4:
                            fallo(rel, n, f"importa @{x} a más de cuatro saltos: no se carga")
                        elif q.resolve() not in vistos:
                            vistos.add(q.resolve())
                            otros.append(q)
            nivel = otros
    for p in sorted((raiz / "obra").rglob("*.md")) if (raiz / "obra").is_dir() else []:
        rel = p.relative_to(raiz).as_posix()
        tope(rel, lee(p), 20000 if "/patrones/" in rel else 40000)
        enlaces(rel, p, lee(p))

    # lo de Claude Code; las skills que instaló skills-lock.json son de terceros y no se miran
    ajenas = set()
    try:
        ajenas = set(json.loads(lee(raiz / "skills-lock.json")).get("skills", {}))
    except (OSError, ValueError, AttributeError):
        pass
    ajena = (raiz / "skills-lock.json").is_file()
    skills = raiz / ".claude" / "skills"
    for c in sorted(x for x in skills.iterdir() if x.is_dir()) if skills.is_dir() else []:
        s = c / "SKILL.md"
        rel = s.relative_to(raiz).as_posix()
        if c.name in ajenas or ajena and c.name.startswith("impeccable"):
            continue
        if not s.is_file():
            fallo(rel, 1, "la carpeta de la skill no tiene SKILL.md")
            continue
        t = lee(s)
        tope(rel, t, 500, "líneas")
        cab = cabecera(t)
        if cab is None:
            fallo(rel, 1, "su cabecera no empieza en la primera línea")
        else:
            if not cab.get("description"):
                fallo(rel, 1, "skill sin `description`")
            if len(cab.get("description", "")) > 1536:
                fallo(rel, 1, "`description` pasa de 1.536 caracteres")
            nombre = cab.get("name", "")
            if nombre and not re.fullmatch(r"[a-z0-9-]{1,64}", nombre):
                fallo(rel, 1, f"`name` «{nombre}»: minúsculas, números y guiones, 64 como mucho")
        enlaces(rel, s, t)
        for a in sorted(c.rglob("*.md")):
            if a == s:
                continue
            ra, ta = a.relative_to(raiz).as_posix(), lee(a)
            en_skill = a.relative_to(c).as_posix()
            sola = sum(b.name == a.name for b in c.rglob("*.md")) == 1
            if en_skill not in t and not (sola and a.name in t):
                fallo(ra, 1, "no lo nombra su SKILL.md: nadie lo abrirá")
            if ta.count("\n") > 100 and not con_indice(ta):
                fallo(ra, 1, "más de 100 líneas y sin índice arriba")
    agentes = raiz / ".claude" / "agents"
    for p in sorted(agentes.rglob("*.md")) if agentes.is_dir() else []:
        if ajena and p.name.startswith("impeccable"):
            continue
        cab, rel = cabecera(lee(p)), p.relative_to(raiz).as_posix()
        for campo in ("name", "description"):
            if not (cab or {}).get(campo):
                fallo(rel, 1, f"agente sin `{campo}`")
    reglas = raiz / ".claude" / "rules"
    for p in sorted(reglas.rglob("*.md")) if reglas.is_dir() else []:
        t, rel = lee(p), p.relative_to(raiz).as_posix()
        tope(rel, t, 40000)
        cab = cabecera(t)
        if cab is None and t.lstrip().startswith("---") or cab is not None and "paths" in cab and not cab["paths"]:
            fallo(rel, 1, "su `paths:` no se lee: cargaría siempre")


def cabecera(texto):
    if not texto.startswith("---\n"):
        return None
    fin = texto.find("\n---", 4)
    if fin < 0:
        return None
    campos, actual = {}, None
    for l in texto[4:fin].split("\n"):
        m = re.match(r"([\w-]+):\s*(.*)$", l)
        if m:
            actual = m[1]
            campos[actual] = re.sub(r"^[>|][+-]?$", "", m[2].strip()).strip("\"'")
        elif actual and l.strip():
            campos[actual] = (campos[actual] + " " + l.strip()).strip()
    return campos


def con_indice(texto):
    """Un índice arriba: un apartado que lo diga, o una lista de enlaces, § o líneas antes del segundo «## »."""
    arriba = "\n".join(texto.split("\n")[:40])
    return bool(re.search(r"(?im)^(#+\s*|\*\*)?(índice|contenido|contents|table of contents|qué hay aquí)\b", arriba)
                or len(re.findall(r"(?m)^\s*[-*\d.]+\s+\[[^\]]+\]\(#", arriba)) > 2)


def main():
    global tras_init
    dados = [a for a in sys.argv[1:] if a != "--tras-init-build"]
    tras_init = len(dados) < len(sys.argv) - 1
    if len(dados) > 1 or dados and dados[0].startswith("-"):
        print("uso: comprobar.py [--tras-init-build] [raíz del repo]", file=sys.stderr)
        return 2
    raiz = Path(dados[0] if dados else ".").resolve()
    bp = raiz / "blueprint"
    if not (bp / "PRODUCT.md").is_file():
        print(f"{bp}/PRODUCT.md no existe: no hay blueprint que comprobar", file=sys.stderr)
        return 2
    docs = [Doc(p, raiz) for p in sorted(bp.rglob("*.md"))]
    unidades = [d for d in docs if d.rel.startswith("blueprint/unidades/")]
    por_nombre = {}
    for d in docs:
        m = re.match(r"SCR-\d+", d.nombre)
        clave = m[0] if m and d in unidades else d.nombre
        if clave in por_nombre and d.rel.count("/") > 1:
            fallo(d.rel, 1, f"{clave} ya es {por_nombre[clave].rel}")
        por_nombre.setdefault(clave, d)
    for d in docs:
        if d.nombre not in ("README", "ORIGINAL"):
            d.repetidos()
    cabeceras(docs, por_nombre)
    grafo(unidades)
    construido(unidades, por_nombre)
    citas(docs, por_nombre)
    reglas_sin_unidad(docs, unidades)
    huecos(docs)
    bloques(docs, por_nombre)
    unidad_entera(unidades)
    forma(raiz, docs)
    for f, n, que in sorted(fallos):
        print(f"{f}:{n}: {que}")
    print(f"{len(fallos)} fallos en {len(docs)} ficheros del blueprint" if fallos
          else f"sin fallos: {len(docs)} ficheros del blueprint", file=sys.stderr)
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
