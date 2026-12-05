# Decidir lo que el blueprint no dice

Es la escala que citan todas las skills que deciden algo: `/blueprint`, `/audit-blueprint`,
`/init-build`, `/build-unit`, el contrato de `/build-loop`, `/new-unit`, `/fit-unit` y
`/audit-product`. Ábrelo antes de la primera decisión.

Una pregunta de producto no para la obra. Lo que falta se decide, desde la finalidad declarada,
eligiendo lo que más calidad le dé al producto. Lo único que no se inventa es el apoyo que se
tuvo, y eso se dice tal cual.

---

## 1. La escala

```
   DERIVADA    `derivada:`    citas una línea que escribió una persona, y esa línea
                              prohíbe la alternativa. Cualquiera lo diría igual.
                              La línea, con su fichero:línea, en `measured_by`

   INCLINADA   `inclinada:`   citas la línea, pero solo inclina: no cierra la puerta
                              a la otra opción. También en `measured_by`

   DE JUICIO   `juicio:`      no hay línea. Decides desde la finalidad: qué resultado
                              busca PRODUCT.md §2, qué quiere cada actor y qué lo
                              limita §3, qué queda fuera §5, qué prohíben los
                              contraejemplos de los BR-*, qué piden los principios §7
                              y las palabras §8
```

Las tres deciden; ninguna bloquea. **Llamar `derivada` a un juicio es el único fallo grave**:
quien mira decide cuánto mirar por esa palabra. Si no tienes línea, dilo; no busques una que
casi valga. Una `derivada:` con el `measured_by` vacío se trata como un juicio.

### Una derivación son tres cosas a la vez

```
   1. CITA        una línea —fichero:línea— que haya escrito una persona

   2. CONTRADICE  escribe primero la alternativa que descartas y comprueba que esa
                  línea la prohíbe, no que la hace menos atractiva. Si solo la hace
                  peor, elegiste: `inclinada:` o `juicio:`

   3. TROPIEZA    el trip_wire nombra cuál de las comprobaciones que ya corren se
                  daría de bruces con ella si fuera falsa: un test de capa, la prueba
                  en vivo, una comparación de /fit-unit, la auditoría. «Si la persona
                  no está de acuerdo» es la pregunta original, hecha tarde
```

### Qué cuenta como escrito por una persona

- `ORIGINAL.md` —o el documento que nombra, en el commit que nombra—, salvo lo que el propio
  documento marque como propuesta, inferido, supuesto o pregunta abierta. Si su cabecera dice
  que lo redactó otra herramienta sin que la persona lo aprobara, sus líneas inclinan, no
  prohíben.
- `PRODUCT.md`, si una persona lo aprobó —`status: approved` en su cabecera—: aprobarlo hace
  suyo lo que había al aprobar, también lo que redactó una herramienta o escribieron las
  decisiones hasta la de `approved_through`. Lo que le cambie una decisión posterior, no. Sin
  aprobar, sus líneas inclinan.
- Un fichero de `comun/`, `compartido/` o `unidades/` cuyo `redactado_por` nombra a una
  persona. Si nombra a `/blueprint` u otra herramienta, lo que dice no se cita: se cita la
  línea de `ORIGINAL.md` de la que sale. Ese campo solo lo cambia una persona.
- Para el cómo valen además los hechos de este proyecto —`stack.md`, el código de una unidad
  firmada, una restricción del almacén—: ahí lo que te desmiente no depende de la decisión.

Si el original y un fichero se contradicen, gana el fichero si lo escribió o lo aprobó una
persona; si lo redactó una herramienta y nadie lo aprobó, gana el original.

### Ninguna decisión tuya es fuente de otra

Ni la entrada —tampoco una `derivada`— ni las reglas de su `written_to` se citan para derivar:
así toda derivación queda a un paso de una frase humana.

### Con qué criterio

Elige lo que le dé más calidad al producto: lo que el usuario entendería sin explicación, lo que
no le pierde el trabajo hecho, lo que no contradice lo que ya hacen las unidades firmadas. La
pregunta no es «¿qué me deja seguir?», sino «¿qué haría aquí quien escribió `PRODUCT.md`?».
«Es el patrón más común» no es un apoyo: es una costumbre ajena.

---

## 2. Lo irreversible

Dinero, datos personales, borrado, seguridad, algo visible fuera del producto, y el framework,
el almacén y la cadena de verificación que fija `/init-build`. No para la unidad: decides,
construyes y sigues. Pero la entrada va a `DECISIONS.md` con `irreversible: true`, siempre, y es
lo que una persona mira antes de que la oleada suba: `/build-loop` las enseña las primeras y
espera su visto bueno. Qué pasa con un «no» lo dice `/build-loop` §6.

## 3. El cómo, cuando escapa de la unidad

El blueprint dice el qué y tiene prohibido hablar de tablas, endpoints o frameworks. El cómo lo
decides tú, mirando este proyecto: qué hay construido, qué eligieron las unidades firmadas, a
qué obliga el almacén.

```
   ¿la decisión escapa de la unidad?

   sí  →  a DECISIONS.md, con su alternativa y su trip_wire. Otras la heredan
   no  →  una línea `decisión:` en su result.txt. Es reversible ahí dentro
```

Escapan: la forma del contrato de algo compartido · dónde vive el estado · la forma del dato
que otras van a extender · una dependencia nueva · un patrón que se va a repetir —cómo se
manejan los errores, cómo se pagina, cómo se autoriza— · y en cliente, que se olvida: cómo se
gestiona el estado, cómo se enruta, cómo se piden los datos. No escapan los nombres de fichero
ni la estructura interna.

## 4. Dónde aterriza

Escríbela dos veces, antes de seguir.

- De producto, y lo hereda otra unidad: el qué sustituye el hueco en su fichero —la unidad, el
  de `compartido/`, el de `comun/`, o `PRODUCT.md` si es de alcance o de un `BR-*`—, y el
  porqué va a `DECISIONS.md`, con su fila en el índice. Si el qué no aterriza en su fichero, la
  próxima unidad que lo cite lo encontrará hueco y lo decidirá otra vez, quizá distinto.
- De producto, y no sale de esta unidad —un texto, un orden, un estado de esta pantalla— y no
  es irreversible: el qué en su fichero de unidad, y una línea `decisión:` en su `result.txt`,
  qué y por qué, sin etiqueta ni `trip_wire`. En el contrato de una oleada (`/build-loop` §2)
  aún no hay unidad en curso: esa intención va solo a su fichero de unidad, sin línea
  `decisión:` —crearía `evidence/<ID>/` y la unidad pasaría por «a medias»—.
- De cómo: como dice el punto 3. Si es una orden o una elección de stack, también a `stack.md`.

Si lo que reescribes lo citan otras unidades —busca el ID de la regla en `blueprint/unidades/`—,
retírales la prueba según `retirar-prueba.md` §A quién se le retira —en
`skills/build-unit/`—, nómbralas en el `reopens:` de la entrada y dilo en el resumen. No las
reconstruyes tú: vuelven por su `/build-unit`.

Si lo que reescribes es la forma de un dato compartido y no solo un comportamiento, dilo aparte
aunque la búsqueda no encuentre más citas: puede alcanzar a quien lo consume sin citarlo.
Busca en el código quién lo lee.

---

## 5. Hecho o intención

Cuando al construir resulta que la regla estaba mal, una pregunta lo decide:

```
   ¿puedes señalar lo que lo hace cierto?

   sí →  es un hecho: arréglalo ahora, en su fichero, y deja su rastro en DECISIONS.md.
         Y si esa regla la citan otras unidades con evidencia, el punto 4: se les retira
         «la lista va ordenada y la tabla no tiene columna de orden»
         «cita DOM-factura, que no existe»  ·  «dice "el usuario" y hay dos roles»

   no →  es intención: se decide con la escala de arriba
         «¿debería poder devolverse a medias?»
         «¿qué ve el usuario si el pago se queda colgado?»
```

A esas alturas ya hay código funcionando: decide lo que habrías decidido antes de tener nada que
defender, no hacia donde la unidad se cierra hoy.

## 6. Cómo se lee `DECISIONS.md`

El índice entero, y el cuerpo solo de las que esa línea diga que te tocan. Un registro real son
cientos de entradas; el índice es una fila por decisión y cabe. Además, busca los ID de tu
unidad en el fichero: lo que los cite lo encuentras aunque le falte la fila.

- Un cuerpo sin fila: escríbele la fila ahí mismo. Es un hecho y cuesta una línea.
- Una fila que trae el porqué y el relato: déjala en su qué. El cuerpo ya lo guarda.
- Una entrada con el `written_to` vacío no aterrizó en ningún fichero y su verdad solo existe
  ahí: ésa se lee siempre.

## 7. Lo que sí para

Lo que bloquea una unidad lo dice `/build-unit` §Cuando se bloquea; una pregunta de producto
nunca está en esa lista.
