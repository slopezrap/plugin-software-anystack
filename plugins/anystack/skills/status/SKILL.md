---
name: status
description: Dice en qué punto está el producto — lo que hay en curso, el mapa de unidades, los avisos pendientes y la siguiente orden. Solo lectura. Para cuando la persona quiere saber dónde vamos, qué falta o qué toca.
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Bash(wc *), Bash(ls *), Bash(grep *), Bash(git status *), Bash(git log *)
---

# /status

Dice dónde está el producto y qué toca ahora. **No escribe nada.**

Cómo se guarda el estado, cómo se calcula el mapa y qué se lee de `DECISIONS.md` está en
`${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md`: ábrelo con `Read` antes de nada.

**Donde aquí o en `apoyo/` dice `Grep` o `Glob` y la sesión no los trae** —en Mac y en Linux, lo
normal—, es `grep -rnE` y `find`, una orden por llamada.

## 1. El cursor

Lee `AHORA.md`, si existe. Sin él, no hay nada en curso. Con él, di:

- si hay una **oleada abierta**: de qué fecha, en qué fase, qué unidades entraban y cuántas
  van. Si es de otro día, se cortó sin cerrarse: `/build-loop` la retoma donde iba, y
  `/build-loop cerrar` la cierra con lo firmado;
- si hay una **unidad en curso**: cuál, en qué fase y en qué paso, y cuántas vueltas de
  arreglos lleva. Si el cursor y la bitácora de esa unidad no dicen lo mismo, dilo: manda la
  bitácora.

## 2. El mapa

Si `blueprint/unidades/` no existe o está vacío, no hay plan: lo siguiente es `/blueprint`, o
`/audit-blueprint` e `/init-build` si el blueprint ya está escrito. Dilo y termina.

Si no, con las cuatro búsquedas de `estado.md` §3 —el `order:` y el `after:` de
`blueprint/unidades/`, las líneas terminales de `evidence/*/result.txt`, lo que haya sin commitear
en `evidence/` y las carpetas de `history/`—, una por llamada y sin encadenar: `Grep` para las dos
primeras, un `git status` suelto para la tercera y un `ls` para la cuarta. Las carpetas de las
pasadas no son unidades (`estado.md` §2). Cuenta, corto:

- cuántas unidades hay y cuántas están firmadas;
- cuáles están **bloqueadas**, cada una con la razón de su línea `bloqueada:`. Las que la
  tienen sin resolver esperan a algo de fuera o a una persona; las que no, ya están en el
  frente, y también la que solo espera a que se firme otra que entra por delante en él
  (`estado.md` §3);
- cuáles están **a medias** y no las nombra el cursor —también las que tienen `retomada:` como
  última línea—: una sesión murió con ellas abiertas. `/build-unit <ID>` las retoma;
- **el frente**: qué construiría una oleada abierta ahora, en su orden —también las que solo
  esperan a otra del mismo frente—;
- qué pantallas se quedan fuera esperando a `/design-ref` porque no tienen contrato visual, y
  cuántas unidades esperan detrás de ellas.

## 3. Lo que hay que saber antes de seguir

- Si **no hay ningún commit `init-build:`** —`git log -1 --format=%h --grep='^init-build:'` no
  devuelve nada—: el blueprint está escrito, pero aún no se puede construir. Lo siguiente es
  `/init-build` si el del último repaso commiteado
  —`git log -1 --name-only --format=%h -- 'evidence/BLUEPRINT-*'`— tiene una línea que empiece por
  `en verde` —o por `veredicto: en verde`—, y `/audit-blueprint` si no; nunca `/build-loop`.
- Si hay **otra pasada a medias** —una carpeta `evidence/BLUEPRINT-*`, `AUDIT-*` o `DESIGN-*` sin
  commitear, un fichero sin seguir con `redactado_por: /new-unit`, o una entrada sin commitear de
  `DECISIONS.md` con `trigger: /new-unit`—: nómbrala. La termina relanzar esa misma skill, y
  mientras tanto `/build-loop` no commitea nada de `blueprint/` ni de `design/`.
- Si `blueprint/PRODUCT.md` **no está aprobado** —el `status` de su cabecera no dice
  `approved`—: dilo. Lo preguntará `/build-loop` al abrir, o `/init-build` si aún no corrió —en
  modo autónomo (`decidir.md` §8) no lo pregunta nadie: para aprobarlo, `Modo: con pausas` en
  `obra/stack.md` y `/build-loop`—. Y di el modo: lo que diga la línea `Modo:`, o autónomo.
- Si **el blueprint cambió sin reconciliar** —la señal de `estado.md` §4, o cambios sin
  commitear en `blueprint/`—: dilo. `/build-loop` lo reconcilia solo; a mano, `/reslice`.
- Si hay algún **rediseño abierto** (`estado.md` §5; puede haber más de uno): si quedan unidades de
  su `lote:` sin firmar después de esa decisión, dilo con ellas; si ya están todas, **toca su pasada
  de cierre: `/design-ref`**, que nadie más la lanza.
- Si una unidad tiene dos retiradas o más en `history/<ID>/`: nómbrala, con las reglas que las
  causaron —el `reopens:` que las nombra—. Dos reglas que se pisan la reconstruyen por turnos, y
  cuál gana lo decide una persona.
- Si dos o más unidades firmadas no aparecen en la línea `alcance:` de ninguna pasada
  `evidence/AUDIT-*` posterior a su última firma (`estado.md` §2) —una que se rehízo después vuelve
  a contar, salvo las del repaso, abajo—: nómbralas —si pasan de diez, di cuántas y de cuál a cuál—.
  No las ha mirado nadie juntas, y `/audit-product` con sus IDs es candidato a siguiente orden.
- Si hay unidades **pendientes de repaso** (`estado.md` §5): el candidato para ésas es
  **`/audit-product repaso <IDs>`**, no otra pasada entera.

## 4. Lo que se paga en cada turno

Las líneas de abajo las corre Claude Code antes de que leas esta skill: lo que ves son los
números de ahora. No las repitas; si en vez de números ves un aviso, cuenta tú lo mismo con
`Read` y `Grep`.

```!
wc -l "${CLAUDE_PROJECT_DIR}"/CLAUDE.md 2>/dev/null || true
wc -m "${CLAUDE_PROJECT_DIR}"/obra/stack.md 2>/dev/null || true
wc -l "${CLAUDE_PROJECT_DIR}"/obra/stack-infra.md 2>/dev/null || true
grep -c '^| DEC-' "${CLAUDE_PROJECT_DIR}"/blueprint/DECISIONS.md 2>/dev/null || true
grep -cE '^\| DEC-.{195}' "${CLAUDE_PROJECT_DIR}"/blueprint/DECISIONS.md 2>/dev/null || true
```

Las dos últimas cifras son las filas del índice de `DECISIONS.md` y, de ellas, las que pasan de
200 caracteres.

```
   ¿CLAUDE.md pasa de ~200 líneas? El molde       dilo, con su tamaño y sus tres secciones
   trae 100                                       más largas: carga en cada sesión, y lo que
                                                  la obra no ejecuta va a stack-infra.md
   ¿stack.md pasa de 40.000 caracteres?           dilo, con su tamaño: carga en cada sesión.
                                                  Lo reparte /higiene, por zonas
   ¿stack-infra.md pasa de 2.000?                 dilo: es más de lo que enseña un Read
   ¿hay filas largas en el índice de decisiones?  dilo, con cuántas: una fila que trae el
                                                  cuerpo hace que el índice deje de caber
```

Si nada pasa del listón, no digas nada de esto. El de `stack.md` y a dónde va lo que sale:
`build-unit/trampas.md` §El tamaño.

---

Termina con **la siguiente orden que tiene sentido**, una sola.
