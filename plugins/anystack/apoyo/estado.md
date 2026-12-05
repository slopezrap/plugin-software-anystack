# El estado: dónde estamos, en disco

Lo citan todas las skills del orquestador. Dice dónde se guarda el estado, quién lo escribe y
cómo se lee. No hay tabla de unidades: el estado son tres cosas, y cada una apunta a la
siguiente.

```
   AHORA.md                      el cursor: qué se está haciendo ahora mismo
   evidence/<ID>/result.txt      la bitácora de cada unidad, y su estado
   el mapa                       no se escribe: se calcula cuando hace falta
```

---

## 1. El cursor: `AHORA.md`

En la raíz del producto. Fuera de git —va en `.gitignore`—: es de esta máquina y de este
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

- Reescríbelo antes de empezar cada paso, no al terminarlo —salvo el primero de una unidad,
  que es mirar: el cursor de una unidad se escribe cuando ya se sabe que sigue—. Si la sesión
  muere a mitad, el cursor dice lo que se estaba haciendo, no lo último que salió bien.
- Las líneas de oleada —`oleada` (la fecha en que se abrió), `desde` (el commit, con `git
  rev-parse --short HEAD`), `tope`, `frente` y `hechas`— son de `/build-loop`. `/build-unit`
  no las toca. Una unidad lanzada a mano no las lleva.
- Las líneas de unidad —`unidad`, `fase`, `paso`, `vuelta` y las cuatro de prosa— son de
  `/build-unit`. Entre dos unidades de una oleada, `unidad: —`.
- `fase`, con una unidad nombrada, es una de: `leer · construir · correr · probar · evaluar ·
  triaje · arreglar · cierre · firmar`. `vuelta` son las vueltas de arreglos gastadas: 0, 1 o
  2 en una obra seguida; cada retomada de una unidad bloqueada en una vuelta de arreglos añade
  una. Con `unidad: —`, `fase` es la de la oleada: `abrir · contrato · construir · higiene ·
  subir`.
- `frente` se calcula una vez, al abrir la oleada, y se congela ahí: entre unidad y unidad no
  se recalcula el mapa entero.
- Una oleada abierta se retoma siempre, sea de hoy o de otro día: no se abre otra encima. Y
  `hechas` es un resumen: qué unidades están hechas se mira en disco, que es quien manda.
- Es el candado. Mientras existe, `/design-ref` y `/audit-product` esperan, y otra sesión no
  empieza otra unidad. `/higiene` espera solo si hay una unidad en curso: la invoca la oleada,
  entre unidades. `/new-unit` puede escribir si no toca la unidad en curso ni sus reglas,
  pero no reconcilia: deja la señal encendida.
- Al salir de una unidad por cualquier camino —firmar, bloquear, abrir una fundación, parar—:
  en oleada, `unidad: —` y `fase: construir`; sin oleada, se borra. Nunca queda un cursor que
  nombre una unidad que nadie construye. Al cerrar la oleada, se borra: un cursor que nadie
  cierra se seguiría enseñando para siempre.

Tras compactar, reanudar o abrir sesión, el hook `SessionStart` del plugin pone `AHORA.md`
delante y dice qué skill reinvocar; al entrar, la skill lee el cursor y salta a la fase que
nombra. No abras a mano los ficheros del procedimiento: reinvoca la skill.

---

## 2. La bitácora de cada unidad: `evidence/<ID>/result.txt`

`<ID>` es exactamente el `id` de su fichero en `blueprint/unidades/`, con sus mayúsculas. Texto
libre, pero cada línea que importa empieza por un prefijo fijo, para que se encuentre con una
búsqueda. Se escribe según ocurre, no al final.

```
   capa:            una capa cerrada, y con qué orden pasó
   intento:         un intento gastado contra un fallo
   causa:           lo que crees que falla y qué lo sostiene; obligatoria antes del segundo intento
   valor:           un valor anotado del almacén o de la API, antes de la prueba en vivo
   hallazgo:        algo que devolvió un revisor, o por qué uno no se lanzó, y qué se hizo con él
   bloqueo:         un hallazgo que bloquea, con su condición de cierre y si está abierto o cerrado
   decisión:        una decisión de producto que no sale de la unidad
   pendiente:       lo que no se pudo comprobar, dicho como pendiente
   reconstrucción:  la unidad ya estuvo firmada: de qué firma viene y qué la reabrió
   retomada:        TERMINAL. Una unidad bloqueada que se vuelve a abrir
   bloqueada:       TERMINAL. Su formato, en bloquear.md, «3. La línea terminal»
   firmada:         TERMINAL. La fecha y qué se construyó
```

### El estado de una unidad

Es su última línea terminal ya commiteada: si la sesión muere después de escribir `firmada:` y
antes del commit, esa unidad no está firmada.

```
   no hay evidence/<ID>/                      sin empezar
   hay carpeta, sin línea terminal            a medias
   la última terminal es `retomada:`          a medias
   tiene cambios sin commitear                a medias, diga lo que diga el fichero
   la última terminal es `firmada:`           firmada
   la última terminal es `bloqueada:`         bloqueada
   la carpeta está en history/<ID>/           se le retiró la prueba: vuelve a sin empezar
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
empieza por su ID.

El frente —lo que se puede construir ahora— son las unidades cuyo `after` está entero firmado y
que están sin empezar, a medias —que va la primera—, o bloqueadas con su razón ya resuelta —la credencial llegó, la decisión está en
`DECISIONS.md`, se firmó la fundación que esperaba; la tabla entera, en `bloquear.md`
§Retomar—. De
ésas, una `kind: ui` con el `design_ref` vacío espera a `/design-ref`, salvo que una entrada de
`DECISIONS.md` la nombre en su `sin_design_ref:`. Para ese filtro se abre solo la cabecera de
las candidatas, no la de todas.

---

## 4. Los mensajes de commit son señal

```
   <ID>: firmada — <qué>          la unidad entera: código, tests y evidencia
   <ID>: bloqueada — <razón>      todo lo suyo menos el código de producto a medias
   <ID>: <otra cosa>              un arreglo posterior de esa unidad
   <ID>: abre <otro ID>           la unidad descubrió una fundación que faltaba, y paró
   reslice:                       el blueprint quedó reconciliado
   init-build:                    el plan inicial
   contrato:                      lo que corrigió el contrato al abrir una oleada
   higiene:                       la pasada de todo el repo al cerrar una oleada
   arranque:  blueprint:          el molde, y el blueprint escrito o repasado
   design-ref:  new-unit:  AUDIT-<fecha>   cambios del blueprint hechos por esas skills
```

### El blueprint cambió sin reconciliar

Después del último commit `reslice:` o `init-build:`, ¿hay algún commit que toque
`blueprint/**` y no empiece por el ID de una unidad? Ése es un cambio de fuera —una persona, un
`contrato:`, un `design-ref:`, un `new-unit:`, un `AUDIT-`— y está sin reconciliar; lo arregla
`/reslice`. Un commit de unidad no enciende la señal —lo que una unidad cambia del blueprint lo
reconcilia ella— pero tampoco la apaga: solo la apaga un `reslice:`. Se mira al abrir una
oleada y antes de cada unidad.

```
   git log -1 --format=%h --grep='^reslice:' --grep='^init-build:'
   git log <ese commit>..HEAD --format='%h %s' -- blueprint/
```

---

## 5. Lo que se lee de DECISIONS.md

- **Rediseño abierto**: la última entrada cuyo `trigger` es exactamente `/design-ref` —no
  cuentan `/design-ref cierre …`, `/new-unit …` ni `conversación (…)`—, si no existe otra con
  `trigger: /design-ref cierre <su DEC-ID>`. Mientras alguna unidad de su `lote:` no se haya
  firmado después de esa decisión, faltan ésas; cuando están todas, toca su pasada de cierre.
  Se mide por `lote:`, no por `reopens:`.
- **Repaso pendiente**: las unidades del `reopens:` de una entrada cuyo `trigger` nombra una
  pasada `AUDIT-…`, que se han firmado después, y que ninguna pasada posterior lleva entre los
  ID de su alcance —salir como vecina no cuenta—: a ésas les toca `/audit-product repaso`, no
  otra pasada entera.
