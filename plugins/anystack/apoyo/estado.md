# El estado: dónde estamos, en disco

Dónde se guarda el estado de la obra, quién lo escribe y cómo se lee: el cursor, la bitácora de
cada unidad, el mapa, los commits y lo que se lee de `DECISIONS.md`. No hay tabla de unidades:
el estado son tres cosas, y cada una apunta a la siguiente.

```
   AHORA.md                      el cursor: qué se está haciendo ahora mismo
   evidence/<ID>/result.txt      la bitácora de cada unidad, y su estado
   el mapa                       no se escribe: se calcula cuando hace falta
```

**Donde aquí o en otra skill dice `Grep` o `Glob` y la sesión no los trae** —en Mac y en Linux, lo
normal—, es `grep -rnE` y `find`, una orden por llamada.

Lo que solo vive en la conversación se pierde al compactar o al cortarse la sesión. Por eso se
escribe aquí según ocurre, y quien retoma lee el disco, no su memoria.

---

**Índice:** 1 el cursor · 2 la bitácora de cada unidad, su estado y las carpetas de las pasadas · 3 el mapa ·
4 los mensajes de commit, y la señal · 5 lo que se lee de `DECISIONS.md` · 6 Google Drive.

## 1. El cursor: `AHORA.md`

En la raíz del producto, fuera de git —va en `.gitignore`—: es de esta máquina y de este
momento. Dieciséis líneas como mucho; se reescribe, nunca crece.

```markdown
---
oleada: 2026-12-05
desde: a1b2c3d
tope: 5
frente: [SCR-012, SCR-013, SCR-014]
hechas: [SCR-012]
fuera: []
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
  sigue. La excepción es el contrato que hace la propia unidad, que va dentro de ese primer
  paso y lo escribe al empezar (`criterios.md` §5).
- **De quién es cada línea**: las de oleada —`oleada` (la fecha en que se abrió), `desde` (el
  commit, con `git rev-parse --short HEAD`), `tope`, `frente`, `hechas` y `fuera`— son de
  `/build-loop`; una unidad lanzada a mano no las lleva. Las de unidad —`unidad`, `fase`,
  `paso`, `vuelta` y las cuatro de prosa— son de `/build-unit`. Entre dos unidades de una
  oleada, `unidad: —`.
- **`fase`**, con una unidad nombrada, es su paso de `/build-unit`, del 2 al 10: `leer ·
  construir · correr · probar · evaluar · triaje · arreglar · cierre · firmar`; `leer` con
  `paso: contrato` es el contrato que hace la propia unidad (`criterios.md` §5).
  Con `unidad: —`, es la de la oleada: `abrir · contrato · construir · higiene · subir`.
- **`vuelta`** es la vuelta de arreglos empezada: 0 antes de la primera, y se escribe al
  empezarla. 1 o 2 en una obra seguida; cada retomada de una unidad bloqueada en una vuelta de
  arreglos empieza la siguiente, y las dos siguientes si se evalúa otra vez.
- **`frente`** se calcula una vez, al abrir la oleada, y se congela ahí, en el orden en que se
  construye (§3): entre unidad y unidad no se recalcula el mapa entero. **`hechas`** es un
  resumen: qué unidades están hechas lo dice el disco (§2), que es quien manda.
- **`tope`**, cuántas entran como mucho en el `frente`, o `—` si nadie lo ha dicho. Antes de
  escribir el `frente`, el número de `$ARGUMENTS` es el `tope`. Sin número ni `tope` en el
  cursor, al calcular el frente (`/build-loop` §1), si tiene más de una, enséñaselo a la persona
  —cuántas y cuáles, en su orden— y pregúntale cuántas: cada una es una `/build-unit` entera,
  con su prueba en vivo y sus revisores, y el contrato escribe los criterios de todas antes de
  la primera. En modo autónomo (`decidir.md` §8) no se pregunta: `tope: 3`, dicho en su resumen: el
  contrato, la higiene y el cierre cuestan casi lo mismo con una unidad que con tres. Sin respuesta
  no se construye nada: antes de preguntar, si no hay ningún commit
  `<ID>: …` en `desde`..HEAD, borra el cursor —`/build-loop <n>` vuelve a empezar—, y con su
  respuesta escríbelo otra vez igual, con ese `tope`. Con el `frente` ya escrito, un número
  menor que su largo lo acorta y pasa a ser su `tope`: se le quitan del final, hasta que quede
  ese número, las que la oleada aún no ha lanzado —detrás de la del cursor o, con `unidad: —`,
  de la última con un commit `<ID>: …` en `desde`..HEAD; todas, si aún no hay ninguno—, cada una
  al `fuera:` con «tope». Uno mayor no lo alarga: lo de detrás no pasó por su contrato.
- **`fuera`**, `[<ID> — <por qué>, …]`: lo que el contrato sacó del frente (`criterios.md` §2
  y §4), la que paró sin dejar nada, con lo que dijo (`/build-loop` §3d), y las que quitó un
  `tope` más bajo. No queda en ningún otro sitio del disco: el resumen lo lee de aquí.
- Una oleada abierta se retoma siempre, sea de hoy o de otro día: no se abre otra encima.
- **Es el candado.** Mientras nombra una unidad, `/higiene` espera. Mientras existe, otra
  sesión no empieza otra unidad —solo la oleada que lo abrió lanza las suyas—, y esperan también
  `/audit-blueprint`, `/design-ref` y `/audit-product`. `/new-unit` puede escribir si no toca la unidad en curso ni sus reglas,
  pero no reconcilia: deja la señal encendida (§4).
- **Se suelta** al salir de una unidad por cualquier camino —firmar, bloquear, abrir una fundación,
  parar—: en oleada, `unidad: —` y `fase: construir`; sin oleada, se borra. Una excepción: la que
  para por la señal con cosas suyas en el árbol lo deja puesto, como dice
  `skills/build-unit/SKILL.md` en «El cursor». Al cerrar la oleada, se borra. Un cursor que nombra
  una unidad que nadie construye, o una oleada que nadie cierra, se seguiría enseñando para siempre.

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
   contrato:        empezó el contrato que hace la propia unidad (criterios.md §5)
   capa:            una capa cerrada, y con qué orden pasó
   correr:          el paso 4, o una suite repetida: cada orden, su exit= y su log; y cada
                    criterio que solo una orden puede probar, como
                    AC<n>: <orden> → exit=<código> (<log>) (skills/build-unit/construir.md)
   intento:         un intento gastado contra un fallo
   causa:           lo que crees que falla y qué lo sostiene; obligatoria antes del segundo intento
   valor:           un valor anotado del almacén o de la API, antes de la prueba en vivo
   hallazgo:        algo que devolvió un revisor, o por qué uno no se lanzó, y qué se hizo con él
   bloqueo:         un hallazgo que bloquea, con su condición de cierre; y si está abierto,
                    cerrado o sustituido
   decisión:        una decisión, de producto o de cómo, que no sale de la unidad; en una vuelta
                    de arreglos, cualquiera, con su DEC-nnn si va también a DECISIONS.md
   pendiente:       lo que no se pudo comprobar, dicho como pendiente
   reconstrucción:  la unidad ya estuvo firmada: de qué firma viene, qué la reabrió y si se
                    rehace entera o acotada; las siguientes, qué se prueba en vivo, que tocó
                    código compartido (`con costura:`) o que pasó a entera
                    (skills/build-unit/retirar-prueba.md §Rehacer)
   rehace:          a media obra cambió algo suyo: el DEC-nnn que lo dice, y qué. Las `capa:` de
                    antes son historia (skills/build-unit/SKILL.md §El cursor)
   retomada:        TERMINAL. Una unidad bloqueada que se vuelve a abrir
   bloqueada:       TERMINAL. Su formato, en skills/build-unit/bloquear.md, «3. La línea terminal»
   firmada:         TERMINAL. La fecha y qué se construyó
```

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
cuentan, ni para esto ni para el mapa.

### Las carpetas de las pasadas

Lo que no es de una unidad va en una carpeta cuyo nombre dice de qué es y en qué momento:

```
   evidence/OLEADA-<fecha>-<desde>/      una oleada: la fecha en que se abrió y su `desde`
                                         —dos del mismo día no comparten carpeta—. Dentro,
                                         contrato.md, higiene/ y resumen.md (/build-loop)
   evidence/HIGIENE-<fecha>-<commit>/    una /higiene lanzada a mano, fuera de una oleada
   evidence/BLUEPRINT-<fecha>-<commit>/  una pasada de /audit-blueprint, de /audit-product
   evidence/AUDIT-<fecha>-<commit>/      o de /retro
   evidence/RETRO-<fecha>-<commit>/
   evidence/DESIGN-<fecha>-<commit>/     una pasada de /design-ref: lo contestado, el lote y cada
                                         pantalla según se aprueba
   evidence/DESIGN-<DEC-ID>/             la pasada de cierre de un rediseño (/design-ref)
```

`<commit>` es el commit sobre el que corrió, `git rev-parse --short HEAD` al empezar; con
sufijo `-b` solo si esa carpeta ya existe y no es la que se retoma: la misma pasada, otra vez
sobre el mismo commit. La primera línea de su `result.txt` —también en la `higiene/` de una
oleada— es `alcance: <lo que mira> — <fecha>, sobre <commit>`; en una de `/audit-product`, lo
que mira son los ID de las unidades que audita, no las vecinas —los que se pidieron; sin ID,
todas las firmadas; con un `JOUR-*`, las de sus `pantallas:`; en un repaso sin ID, las que
repasa—, y es lo que leen `/status` y §5. Más líneas con prefijo: `parado:` y `cerrada:`.
Dentro de un mismo día el nombre no ordena dos pasadas: la más reciente es la del último commit
que tocó una de ellas, `git log -1 --name-only --format=%h -- 'evidence/AUDIT-*'` —entre
comillas: sin ellas, la shell expande el comodín, o falla si no casa con nada—.

---

## 3. El mapa: se calcula

Qué unidades hay, en qué orden y cuáles están hechas no se guarda en ningún sitio: sale de
cuatro búsquedas, tenga el producto 30 unidades o 500.

```
   el plan      Grep  ^(order|after):                      en blueprint/unidades/*.md
   lo hecho     Grep  ^(firmada|bloqueada|retomada):       en evidence/*/result.txt
   lo abierto   git status --porcelain evidence/
   lo retirado  ls history/                                la que tiene ahí su carpeta y no está
                                                           firmada, se rehace
```

Por eso `after:` va en una sola línea en la cabecera de cada unidad, y el nombre del fichero
empieza por su ID. De «lo hecho» cuenta, en cada fichero, la última línea que devuelve.

El frente —lo que construiría una oleada abierta ahora— es una lista, y su orden es el de
construcción. Las candidatas son las unidades a medias, sin empezar, o bloqueadas con su razón
ya resuelta: la credencial llegó, la decisión está en `DECISIONS.md`, se firmó la fundación que
esperaba (la tabla entera, en `skills/build-unit/bloquear.md` §Retomar). De ésas, una `kind: ui`
con el `design_ref` vacío espera a `/design-ref` —construida sin contrato visual, se reconstruye
entera cuando llegue—, salvo que una entrada de `DECISIONS.md` la nombre en su
`sin_design_ref:`. Para ese filtro basta la cabecera de las candidatas:
`Grep ^(kind|design_ref):` en sus ficheros, no en todos.

Se recorren las candidatas en tres grupos, cada uno por su `order` y, a igual `order`, por su ID:

```
   1. las a medias
   2. las que se rehacen —tienen history/<ID>/ y no están firmadas— y, con ellas, lo que les
      falte por firmar de su `after`, directa o indirectamente: mientras una tenga un test en
      rojo esperado, `main` no sube
   3. las demás
```

Entra cada una cuyo `after` esté entero firmado o ya en la lista, por delante de ella. Cada grupo,
junto con las que quedaron fuera de los anteriores, se recorre hasta que no entra ninguna más, y
entonces se pasa al siguiente: una cuyo `order` va por delante del de su `after` entra en el
recorrido siguiente, no se queda fuera. Así una cadena entra entera en una oleada, en vez de una
oleada por eslabón, y cada unidad se construye después de lo que necesita. Lo que se queda fuera
—sin diseño, bloqueada sin resolver— deja fuera también a lo que la lleva en su `after`. Una
bloqueada que solo espera a que se firme otra unidad —la fundación, la que se rehacía— cuenta como
resuelta si esa otra entra por delante: es un `after` más; o si es esa otra la que la lleva en su
`after`: entonces no la espera (`skills/build-unit/bloquear.md` §Retomar). Con tope, el frente son
las primeras de la lista: el corte no deja a ninguna sin su base.

Si una del frente sale de él —el contrato la saca (`criterios.md` §2 y §4)— o no llega a
firmarse —se bloquea, para, abre una fundación—, las que dependen de ella dentro del frente,
directa o indirectamente, se quedan para la siguiente oleada, sin bloquearse: el contrato las
saca con ella del `frente` del cursor, y en la obra `/build-loop` §3 no las lanza.

---

## 4. Los mensajes de commit son señal

```
   <ID>: firmada — <qué>          la unidad entera: código, tests y evidencia
   <ID>: bloqueada — <razón>      todo lo suyo menos el código de producto a medias
   <ID>: <otra cosa>              un arreglo posterior de esa unidad
   <ID>: abre <otro ID>           la unidad descubrió una fundación que faltaba, y paró
   <ID>: revertida — <DEC>        su código, deshecho por un «no» a una irreversible
                                  (/build-loop §6); lo lee build-unit/retirar-prueba.md §Rehacer
   <ID>: contrato                 sus criterios, escritos por ella sin tocar reglas de otros
                                  y, si acaso, un literal de su maqueta
   reslice:                       el blueprint quedó reconciliado
   init-build:                    el plan inicial
   contrato:                      el contrato: `contrato: criterios <ID>`, los criterios de una
                                  unidad; `contrato: oleada <fecha>`, lo que corrigió al abrir
                                  una oleada; `contrato: <ID>`, el que hizo una unidad y
                                  tocó reglas compartidas (apoyo/criterios.md §5)
   higiene:                       la pasada de todo el repo, al cerrar una oleada o lanzada a mano
   punto de partida               lo que había en la carpeta antes del molde
   arranque:                      el molde
   blueprint:                     el blueprint escrito, repasado, aprobado o encontrado sin commitear
   design-ref:  new-unit:         cambios del blueprint hechos por esas skills
   AUDIT-<fecha>-<commit>         lo de una pasada de /audit-product, con el nombre de su carpeta
   RETRO-<fecha>-<commit>         la pasada sobre el método; no toca el blueprint
   oleada: <fecha> — resumen: …   el resumen de una oleada, con los ID que firmó y lo que
                                  contestó la persona (§5)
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
una orden con otra anidada o con una variable de bucle (`$(…)`, `$f`) no se puede repetir tal
cual ni comprobar antes de correr.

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

- **Rediseño abierto**: cada entrada cuyo `trigger` es exactamente `/design-ref` —no cuentan
  `/design-ref cierre …`, `/new-unit …` ni `conversación (…)`—, si no existe otra con
  `trigger: /design-ref cierre <su DEC-ID>`; puede haber más de uno. Mientras alguna unidad de su
  `lote:` no se haya firmado después de esa decisión, faltan ésas —la que se borró no cuenta; la
  renombrada o partida se espera con los ID que la sustituyen, que los dice la entrada de
  `/reslice`, y su firma se busca por el viejo y por el nuevo—; cuando están todas, toca su pasada
  de cierre. Se mide por `lote:`, no por `reopens:`.
- **Repaso pendiente**: las unidades del `reopens:` de una entrada cuyo `trigger` nombra una
  pasada `AUDIT-…`, que se han firmado después, y que ninguna pasada `AUDIT-` posterior lleva en
  la línea `alcance:` de su `result.txt` —salir como vecina no cuenta—: a ésas les toca
  `/audit-product repaso`, no otra pasada entera.

**Lo que va a subir**, de lo que `/build-loop` enseña antes de subir (§5 y §6 de esa skill):
lo que no ha visto aún una persona.

```
   git branch -r --list origin/main    ¿hay origin/main? La devuelve, o no devuelve nada
   la devuelve                         git diff origin/main..HEAD -- blueprint/DECISIONS.md
                                       Si por delante de origin/main hay una oleada cerrada
                                       en local —git log origin/main..HEAD --format=%h --
                                       'evidence/OLEADA-*/resumen.md' devuelve alguno—, desde
                                       el más reciente, como la fila de abajo
   nada —no hay remoto, o nunca        git diff <su commit>..HEAD -- blueprint/DECISIONS.md
   recibió nada— y hay una oleada
   cerrada
   nada, y ninguna oleada cerrada      las entradas que van detrás de la de `approved_through`
                                       de PRODUCT.md en el fichero —cada una nueva va al
                                       final; todas, si es «—»—. Cuáles son, sin leerlo
                                       entero, con sus líneas:
                                       Grep -n -E '^(## DEC-|irreversible: true|decided_by: "?juicio)'
```

De lo que salga, las entradas hasta la de `approved_through` ya las vio una persona —las de
`/init-build`, al darle su visto bueno al cerrarlo—: no se enseñan otra vez.

**La última oleada cerrada** es la del último commit que tocó un `resumen.md` de oleada:
`git log -1 --format=%h -- 'evidence/OLEADA-*/resumen.md'`. `/build-loop` §6 lo commitea con lo
que contestó la persona, antes de subir: hasta ese commit, lo que sube lo vio una persona —o,
en modo autónomo, subió sin que nadie lo viera y está en ese `resumen.md` (`decidir.md` §8)—.

Medido desde `desde`, las de `/init-build`, del diseño o de un contrato anterior subirían sin
que una persona las hubiera visto. Y sin la marca de la oleada cerrada, un repo sin remoto, que
nunca tiene `origin/main`, volvería a enseñar en cada oleada todas las ya aprobadas.

---

## 6. Si el repo vive en una carpeta que sincroniza Google Drive

Todo lo de arriba da por hecho que el disco es lo que dejó la última orden. En una carpeta que
sincroniza Google Drive para Escritorio no siempre lo es: Drive puede volver a bajar un fichero
que un commit borró o movió —una `evidence/<ID>/` ya pasada a `history/`, un módulo que partió
la higiene, el fichero de una unidad borrada—, un `AHORA.md` de una obra ya cerrada, o quitar
ficheros que git sigue. Leídos como estado, son una unidad «a medias» que nadie dejó, un cursor
que manda retomar lo cerrado y un cambio «de la persona» en `blueprint/` que nadie hizo.

`"${CLAUDE_PLUGIN_ROOT}"/apoyo/sincronia.sh` lo mira, y solo lee. Si el repo no está en una
carpeta de Drive —o Drive no está en la máquina— dice «no aplica», sale con 0 y no hay nada
más que hacer: la mayoría de los productos no pasan de ahí.

```
   cuándo    lo primero al abrir /build-loop y /build-unit —antes de leer el cursor, de buscar
             unidades a medias y de commitear nada «encontrado sin commitear»—, antes del
             commit de una firma y antes de subir. El hook de inicio de sesión corre su
             pasada rápida y pone delante lo que diga
   sale 0    nada de Drive en el repo. Sus líneas `aviso:` no paran nada y se dicen. La de
             «faltan en disco»: si no hay una unidad a medias que los haya borrado, los quitó
             Drive; se recuperan con `git restore -- <ruta>` y se dice cuáles. La de «esa
             unidad ya está hecha» se arregla retomando: `/build-loop`, o `/build-unit` con ella, lo
             suelta
   sale 1    hay algo que trajo Drive: un `conflicto:`, un `resucitado:` o un `cursor viejo:`.
             No es de ninguna unidad ni de la persona: no se commitea, no cuenta como «a
             medias», el cursor viejo no se retoma, y no se borra. Dilo con sus rutas y
             pregunta qué hacer —también en modo autónomo (`decidir.md` §8)—; con su
             respuesta, la orden otra vez
   sale 2    Drive está en la máquina y no pudo averiguar qué sincroniza: sin comprobar, que
             no es «al día». Se dice como pendiente y se sigue
```

**Borrar lo que trajo Drive tiene orden.** Drive puede tratar la copia vieja y la que git movió
—`evidence/<ID>/` y su `history/<ID>/`— como el mismo fichero, y al borrar una quitar la otra.
Cuando la persona diga que se borre: `git push` de lo commiteado, para que esté fuera de Drive;
borrar lo que trajo; esperar un par de minutos a que Drive lo propague; `git ls-files --deleted`
y `git restore -- <ruta>` de lo que falte y no borrara la obra; y `sincronia.sh` otra vez.

Mira en momentos contados, y Drive actúa cuando quiere: que salga «al día» no promete que siga
así un minuto después. Lo que quita el problema es sacar el repo de la carpeta sincronizada; eso
es de la persona, y se le dice la primera vez que aparezca algo.
