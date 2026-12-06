# El estado: dónde estamos, en disco

Dónde se guarda el estado de la obra, quién lo escribe y cómo se lee: el cursor, la bitácora de
cada unidad, el mapa, los commits y lo que se lee de `DECISIONS.md`. No hay tabla de unidades:
el estado son tres cosas, y cada una apunta a la siguiente.

```
   AHORA.md                      el cursor: qué se está haciendo ahora mismo
   evidence/<ID>/result.txt      la bitácora de cada unidad, y su estado
   el mapa                       no se escribe: se calcula cuando hace falta
```

Lo que solo vive en la conversación se pierde al compactar o al cortarse la sesión. Por eso se
escribe aquí según ocurre, y quien retoma lee el disco, no su memoria.

---

## 1. El cursor: `AHORA.md`

En la raíz del producto, fuera de git —va en `.gitignore`—: es de esta máquina y de este
momento. Quince líneas como mucho; se reescribe, nunca crece.

```markdown
---
oleada: 2026-12-05
desde: a1b2c3d
tope: 5
frente: [SCR-012, SCR-013, SCR-014]
hechas: [SCR-012]
unidad: SCR-013
fase: construir
paso: capa API
vuelta: 0
---
Hecho: dato y dominio cerrados.
Ahora: el endpoint de pago y su test.
Siguiente: la pantalla; después la prueba en vivo.
Detalle: evidence/SCR-013/result.txt
```

- **Cuándo**: antes de empezar cada paso, no al terminarlo. Si la sesión muere a mitad, el
  cursor dice lo que se estaba haciendo, no lo último que salió bien. El primer paso de una
  unidad, que es mirar, no lo escribe: el cursor de una unidad se escribe cuando ya se sabe que
  sigue. La excepción es el contrato de una unidad lanzada a mano, que va dentro de ese primer
  paso y lo escribe al empezar (`criterios.md` §5).
- **De quién es cada línea**: las de oleada —`oleada` (la fecha en que se abrió), `desde` (el
  commit, con `git rev-parse --short HEAD`), `tope`, `frente` y `hechas`— son de `/build-loop`;
  una unidad lanzada a mano no las lleva. Las de unidad —`unidad`, `fase`, `paso`, `vuelta` y
  las cuatro de prosa— son de `/build-unit`. Entre dos unidades de una oleada, `unidad: —`.
- **`fase`**, con una unidad nombrada, es su paso de `/build-unit`, del 2 al 10: `leer ·
  construir · correr · probar · evaluar · triaje · arreglar · cierre · firmar`; `leer` con
  `paso: contrato` es el contrato de una unidad lanzada a mano sin criterios (`criterios.md` §5).
  Con `unidad: —`, es la de la oleada: `abrir · contrato · construir · higiene · subir`.
- **`vuelta`** es la vuelta de arreglos empezada: 0 antes de la primera, y se escribe al
  empezarla. 1 o 2 en una obra seguida; cada retomada de una unidad bloqueada en una vuelta de
  arreglos empieza la siguiente.
- **`frente`** se calcula una vez, al abrir la oleada, y se congela ahí: entre unidad y unidad
  no se recalcula el mapa entero. **`hechas`** es un resumen: qué unidades están hechas lo dice
  el disco (§2), que es quien manda.
- Una oleada abierta se retoma siempre, sea de hoy o de otro día: no se abre otra encima.
- **Es el candado.** Mientras nombra una unidad, `/higiene` espera. Mientras existe, otra
  sesión no empieza otra unidad —solo la oleada que lo abrió lanza las suyas—, y esperan también
  `/audit-blueprint`, `/design-ref` y `/audit-product`. `/new-unit` puede escribir si no toca la unidad en curso ni sus reglas,
  pero no reconcilia: deja la señal encendida (§4).
- **Se suelta** al salir de una unidad por cualquier camino —firmar, bloquear, abrir una
  fundación, parar—: en oleada, `unidad: —` y `fase: construir`; sin oleada, se borra. Al
  cerrar la oleada, se borra. Un cursor que nombra una unidad que nadie construye, o una oleada
  que nadie cierra, se seguiría enseñando para siempre.

Tras compactar, reanudar o abrir sesión, el hook `SessionStart` del plugin pone `AHORA.md`
delante y dice qué skill reinvocar. Si se viene a seguir, reinvócala con la herramienta `Skill`
en vez de abrir a mano sus ficheros o seguir de memoria: tras compactar solo vuelve el
principio de cada skill. Al entrar, la skill lee el cursor y salta a la fase que nombra.

---

## 2. La bitácora de cada unidad: `evidence/<ID>/result.txt`

`<ID>` es exactamente el `id` de su fichero en `blueprint/unidades/`, con sus mayúsculas. Texto
libre, pero cada línea que importa empieza por un prefijo fijo, para que una búsqueda la
encuentre. Se escribe según ocurre, no al final.

```
   contrato:        empezó el contrato de una unidad lanzada a mano (criterios.md §5)
   capa:            una capa cerrada, y con qué orden pasó
   intento:         un intento gastado contra un fallo
   causa:           lo que crees que falla y qué lo sostiene; obligatoria antes del segundo intento
   valor:           un valor anotado del almacén o de la API, antes de la prueba en vivo
   hallazgo:        algo que devolvió un revisor, o por qué uno no se lanzó, y qué se hizo con él
   bloqueo:         un hallazgo que bloquea, con su condición de cierre y si está abierto o cerrado
   decisión:        una decisión, de producto o de cómo, que no sale de la unidad; en una vuelta
                    de arreglos, cualquiera, con su DEC-nnn si va también a DECISIONS.md
   pendiente:       lo que no se pudo comprobar, dicho como pendiente
   reconstrucción:  la unidad ya estuvo firmada: de qué firma viene y qué la reabrió
   retomada:        TERMINAL. Una unidad bloqueada que se vuelve a abrir
   bloqueada:       TERMINAL. Su formato, en skills/build-unit/bloquear.md, «3. La línea terminal»
   firmada:         TERMINAL. La fecha y qué se construyó
```

En las carpetas de una pasada (`evidence/AUDIT-*`, `HIGIENE-*`): `alcance:` —los ID que
audita, que leen `/status` y §5—, `parado:` y `cerrada:`.

### El estado de una unidad

Es su última línea terminal ya commiteada: si la sesión muere después de escribir `firmada:` y
antes del commit, esa unidad no está firmada. Se mira de arriba abajo, y vale la primera fila
que case:

```
   evidence/<ID>/ tiene cambios sin commitear   a medias, diga lo que diga el fichero
   no hay evidence/<ID>/                        sin empezar. Si hay history/<ID>/, se le
                                                retiró la prueba: rehacerla es una
                                                reconstrucción
   hay carpeta, sin línea terminal              a medias
   la última terminal es `retomada:`            a medias
   la última terminal es `firmada:`             firmada
   la última terminal es `bloqueada:`           bloqueada
```

«Obra empezada» quiere decir que alguna unidad tiene carpeta: una `evidence/<ID>/` o una
`history/<ID>/` cuyo nombre es el `id` de una unidad. Las carpetas de las pasadas
—`BLUEPRINT-`, `OLEADA-`, `HIGIENE-`, `AUDIT-`, `DESIGN-`, `RETRO-`, `history/design-`— no
cuentan, ni para esto ni para el mapa. Lo de una oleada que no es de una unidad —lo que
devolvió su contrato— va en `evidence/OLEADA-<fecha>-<desde>/`.

---

## 3. El mapa: se calcula

Qué unidades hay, en qué orden y cuáles están hechas no se guarda en ningún sitio: sale de
tres búsquedas, tenga el producto 30 unidades o 500.

```
   el plan      Grep  ^after:                              en blueprint/unidades/*.md
   lo hecho     Grep  ^(firmada|bloqueada|retomada):       en evidence/*/result.txt
   lo abierto   git status --porcelain evidence/
```

Por eso `after:` va en una sola línea en la cabecera de cada unidad, y el nombre del fichero
empieza por su ID. De «lo hecho» cuenta, en cada fichero, la última línea que devuelve.

El frente —lo que se puede construir ahora— son las unidades cuyo `after` está entero firmado y
que están a medias —que van las primeras—, sin empezar, o bloqueadas con su razón ya resuelta:
la credencial llegó, la decisión está en `DECISIONS.md`, se firmó la fundación que esperaba (la
tabla entera, en `skills/build-unit/bloquear.md` §Retomar). De ésas, una `kind: ui` con el
`design_ref` vacío espera a `/design-ref` —construida sin contrato visual, se reconstruye entera
cuando llegue—, salvo que una entrada de `DECISIONS.md` la nombre en su `sin_design_ref:`. Para
ese filtro basta la cabecera de las candidatas: `Grep ^(kind|design_ref):` en sus ficheros, no
en todos.

---

## 4. Los mensajes de commit son señal

```
   <ID>: firmada — <qué>          la unidad entera: código, tests y evidencia
   <ID>: bloqueada — <razón>      todo lo suyo menos el código de producto a medias
   <ID>: <otra cosa>              un arreglo posterior de esa unidad
   <ID>: abre <otro ID>           la unidad descubrió una fundación que faltaba, y paró
   <ID>: contrato                 sus criterios, escritos a mano sin tocar reglas de otros
   reslice:                       el blueprint quedó reconciliado
   init-build:                    el plan inicial
   contrato:                      el contrato: `contrato: criterios <ID>`, los criterios de una
                                  unidad; `contrato: oleada <fecha>`, lo que corrigió al abrir
                                  una oleada; `contrato: <ID>`, el de una unidad a mano que
                                  tocó reglas compartidas (apoyo/criterios.md)
   higiene:                       la pasada de todo el repo al cerrar una oleada
   punto de partida               lo que había en la carpeta antes del molde
   arranque:                      el molde
   blueprint:                     el blueprint escrito, repasado, aprobado o encontrado sin commitear
   design-ref:  new-unit:  AUDIT-<fecha>   cambios del blueprint hechos por esas skills
   RETRO-<fecha>                  la pasada sobre el método; no toca el blueprint
```

### El blueprint cambió sin reconciliar

Después del último commit `reslice:` o `init-build:`, ¿hay algún commit que toque
`blueprint/**` y no empiece por el ID de una unidad? Ése es un cambio de fuera —una persona, un
`contrato:`, un `design-ref:`, un `new-unit:`, un `AUDIT-`— y está sin reconciliar; lo arregla
`/reslice`. Un commit de unidad no enciende la señal —lo que una unidad cambia del blueprint lo
reconcilia ella— pero tampoco la apaga: si la apagara, un cambio de fuera commiteado mientras se
construía una unidad quedaría escondido detrás del commit de esa unidad. Solo la apaga un
`reslice:`, que se commitea aunque no haya nada que reconciliar.

```
   git log -1 --format=%h --grep='^reslice:' --grep='^init-build:'
   git log <ese commit>..HEAD --format='%h %s' -- blueprint/
```

Estas órdenes y las de §5, de una en una y con el commit que dio la anterior escrito tal cual:
una orden con una variable de shell (`$(…)`, `$?`) no se puede comprobar antes de correr, y se
deniega.

---

## 5. Lo que se lee de DECISIONS.md

«Después», aquí, es por el orden de los commits, no por la fecha, que no distingue dos del
mismo día:

```
   la decisión          git log --format=%h -S 'id: <DEC-ID>' -- blueprint/DECISIONS.md
                        —la última línea, la más antigua, si sale más de una—
   firmada después      git log -1 --format=%h --grep='^<ID>: firmada' <la decisión>..HEAD
                        devuelve un commit, y su estado de ahora (§2) es firmada: una
                        firma a la que después se le retiró la prueba no cuenta
```

- **Rediseño abierto**: la última entrada cuyo `trigger` es exactamente `/design-ref` —no
  cuentan `/design-ref cierre …`, `/new-unit …` ni `conversación (…)`—, si no existe otra con
  `trigger: /design-ref cierre <su DEC-ID>`. Mientras alguna unidad de su `lote:` no se haya
  firmado después de esa decisión, faltan ésas; cuando están todas, toca su pasada de cierre.
  Se mide por `lote:`, no por `reopens:`.
- **Repaso pendiente**: las unidades del `reopens:` de una entrada cuyo `trigger` nombra una
  pasada `AUDIT-…`, que se han firmado después, y que ninguna pasada posterior lleva en la línea
  `alcance:` de su `result.txt` —salir como vecina no cuenta—: a ésas les toca `/audit-product repaso`, no
  otra pasada entera.
