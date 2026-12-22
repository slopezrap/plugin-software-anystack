---
name: reslice
description: Reconcilia lo construido con un blueprint que cambió — obedece los reopens:, retira la prueba de las unidades cuyo contrato cambió, archiva las borradas, conserva la firma de las renombradas y apaga la señal, sin perder nada. La invocan /build-loop, /design-ref, /new-unit y /audit-product; a mano, cuando una persona cambió el blueprint fuera de una unidad.
argument-hint: "[motivo]"
allowed-tools: Read, Grep, Glob, Bash(git *), Bash(mkdir *), Bash(grep *)
---

# /reslice

Reconciliar es una sola cosa: **que ninguna unidad siga contando como hecha con una evidencia
que ya no prueba lo que dice.** `$ARGUMENTS`, si lo hay, es el motivo: va en el mensaje del
commit del paso 6.

Abre con `Read`: `${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md` —el estado de una unidad y la señal de
blueprint sin reconciliar— y `${CLAUDE_PLUGIN_ROOT}/skills/build-unit/retirar-prueba.md` —cómo
se retira una prueba, que no se reescribe aquí—.

**Donde aquí o en `apoyo/` dice `Grep` o `Glob` y la sesión no los trae** —en Mac y en Linux, lo
normal—, es `grep -rnE` y `find`, una orden por llamada.

## 1. Qué cambió

- Sin obra empezada (`estado.md` §2), no hay nada construido que reconciliar: es
  `/init-build`, o nada. Dilo, deja el commit del paso 6 y para.
- **Lo que haya sin commitear en `blueprint/`**: si te lanzó una persona a mano y no es de una
  unidad en curso ni de un `/new-unit` a medias —una entrada sin commitear con `trigger:
  /new-unit` o un fichero con `redactado_por: /new-unit`—, es suyo y lo sabe: commitéalo antes, solo esas rutas, `blueprint:
  encontrado sin commitear`. **Si te invocó otra skill, no lo toques**: puede ser de alguien
  que aún está escribiendo, y un fichero cortado para pegarlo en otro sitio parece una unidad
  borrada. Reconcilia lo commiteado, y di lo que quedó fuera.
- **Lo que cambió está en los commits que encendieron la señal** (`estado.md` §4): los que
  tocan `blueprint/` desde el último `reslice:` o `init-build:` y no empiezan por el ID de una
  unidad. Lo que una unidad cambió en su propio commit ya lo reconcilió ella, y tomarlo por un
  contrato cambiado le quitaría la prueba a lo recién firmado. De cada uno de esos commits:

```
   git show <commit> -- blueprint/
```

## 2. Las órdenes: `reopens:`

Antes que ningún diff, los `reopens:` de `blueprint/DECISIONS.md`. **Un `reopens:` es una
orden, no una candidatura**: esas unidades se reabren sin comprobar si su contrato cambió —un
rediseño reabre pantallas con el contrato intacto, a propósito—.

Una orden cumplida está gastada, unidad a unidad. De cada `reopens:` obedece solo la unidad
cuya evidencia de ahora es anterior a la decisión, por el orden de los commits —no por la
fecha: el mismo día cabe una firma antes y otra después—:

```
   la decisión   git log --format=%H -S 'id: <DEC-ID>' -- blueprint/DECISIONS.md
                 —la última línea, la más antigua, si sale más de una—
   la evidencia  git log -1 --format=%H -- evidence/<ID>/
   ¿va detrás?   git rev-list --count <evidencia>..<decisión>
                 0: va detrás de la decisión, o es el mismo commit; otro número: va antes
```

- Sin `evidence/<ID>/`, no hay nada que retirar.
- La segunda no devuelve ninguno, o `git ls-files evidence/<ID>/` no devuelve nada —la carpeta
  está toda sin commitear, y lo que devolvió la segunda es el commit que le retiró la
  anterior—: es una unidad a medias que aún no commiteó nada. No corras la tercera con un lado
  vacío ni leas su error como «obedece»: no muevas nada y dilo —si la nombra `AHORA.md`, la
  fila «en curso» del paso 4—.
- Su último commit —casi siempre el de su firma— va detrás de la decisión, o es el mismo: esa
  evidencia ya se hizo contra ella. Orden cumplida: se deja. Mirar la firma no basta: una
  reconstrucción que se bloqueó, o la que sigue a medias tras la retirada, no tiene firma nueva,
  y se le quitaría otra vez.
- Va antes: se obedece.
- Si la primera no encuentra la decisión, está sin commitear: commitéala antes, salvo que te
  invocara otra skill o la entrada lleve `trigger: /new-unit`: entonces sáltala y dilo, porque
  es de alguien que aún está escribiendo.

`DECISIONS.md` no se limpia nunca: sin esta salida, cada `/reslice` futuro volvería a retirarle la prueba
a las mismas unidades.

## 3. Lo demás, unidad a unidad

De los commits del paso 1:

**Unidades nuevas** —un fichero nuevo en `unidades/`—: no hay nada que hacer. El mapa las ve, y
el paso 5 comprueba que su `after` y su `uses` resuelven.

**Unidades que ya no están** —su fichero se borró—: archiva su evidencia como dice
`retirar-prueba.md`, mirando antes qué de su `result.txt` sirve fuera de ella: ésta no va a
volver a abrirse nunca. Su código no lo borra esta skill: si sobra, lo dirá la higiene de la
oleada, y se dice en el resumen.

**Un ID que desaparece mientras aparece otro** con los mismos criterios y las mismas reglas es
la misma unidad renombrada: `git mv evidence/<viejo> evidence/<nuevo>`, y se le deja su
firma. Tratado como borrar y crear, se pierde una unidad firmada. Dilo: el mensaje de su commit
de firma lleva el ID viejo, y `retirar-prueba.md` lo buscará por el nuevo.

**Unidades cuyo fichero cambió.** Compara criterio a criterio, no que siga pareciéndose: una
edición hecha con ayuda de IA reescribe un criterio conservando su forma. Cambia el contrato si
cambia: un criterio, un error o un estado; una regla citada; la plataforma o la ruta; una
dependencia nueva en `after`; o un `design_ref` que apunta a otro sitio —el caso de quien lo
reescribe a mano, saltándose `/design-ref`—. Redacción, erratas o una aclaración que no cambia
ningún hecho observable, no.

**Reglas de `compartido/` que cambiaron.** Por el ID de la regla —`DOM-pedido/INV-2`,
`INT-pasarela/F-1`—, no por el fichero: `Grep` de ese ID en `blueprint/unidades/`. Quien usa el
fichero y cita otra regla no cae. Lo que cambia sin ID propio —el `umbral` o los `limites` de
un `ENG-*`, el `tiempo_de_espera_ms` o los `reintentos` de un `INT-*`— cambia para toda unidad
que cita ese fichero. Una regla que solo se amplió no cambió: una fila más en una tabla —salvo
en una con precedencia, las reglas de un motor o las guardas del arnés, donde una fila nueva
cambia lo que deciden las demás—, una entrada nueva en la navegación, un campo que nadie usaba.
Cambia el contrato de quien la cita si lo que ya decía dice ahora otra cosa; se compara como
los criterios, frase a frase. Una regla que solo se mudó —de una unidad a `compartido/`, con el
mismo contenido— no cambia ningún contrato.

**Reglas de `comun/` que cambiaron.** Las que tienen ID y alguien cita —`PERM-2`, `ARM-3`,
`CORE-1`—, igual: por el ID. Lo que no cita nadie porque vale para todas —la forma común de un
error, lo que cumple toda pantalla— no se deduce: **hace falta un `reopens:` escrito.** Si el
cambio no trae su decisión, nombra tú las unidades con evidencia que ese cambio alcanza de
verdad en la entrada de esta pasada (abajo), con el apoyo que tengas —casi siempre `juicio:`—,
y dilo en el resumen.

Lo que no cambió, no se toca. Y en estos tres casos, como en el paso 2: si el último commit de
la evidencia de una unidad va detrás del commit que cambió su regla —`git rev-list --count
<evidencia>..<ese commit>` da 0—, esa evidencia ya se hizo contra el cambio: se deja.

**Lo que cambió sin una decisión que lo diga deja su rastro, retires algo o no**: una entrada en
`DECISIONS.md` por pasada, con `trigger: /reslice`, cada regla que cambió, por su ID, y en qué
commit —por ella re-derivan sus criterios las que la citan y aún no se han construido o están
bloqueadas (`${CLAUDE_PLUGIN_ROOT}/apoyo/criterios.md` §3)—; y las que pierden la prueba, en su
`reopens:`, cada una con qué regla o qué criterio suyo cambió, por su ID o su número; su cuerpo y su
`written_to`, como dice `${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md` §4. Es lo que cita la línea
`reconstrucción:` de cada una al rehacerse, y lo que la deja rehacerse acotada (`retirar-prueba.md`
§Rehacer): sin eso, se rehace entera.

## 4. Retirar

A cada unidad de los pasos 2 y 3 con contrato cambiado, según su estado:

```
   firmada, o con evidencia sin firmar   retírale la prueba, con retirar-prueba.md.
                                         Que no esté firmada no la salva: esa evidencia
                                         probaba la regla vieja igual
   sin empezar                           nada: leerá el blueprint ya cambiado
   bloqueada                             nada que retirar; su código apartado sigue en su
                                         stash. Si el cambio resuelve lo que la bloqueaba,
                                         dilo
   en curso —la nombra AHORA.md—         el cambio también le aplica. Si te invocó la
                                         oleada, la unidad en curso es suya y lo sabe: díselo
                                         y que la rehaga desde el paso de leer. Si la sesión
                                         que la construye es otra, no muevas su evidencia:
                                         dilo, y que esa sesión pare y relance
```

## 5. Comprobar el plan

Con lo que quedó: cada `after` y cada `uses` resuelven, no hay ciclos, y cada `id` casa con su
fichero. Lo roto es un hecho y se arregla aquí.

## 6. Cerrar

Un commit con lo movido y lo escrito —`history/`, `evidence/`, `blueprint/DECISIONS.md`—, con un
mensaje que empiece por `reslice:` —`reslice: <motivo>` si te dieron uno— y las rutas también en la
orden: `git commit -m "reslice: …" -- <ruta> <ruta> …`. Una unidad a medias puede tener algo suyo
preparado en el índice, y sin ellas se iría en este commit. **Si no había nada que reconciliar,
commitea igual, vacío** (`git commit --allow-empty --only -m "reslice: …"`): ese commit es lo que
dice que este blueprint ya se miró. Sin él la señal sigue encendida, y `/build-loop` reconciliaría
lo mismo antes de cada unidad.

Di, corto: qué unidades perdieron la prueba y por qué —por una orden, por su contrato, por una
regla—; cuáles se archivaron; cuáles se renombraron; y qué hay que reconstruir. No firmes
nada. Si te invocó otra skill, dile qué retiraste y por qué, y devuélvele el control: lo
reabierto vuelve a ser «sin empezar», y entra en un frente cuando le toque.
