# PROMPT_SDD — de `QUE-TENEMOS.md` a `blueprint.md`, para `/anystack:blueprint`

> **El camino entero:** `PROMPT_INI.md` → `QUE-TENEMOS.md`, revisado por ti → **este prompt** →
> `blueprint.md`, revisado por ti → en el repositorio del producto,
> `/anystack:blueprint blueprint.md`.
>
> **Cómo se usa.** En la conversación en la que salió `QUE-TENEMOS.md` —o en una nueva,
> adjuntándolo ya revisado—, pega lo que hay debajo de la raya. Sale `blueprint.md`: el
> blueprint entero en un solo fichero, con la forma de abajo, que es la de los ficheros que
> escribe la skill —un apartado por fichero, con sus secciones, sus campos y sus ID—. Así la
> skill no tiene que adivinar dónde va cada cosa: la reparte, comprueba y pregunta solo lo que
> falte.
>
> **Revísalo como el anterior:** corrige lo que no sea así, quita la marca de lo que aceptes y
> cambia la línea «Revisado por» a tu nombre y la fecha. Sin ese cambio, el plugin lo lee como
> escrito por una herramienta: sus líneas inclinan decisiones, pero no las cierran. A un corte
> de unidad o a una decisión del modelo quítale la marca solo si lo quieres exactamente así:
> desmarcado pasa a ser tuyo y la skill lo respeta; marcado, la skill lo vuelve a pensar con
> sus reglas.
>
> **Después, en el repositorio del producto:**
>
> 1. Si no hay `blueprint/README.md`, primero `/anystack:arranque`, y vuelve a entrar como te
>    diga al terminar —con `claude --dangerously-skip-permissions`—.
> 2. Copia `blueprint.md` a la raíz del repositorio —y `QUE-TENEMOS.md` al lado, si quieres
>    guardarlo como historia— y commitéalos, solo esos ficheros. Si no sabes hacerlo, la skill
>    commitea `blueprint.md` antes de leerlo. La skill nombra en `blueprint/ORIGINAL.md` el
>    fichero que le pasas, `blueprint.md`, con ese commit: ése es el que cuenta como tuyo, y lo
>    que cambies después no cuenta.
> 3. `/anystack:blueprint blueprint.md`. Escribe `blueprint/` desde los moldes y te dice qué
>    leer.
> 4. `/anystack:audit-blueprint` en una sesión nueva o tras `/clear`, hasta que salga en verde;
>    después `/anystack:init-build`, `/anystack:design-ref` si hay pantallas y
>    `/anystack:build-loop <n>`.
>
> Las preguntas de cada apartado están en `PROMPT_INI.md`; al final de este fichero, en «De
> dónde sale cada cosa», a qué parte de `blueprint.md` va cada uno de sus apartados. Es el
> mismo reparto que usan `/anystack:blueprint` y `/anystack:audit-blueprint`
> (`plugins/anystack/apoyo/preguntas.md`); si alguna vez no coinciden, manda el del plugin.

---

Tengo el fichero `QUE-TENEMOS.md` y lo que quiero hacer es bajarlo a los ficheros SDD del
blueprint del plugin anystack. Coge de base la forma de abajo, que es la de sus moldes, y con lo
que tenemos genera el blueprint en un solo fichero, `blueprint.md`. Después se lo pasaré a la
skill `/anystack:blueprint`.

Tómate tu tiempo. No pierdas nada de `QUE-TENEMOS.md`: cada cosa va al apartado del fichero
donde vivirá; lo que no encaje en ninguno, a «Lo que no encaja», y su anexo de material
original, tal cual, a «Anexo», los dos al final. Sigue la forma de abajo en su orden, con sus
títulos, sus campos y sus ID. Rellena cada `<…>`; donde algo no aplique, dilo con su porqué en
vez de borrarlo.

## Para quien responda

Responde con ejemplos concretos. Cuando hables de datos, usa valores ficticios pero realistas.
Cuando hables de reglas, incluye un caso permitido y uno que debe rechazarse. Cuando haya varios
roles, explica las diferencias entre ellos.

El material original —una nota, un correo, un brief, una transcripción— va sin editar al
«Anexo» de `blueprint.md` y, como `blueprint/ORIGINAL.md` nombra `blueprint.md`, cuenta como
palabras de la persona igual que el resto: sirve de contexto, y las decisiones acaban repartidas
en los ficheros del blueprint. Si falta algo, no lo rellenes a ciegas: márcalo o pregúntalo
(abajo).

## Cómo escribirlo

**La cabecera**, igual que la de `QUE-TENEMOS.md`. Rellénala toda —también `<persona>`—, y en
«Revisado por» deja «sin revisar»: esa línea solo la cambia la persona.

```
# blueprint — <nombre del producto>

> Escrito por: <modelo o herramienta>, a partir de QUE-TENEMOS.md, el <AAAA-MM-DD>.
> Sale de: QUE-TENEMOS.md, revisado por <persona> el <AAAA-MM-DD> — o «sin revisar».
> Revisado por: sin revisar — solo lo cambia <persona>, con su nombre y la fecha, al leerlo entero.
> «…» entre comillas latinas: palabras literales de <persona>, para revisarlo; lo que da
> peso al documento es la línea «Revisado por».
> [propuesta] lo añade el modelo · [supuesto] se da por hecho sin confirmar ·
> [pregunta abierta] falta que <persona> lo decida · [inferido] se deduce de otra cosa dicha.
```

**Quién dijo cada cosa.** Lo que en `QUE-TENEMOS.md` va sin marca es de la persona: cópialo
tal cual, con sus «comillas» donde las lleve, y su apartado de origen, `(QUE-TENEMOS §4)`, que
sirve para revisar. Lo que allí va marcado sigue marcado aquí. Y lo que decides tú al repartir
—un corte de unidad, un nombre de entidad, si algo es común o compartido, un valor que nadie
dijo— es `[propuesta]`, y va también a «DECISIONS.md» con su alternativa: la persona lo hará
suyo quitándole la marca. En los campos «De dónde sale», el `BR-n` del que viene, o la frase de
la persona que lo dice.

**En qué zona va cada cosa:**

```
   ¿vale para todo el producto?                         comun/        se lee en cada unidad: corto
   ¿lo usan dos unidades o más, o lo nombra en          compartido/   un apartado por cosa
    su `uses` otro apartado de compartido/?
   ¿es de una sola unidad?                              en esa unidad, en «Lo propio: <qué>»,
                                                        con la misma forma que en compartido/
```

Un recorrido y un `BLQ-*` van siempre a `compartido/`. Un motor o un flujo con un solo consumidor va también
a `compartido/` si se gana una fundación propia (abajo, en «unidades/»).

**Los ID.** Cada regla lleva el suyo y se cita con la ruta corta: `BR-2`, `CORE-1`, `PERM-3`,
`ERR-conflicto`, `ARM-4`, `DOM-pedido/INV-1`, `DOM-pedido/TR-2`, `DOM-pedido/VU-1`,
`ENG-precio/R-2`, `INT-pasarela/F-1`, `AGE-3`, `EST-curso/FI-2`. Lo de «Lo propio» de una unidad se cita sin prefijo:
`INV-1`. Una unidad nombra en `uses` los apartados de `compartido/` que necesita —salvo los
recorridos: un `JOUR-*` dice él qué pantallas cruza, y ninguna unidad lo nombra— y, en su
cuerpo, los ID concretos que le aplican. El nombre de cada apartado de `compartido/` es su ID, en
minúsculas tras el prefijo: `DOM-pedido`, `JOUR-alta-de-cliente`.

**Reglas que se puedan comprobar**, como en `QUE-TENEMOS.md`: que pasen el test de la frase,
sin palabras-señal —*razonable, adecuado, apropiado, suficiente, rápido, fácil, robusto,
flexible, intuitivo, según corresponda, si procede, etc.*—, sin cifras sin origen y con cada
límite diciendo si su extremo entra, con un valor en el borde.

**Lo que no se escribe aquí:**

- **El diseño de cada pantalla**: su `design_ref` va vacío. Lo hace después `/anystack:design-ref`,
  que te preguntará por la marca: si `QUE-TENEMOS.md` la nombra, va al final de «Para
  /init-build», para tenerla a mano.
- **Los criterios y «Cómo se comprueba» de cada unidad**: los escribe el contrato de su oleada,
  cuando ya hay diseño, a partir de lo que afirma la unidad. Aquí solo los que dijo la persona
  —sin marca en `QUE-TENEMOS.md`—, cada uno con su origen.
- **La tecnología y las órdenes**: ni el motor del almacén, ni el framework, ni una orden
  inventada. Van, tal como las dijo la persona, en «Para /init-build»; las que no dijo, como
  `[pregunta abierta]`. Lo mismo lo que los moldes marcan «la fija /init-build»: la convención
  de la API propia (`ARM-5`), el fichero de tokens y el módulo de formato (`ARM-6`) y dónde
  vive cada componente (`ARM-3`). Si un apartado necesita nombrar una orden, con su nombre
  genérico: `<COMMAND_TEST_UI>`.
- **Ningún secreto**: ni contraseñas, ni de prueba, ni claves. Su nombre de variable y cómo se
  obtiene.

---

## La forma de `blueprint.md`

## PRODUCT.md

Prosa de producto: ni componentes, ni tablas de datos, ni endpoints, ni frameworks, salvo una
restricción de negocio de verdad.

- **Plataformas:** `<web · android · ios · cli · desktop>` · **Idiomas:** `<es…>`

### 1. Qué es

`<NOMBRE — si no lo tiene, uno de trabajo, [propuesta]>` es `<DOS_O_TRES_FRASES>`: qué problema resuelve, qué tarea deja completar, qué
resultado observable obtiene quien lo usa y en qué se diferencia de hacerlo a mano.

### 2. Por qué existe

- **El problema:** `<…>` · **Lo que cuesta no resolverlo:** `<…>` · **El resultado que se busca:** `<…>`

### 3. Para quién

| Actor | Quién es | Qué quiere conseguir | Qué resultado ve | Cómo lo hace hoy | Qué lo limita |
|---|---|---|---|---|---|

### 4. Qué entra en la v1

Solo lo que tiene que existir en la primera versión aceptable.

### 5. Qué queda fuera de la v1

Lo que parece útil y no entra, cosa a cosa.

### 6. Reglas de negocio que no se rompen

Una por regla, `BR-1`, `BR-2`…, cada una con:

- **Regla:** `<en lenguaje de negocio>` · **Por qué existe:** `<…>` · **Cuándo se aplica:** `<…>`
- **Un caso que vale:** `<con valores>` · **Un caso que no se permite:** `<con valores>`
- **Cómo se ve que se cumple:** `<el hecho observable>`

### 7. Principios de experiencia

Cada uno comprobable: «quien lo usa sabe siempre qué ha pasado, qué puede hacer después y si lo
suyo está guardado».

### 8. Tono y palabras

- **Voz:** `<…>` · **Palabras que se usan siempre:** `<…>` · **Palabras que no se usan nunca:** `<…>`

### 9. Restricciones

Lo innegociable —legal, de cumplimiento, de privacidad, de seguridad, de accesibilidad; una
tecnología impuesta, un presupuesto, una región, una conexión intermitente, unos dispositivos, un
plazo, el equipo que hay—, cada una con de dónde viene; una norma, con su página oficial o «sin contrastar».

### 10. Calidad, con número

| Orden | Qué | Número | Cómo se mide |
|---:|---|---|---|

El orden dice cuál gana cuando dos chocan. Sin número todavía: «sin fijar», y lo fija
`/init-build`.

### 11. Cómo se sabrá que funciona

| Métrica | Definición | Cómo se observa en la v1 |
|---|---|---|

### 12. Supuestos y riesgos

Los supuestos, uno a uno; y los riesgos de producto —los técnicos van a «Para /init-build»—:

| Riesgo de producto | Impacto | Probabilidad | Qué lo mitiga | La señal de que ha pasado |
|---|---|---|---|---|

### 13. Preguntas abiertas

| ID | Pregunta | Qué cambia si no se resuelve | Decisión |
|---|---|---|---|

Solo las de producto, `Q-1`, `Q-2`…, con «pendiente» en «Decisión»; antes de construir, cada una
se contesta, se decide con su `DEC-nnn` o se deja fuera de la v1.

## comun/reglas.md

Lo que vale en todo el sistema, un `CORE-n` por regla. Repasa estas áreas y di de cada una si
aplica: identidad y propiedad, aislamiento —lo de un inquilino se filtra al leer **y** al
escribir—, tiempo —cada fecha de negocio con su zona y de dónde sale—, idempotencia, auditoría,
trazabilidad y consistencia.

### CORE-1 — `<NOMBRE>`

- **Área:** `<identidad · aislamiento · tiempo · idempotencia · auditoría · trazabilidad · consistencia>`
- **Regla:** `<la invariante>` · **De dónde sale:** `<BR-n, o la frase de la persona, con su (QUE-TENEMOS §n)>` · **Protege de:** `<el riesgo>`
- **Un caso que vale:** `<…>` · **Uno que se rechaza:** `<…>`
- **Cómo se ve que se cumple:** `<un test, un registro, una restricción del almacén o un comportamiento visible>`

## comun/acceso.md

### Roles

| Rol | Quién es —un actor de PRODUCT.md §3— |
|---|---|

### Matriz

Leer y escribir, por separado. Una acción que no es ninguna de las cuatro —aprobar, enviar,
exportar— lleva su propio `PERM-n`.

| Rol | Recurso | Crear | Leer | Editar | Borrar | Condición |
|---|---|:-:|:-:|:-:|:-:|---|

### La sesión

- **Cómo se entra:** `<…>` · **Cuánto dura y cómo caduca:** `<número, y qué ve el usuario>`
- **Cómo se sale:** `<qué se invalida>` · **Cómo se recupera el acceso:** `<lo hace el producto · lo hace el proveedor de identidad>`
- **Quien no tiene cuenta pero sí algo suyo:** `<qué lo identifica, cuánto dura y qué pasa en otro dispositivo — o no hay nadie así>`

Sin sesión, «no aplica», con su porqué.

### Identidades de prueba

| Rol | Cómo la obtiene quien verifica —una semilla, el nombre de una variable, un atajo solo de pruebas; nunca un secreto— |
|---|---|

Una por rol, y una segunda que demuestra lo que la primera no debe ver.

### PERM-1 — `<QUIÉN_PUEDE_QUÉ>`

- **Regla:** `<el rol puede / no puede hacer esto sobre este recurso cuando…>` · **De dónde sale:** `<BR-n, o la frase de la persona, con su (QUE-TENEMOS §n)>`
- **Se permite cuando:** `<…>` · **Se deniega cuando:** `<…>`
- **Al denegar:** en pantalla, `<mensaje o estado>` · en la API, `<ERR-permiso u otro>` · en el registro, `<qué queda>`
- **Casos mínimos:** uno permitido y uno denegado —también el de otra persona u organización—.

## comun/errores.md

### Lo que cumple todo error

- **Lo que ve el usuario:** `<un mensaje sin jerga, dónde aparece y qué puede hacer>`; y qué hace cada acción de recuperación —«Reintentar», «Volver», «Recargar»—, igual en todas las pantallas, o dónde se aparta y por qué.
- **Lo que responde el servicio:** `<la forma común: código, cuerpo, identificador de correlación>`
- **Lo que queda en el registro:** `<nivel y campos>`
- **Lo que no pasa nunca:** enseñar una traza · perder lo que el usuario había escrito · `<…>`
- **Cuando el servicio no responde:** `<qué ve el usuario mientras tanto y después>`

### Los tipos

| Tipo | Cuándo | Qué puede hacer el usuario | Respuesta del servicio | Registro |
|---|---|---|---|---|
| `ERR-validacion` · `ERR-permiso` · `ERR-no-encontrado` · `ERR-conflicto` · `ERR-red` · `ERR-servidor` · `ERR-sesion` · `ERR-tope` · `ERR-integracion` | | | | |

Quita el que el producto no tenga y añade el que le falte. Ningún mensaje afirma lo que su
condición no sostiene.

## comun/armazon.md

Lo que comparten todas las pantallas, una vez. Sin pantallas, solo `ARM-5`, y lo demás «no
aplica».

- **ARM-1 — El marco:** `<cabecera, navegación principal, pie, contexto de sesión, zonas de contenido; y cómo cambia entre web y móvil>`
- **ARM-2 — El mapa de navegación:** `<las entradas, su orden y qué rol ve cada una; el punto de entrada y el camino de vuelta de cada pantalla>`
- **ARM-3 — Los componentes compartidos:** `<el inventario —botones, formularios, tablas, vacíos, errores, diálogos, avisos—, con para qué sirve y los estados que soporta cada uno>`; dónde vive cada uno, «la fija /init-build».
- **ARM-4 — Rutas y enlaces:** `<la única convención: plural y singular, nombres, parámetros y excepciones>`
- **ARM-5 — La API propia:** «la fija /init-build». Lo que la persona dijo de ella —versión, autenticación, forma de la respuesta, errores, paginación y filtros— va a «Para /init-build».
- **ARM-6 — Tokens y formato:** el fichero de tokens y el módulo de formato, «la fija /init-build»; aquí solo la regla: las pantallas usan tokens, nunca valores sueltos, y dos pantallas no enseñan el mismo valor con formato distinto.
- **ARM-7 — Lo que cumple toda pantalla:** estados `cargando`, `vacio`, `error` y `lleno` · accesibilidad `<teclado, etiquetas, contraste, lector de pantalla, tamaño de los objetivos táctiles>` · adaptación `<los cortes de ancho y qué cambia>` · idiomas `<los de PRODUCT.md y de dónde salen los textos>`

## comun/agentes.md

Solo si hay agentes que trabajan para una persona —un chat, o encargos que otros hacen por
detrás—; si no, «no aplica» y por qué. Las reglas de partida, ajustadas a este producto:

- **AGE-1 — Un solo principal por conversación:** hay uno por `<persona · cliente · proyecto · conversación>`; los demás hablan con él y nunca con la persona, y nadie ve la charla de otro. Si alguien del equipo puede tomar la conversación, `<quién, y cuándo se le recuerda>`: mientras, el principal lee, no contesta ni empieza nada nuevo, lo que estaba en marcha acaba, y al devolvérsela sabe todo lo que se dijo. Sin chat, pregunta y avisa en la pantalla de lo que espera a una persona. Si escriben varias personas, manda `<quién>`.
- **AGE-2 — Decide el principal; el código comprueba:** lo que llega sin que nadie escriba, una hora, un botón o un suceso, es un aviso para él; parar, aprobar y tomar la conversación van directos al código, y lo ya aprobado sale a su hora sin esperarle. Solo sin cuota, sin modelo, fuera de plazo o agotados sus límites actúa el código, con el camino seguro declarado, y avisa fuera de la charla; sin chat, en la pantalla de lo que espera a una persona, marcado como del producto.
- **AGE-3 — Bloques:** uno hace, el código comprueba y otro, que empieza de cero, revisa; uno sin revisor dice por qué. Un fallo se discute una vez.
- **AGE-4 — El principal sabe siempre el estado:** quién trabaja, en qué y desde cuándo, paso —también en cola y apartado—, vuelta, qué espera, su última orden y qué falta; lo escribe el código, y es el que ve la persona. Lo recibe al empezar cada turno y, si cambió, antes de una orden que abre, cierra, aprueba o saca algo; parar y dar un recado van siempre.
- **AGE-5 — Cada orden tiene contestación:** a quién fue, si llegó y cómo acabó.
- **AGE-6 — El núcleo no conoce los bloques:** y corre en un servidor. Cuál es, en `AGT-*`.
- **AGE-7 — La obra vive donde está declarado:** en los ficheros de `EST-<obra>` si es una fábrica; si no, en su `DOM-*`. Dos encargos no escriben lo mismo a la vez: el segundo queda en cola.
- **AGE-8 — Cada agente, solo con lo de su ficha:** `<quién le escribe, y qué no puede hacer ni leer nadie>`. Lo que sale fuera o no se deshace —cobrar, borrar, escribir a alguien de fuera— lo aprueba una persona, `<quién: cada vez, o con un permiso de antes y sus límites>`, y lo ejecuta el código, una sola vez; si tras un corte no se sabe si salió, no se repite.

Cada una con un caso que vale y uno que se rechaza, de este producto. Y en `compartido/`, un `DOM-conversacion`, un `DOM-encargo` con los campos de AGE-4 y la `DATA-*` que los enseña.

## compartido/

Un apartado por cosa. Cada uno empieza con su ID y, en `uses`, los otros apartados de
`compartido/` que necesita para entenderse.

### DOM-`<entidad>` — `<NOMBRE_EN_EL_NEGOCIO>`

- **Qué es:** `<la definición como la entiende el negocio>` · **Se llama:** `<singular / plural>` · **No se llama:** `<alias ambiguos>` · **De dónde sale:** `<BR-n, o la frase de la persona, con su (QUE-TENEMOS §n)>`
- **Atributos:** | Atributo | Qué significa | Obligatorio | Un valor que vale |
- **Relaciones:** `<A pertenece a B cuando…; quién posee qué>`
- **Lo que nunca deja de ser cierto:** `INV-1`, `INV-2`…, cada una con la invariante, un caso que vale, uno que no se permite y cómo se impone —una restricción del almacén, una validación del servicio—.
- **Ciclo de vida:** nace en `<estado>`; | Estado | Qué significa | Lo ve el usuario | Se guarda | Final |; transiciones permitidas, `TR-n`: | De | Con | A | Quién | Condición | Efecto |; prohibidas, `TP-n`: | De | A | Por qué | Error —el tipo— |. Sin estados: «No tiene estados», o «No tiene: solo se crea y se lee».
- **A la vez y a destiempo:** `<qué pasa si dos acciones tocan lo mismo a la vez; y si el cliente va atrasado o sin conexión>`
- **Dato:**
  - almacén: `<la clase —relacional, documental, eventos, estado, libro mayor, sistema externo, ficheros—, nunca el motor>` · recursos · propiedad `<usuario · inquilino · global · sistema>` · datos personales `<cuáles, quién los ve, si van cifrados, qué se audita y qué pasa al borrar y al exportar; si son de una categoría especial —salud, menores—, cuáles, cómo se pide el consentimiento y qué INT-* los recibe>` · conservación `<cuánto se guarda, y qué desaparece y qué se queda al borrar el registro o la cuenta de su dueño>`
  - camino de escritura `<la acción o el PIPE-* que escribe>` · cómo se genera `<migración · semilla · relleno · trabajo · escritura por la API · acción de usuario · reproducción de eventos>`
  - campos: | Campo | Tipo lógico —con unidad, precisión, moneda o zona— | Obligatorio | Único | Cambia | Por defecto | Regla —y su límite— |
  - un valor calculado dice dónde queda guardado, o «se recalcula» y qué `ENG-*` lo hace.
  - contrato de valor único, `VU-n`: cada dato que alguien ve, | Dato de negocio | En el almacén | Invariante: el mismo valor para el mismo usuario y los mismos permisos |
  - consultas: | Consulta | Para qué | Quién la ve | Filtro | Orden | Paginación | Volumen esperado | Caché |
  - escenarios para comprobar: `vacio`, `lleno`, `de_otro` —lo que la segunda identidad no debe ver— y los que provoquen algo: el que hace fallar una regla, el de conflicto, el desactualizado.

### DATA-`<vista>` — `<NOMBRE>`

Una lectura que junta o agrega entidades. `uses: [DOM-…]`.

- **Qué enseña:** `<qué devuelve y en qué orden>` · **De dónde sale:** `<…>`
- **Campos:** | VU-n | Campo que se ve | Origen —`DOM-x/VU-n`, `ENG-y`— | Transformación | Quién lo ve |
- **Filtros, orden y paginación** · **Volumen esperado** · **Qué registros ve cada rol** · **Si se guarda o se calcula al leer**, y cuándo se invalida · **Cuánto puede tardar en estar al día**

### INT-`<sistema>` — `<NOMBRE_DEL_SISTEMA_DE_FUERA>`

- **Para qué se usa y qué la dispara:** `<…>` · **De dónde sale:** `<…>`. Si aún no se sabe cuál es, «sin nombrar»: solo lo que el producto necesita de él, y sus números, «al conocerlo».
- **Contrato:** dirección `<saliente · entrante · las dos>` · protocolo `<http · webhook · cola · sdk · fichero>` · tiempo de espera `<ms>` · reintentos `<política y máximo>` · idempotencia `<la clave que reconoce una repetición>` · límites `<con número, y qué se hace al llegar>` · es fuente de la verdad de `<nada · qué dato>`
- **Lo que se manda y lo que vuelve:** | Se manda | Tipo lógico | Obligatorio | Regla | y | Vuelve | Tipo lógico | Para qué se usa dentro |; qué dato sale del producto hacia fuera, y si es personal.
- **Secretos y entornos:** el nombre de la variable —nunca su valor— y cómo se autentica · su entorno de pruebas y cómo se obtiene · contra qué se comprueba.
- **Si es un webhook:** cómo se sabe que es de quien dice ser · si llega dos veces o desordenado · qué se responde y en cuánto.
- **Cuando falla:** `F-1` no responde o tiempo agotado · `F-2` rechazo del proveedor · `F-3` límite alcanzado · `F-4` respuesta que no cumple el contrato o a medias; de cada uno, qué hace el producto —y su modo degradado—, el error que se ve, si reintenta, qué queda guardado y cómo se provoca en una prueba.
- **Qué se registra y qué se mide**, con qué identificador de correlación · **Qué se guarda y se audita cuando sale bien.**

### ENG-`<motor>` — `<NOMBRE>`

El único sitio donde vive una decisión o un cálculo.

- **Tipo:** `<rules_engine · compute_engine · agent_graph>` —si llama a un modelo, `agent_graph`— · **La decisión o el número que produce:** `<una sola cosa>` · **De dónde sale:** `<…>`
- **Frontera:** es suyo `<…>`; no es suyo el dato (`DOM-*`), la acción que lo llama (su unidad) ni las reglas de todo el sistema (`comun/reglas.md`).
- **Entra** | Campo | De dónde | Contrato | · **Sale** | Campo | A dónde | Contrato |
- **Versión, y qué pasa al cambiarla** `<recalcular · rellenar · fijar lo ya cerrado · volver a pasar el conjunto de referencia>`, **traza de decisión** `<dónde queda qué entró, qué regla ganó y qué salió>` y **al fallar** `<su ERR-tipo y su modo degradado>`.
- **Si es de reglas:** | R-n | Regla | Cita | Condición | Resultado | Prioridad |; orden y conflicto; el resultado si no casa ninguna; y los casos de borde —el valor frontera, una entrada que falta—.
- **Si es de cálculo:** | T-n | Transformación | Entrada | Fórmula | Salida | Unidad y precisión |; ventana, agregación, reproceso, exactitud —representación, redondeo, cuándo se redondea, moneda—, invariantes y un ejemplo resuelto con sus entradas y su valor, y otro justo en el borde de cada umbral.
- **Si es de agentes:** patrón `<llamada única · grafo fijo · bucle de agente>`, alias de modelo —nunca un modelo—, el estado y su punto de control —dónde se guarda y con qué clave—, herramientas y subagentes —del catálogo de `AGT-*`—, instrucciones con versión, esquema de salida cerrado, el verificador en código, límites de pasos, llamadas y presupuesto, criterio de parada; la evaluación —conjunto de referencia, de dónde salen los casos de partida (los trae la persona, o los escribe un agente que no construye el motor, provisionales hasta que ella los confirme), criterios, umbral, lo que no puede fallar ni una vez y su parte en vivo—; la alternativa determinista si falla; y el grafo: sus nodos, | N-n | Nodo | Papel | Lee del estado | Escribe | Alcanza |, y sus aristas, | E-n | De | A | Condición |.

### PIPE-`<flujo>` — `<NOMBRE>`

- **Qué mueve y para qué:** `<…>` · **De dónde sale:** `<…>`
- **Disparo:** clase `<horario · evento · acción de usuario · API · manual · reproceso>` y cuándo · **origen** · **transformación** · **destino** `<clase de almacén y recurso>`
- **Garantías:** orden, entrega `<al menos una vez · exactamente una vez>` y clave de idempotencia · **relleno:** si se puede, cómo y si repetirlo es seguro · **reintentos:** política, máximo y dónde aterriza lo que los agota
- **Frescura:** la edad máxima que una pantalla puede enseñar, el retraso tolerado y con qué se mide; y por pantalla, | Dato | Edad máxima | Qué se ve si está pasado |
- **Volumen:** perfil, tamaño de lote, concurrencia y qué se rompe con diez veces más —o «sin medir»—
- **Las etapas:** | Etapa | Entra | Sale | Cómo falla | · **Las correcciones** · **Cuando falla:** | Síntoma | Causa probable | Qué se hace | Cuándo se escala |
- **Dónde queda cada corrida** y **cómo se demuestra que corrió**.

### AGT-`<arnes>` — con qué se construye todo motor que llama a un modelo

Solo si algún motor llama a un modelo, hay algún `BLQ-*` o hay un principal; si no, «no aplica» y por qué.

- **Acceso al modelo:** por qué pasarela o proveedor, y por alias —el framework y su versión van a «Para /init-build»—. **Quién paga**, con qué credencial —su nombre, nunca el valor—, con qué tope —por periodo y, si hacen falta, por día y por visitante; o quién lo pone y dónde, y sin él nada empieza—, cuándo se avisa, el precio de cada alias, con cuándo se miró, y lo que se reserva antes de llamar, y qué pasa al agotarse y al cambiar de cuenta. **El núcleo**, si hay un principal: en «Para /init-build», si la persona nombró uno hecho; si no, «sin fijar: lo resuelve /init-build».
- **Los agentes, uno a uno**, si hay un principal, él el primero: para qué está, con quién habla, patrón, alias, sus herramientas —ninguna más—, sus instrucciones y cuándo empieza otra conversación, con qué recibe la nueva.
- **El principal**, además: qué le abre un turno —la persona, un encargo que acaba, una hora, un botón o un suceso de fuera y en qué conversación—, qué decide solo y qué pregunta, si contesta con sus palabras o solo manda enviar lo aprobado, lo que manda fuera él sin un bloque y quién lo aprueba, sus límites por turno, el camino seguro cuando no puede decidir, y cómo se sabe si acierta. Si el camino es casi fijo, es pequeño y barato, pero lo hay.
- **Qué dice cada `PROMPT-n`:** una frase por regla, no el texto.
- **Guardas:** por qué controles pasa toda llamada y todo lo que vuelve de una herramienta —qué dato sale y hacia dónde, presupuesto, máximo de pasos, que un texto de fuera no se tome como instrucción—, y qué responde cada una al rechazar.
- **Catálogo de herramientas:** cada una con qué hace, cuándo no se usa y cuándo se niega, su efecto —leer, medir, crear un artefacto, cambiar algo—, qué dato sale y adónde, y de dónde viene —el framework, el proveedor, un paquete o un MCP, o escribirla—, comprobado en su documentación.
- **Lo que trae el framework por su cuenta**, y qué se queda y qué se cierra · **Subagentes**, cada uno con por qué existe y sus herramientas · **Espera humana:** `<la persona revisa el artefacto · el agente se para a esperar>` · **Dónde vive lo que el agente sabe** y quién lo cambia.
- **Evaluación con tráfico real:** el juez —de **otro fabricante**—, con su rúbrica y sobre qué parte de las ejecuciones; quién confirma o corrige y desde qué pantalla; dónde se guardan los casos confirmados y cuándo se vuelven a pasar; si el dato real puede salir hacia ese proveedor, cuánto cuesta el juez y qué pasa con los casos al borrar datos personales. Vale sin juez si una persona lee todo lo que sale, o si se aplaza hasta una fecha o un número de ejecuciones, con su decisión irreversible.

### BLQ-`<bloque>` — `<DE QUÉ, A QUÉ>`

Uno por trabajo que el principal encarga a otros agentes. Una decisión suelta que llama el código no es un bloque: es un `ENG-*`.

- **Qué entrega:** `<…>` · **De dónde sale:** `<…>` · **Hace:** `<agente, o nadie si solo mira lo que ya hicieron otros>` · **Comprueba el código:** `<lo que se decide sin modelo; con dos reglas o más, su ENG-*; y cada cosa, qué dato mira>` · **Revisa:** `<otro, de cero, sin herramientas de escribir, y contra qué>` · **Aprueba:** `<la persona, el principal o nadie; lo que sale fuera, siempre una persona; en qué caso, cuánto se la espera y qué pasa si no contesta>`
- **Entra** `<qué recibe>` · **sale** `<con qué forma cerrada>` · **si no puede** `<qué entrega y a quién va>` · **lee, escribe y mira quien revisa:** `<FI-n, o DOM-x/VU-n si no deja ficheros; quien revisa, la entrega entera y todo con lo que la compara>` · **cada fallo de quien revisa** `<qué, en qué fichero y línea o en qué campo, y cuándo se cierra>`
- **Vueltas:** `<N>`; agotadas, o agotados los límites, decide `<el principal: qué opciones tiene>` · **límites** `<pasos y gasto, por encargo>` · **repetirlo es seguro** por `<qué clave, y cómo distingue un doble clic de un segundo intento>`. Los números que nadie dijo, un valor de partida con una sola decisión para todos y qué los confirma.
- **Cada salida tiene su transición** en `DOM-encargo`: hecho, sin resultado, vueltas agotadas, fallo discutido, apartado y vuelto a pedir. Lo que el principal no puede olvidar lo comprueba el código.
- **Necesita antes** `<otro bloque o nada>` · **a la vez** `<N, y por qué clave>` · **si cambia el encargo a mitad** `<qué se para, qué vale, qué se rehace>`
- **Hacia fuera**, solo si algo sale fuera o no se deshace: `<qué, cuándo —al aprobarse, o a la hora de su PIPE-*—, por qué INT-*, y quién lo aprueba: cada vez, o con un permiso de antes, PERM-n y sus límites>`
- **Pasos que se ven** `<en palabras de la persona>` · **sin revisor, porque:** `<solo si no lo hay>`
- **Cómo se sabe si acierta**, si es un juicio que el código no decide: casos de partida, quién los trae y quién da sus fotos o documentos, criterios y umbral, lo que no puede fallar ni una vez, y qué parte se mira con tráfico real.

### EST-`<obra>` — los ficheros de `<LO_QUE_PRODUCE_LA_FÁBRICA>`

Solo si el producto es una fábrica: agentes que en cada encargo dejan una obra en ficheros. Es la estructura de esa obra, con los nombres de su oficio; `blueprint/` es la de este documento, y no se copia.

- **Una obra es** `<…>` · **quién la ve** `<PERM-n>` · **el árbol**, y dónde vive · **qué lee cada encargo** `<…>`
- **FI-1:** `<fichero>` · para qué · **lo escribe** `<uno solo: el principal, un agente, el código, o la persona al subirlo>` · lo leen · la forma que comprueba el código · quién lo revisa · cuánto puede crecer.
- **Si dos no dicen lo mismo, manda** `<el orden>` · **versiones** `<…, y cómo se vuelve atrás>` · **cuando uno crece**, lo mide el código, lo ordena `<quién>`, lo valida `<otro>` y no se pierde `<qué>` · **al borrar una obra** `<…>` · **los moldes:** dónde viven, «la fija /init-build»

### JOUR-`<recorrido>` — `<NOMBRE>`

- **Pantallas que cruza, en orden:** `[SCR-nnn, SCR-nnn]` · **Quién y para qué:** `<actor>` quiere `<objetivo>` · **De dónde sale:** `<…>`
- **De dónde parte:** con el rol `<…>`, con `<el dato previo o la semilla>`, en `<SCR-nnn>`.
- **Pasos:** | Paso | Pantalla | Qué hace el actor o el sistema | Qué pasa | Reglas |
- **Ramas:** | A1, A2… | Cuándo | Qué pasa | Cómo se sale | Reglas | —cancelación, vacío, permiso denegado, error, sin red, conflicto, abandono—.
- **Termina bien cuando:** `<el resultado observable>` · **Si se deja a medias:** `<qué se conserva y qué no>` · **Cómo se comprueba:** de punta a punta, en la app real, con el dato de partida.

## unidades/

Una unidad es una capacidad que un actor completa de principio a fin, con criterios propios que
alguien puede comprobar por separado. No es un control, ni un campo, ni un paso de un flujo más
largo, ni tres capacidades juntas: si para contar cómo termina hay que contar lo que hace otra
pantalla, es un trozo y se junta; si cuenta más de un objetivo de un actor, son dos y se parte.
Cada `BR-*` lo hace cierto al menos una unidad que lo cita; lo que nadie cita no se construye.

**Las fundaciones** van antes que quien las necesita, y cada unidad que necesita una la lleva en
su `after`:

- **el esquema base**, que crea el almacén desde cero; cada tabla, la primera unidad que la escribe;
- **identidad y sesión**, si hay usuarios: sin pantalla, prueba cada `PERM-*`, que la API
  rechaza una sesión caducada aunque la pantalla aún la tenga, que la credencial no sale nunca en
  una URL —salvo un enlace de un solo uso que caduca— ni en un registro, y que un intento fallido deja rastro;
- **el armazón**, si hay más de una pantalla: toda unidad `ui` lo lleva en su `after`;
- **un motor o un flujo**, solo si lo usa más de una unidad o tiene criterios que se comprueban
  aparte: un motor de reglas con dos reglas o más, uno de cálculo con ventana o con más de una
  transformación, un grafo de agente, o un flujo con reintentos;
- **el núcleo de agentes**, si hay un principal, con el arnés y el cálculo del gasto dentro: una unidad
  si la persona nombró uno hecho; si no, dos —el arnés con sus guardas y el gasto, la conversación, el
  estado y las caídas; y el ciclo de bloques, con sus esperas y su revisión—. En este orden: lo que comprueba el código, si es un `ENG-*` que se gana la fundación; el
  núcleo; la pantalla del chat —o, sin chat, la de los encargos con lo que espera a una persona—; y el primer bloque con su revisor, en la unidad de la pantalla donde se
  ve. La pantalla del gasto, detrás, salvo que el tope lo ponga una persona: entonces ponerlo va delante del
  primer bloque. Parar y seguir, antes de lo que tiene que obedecerlo. Las demás de quien dirige agentes, cada una su unidad o «no aplica»:
  los encargos con su estado, la obra, aprobar o pedir cambios, lo que espera a una persona con su aviso,
  tomar y devolver la conversación, dar, ver y retirar un permiso de antes, parar y seguir;
- **el arnés de agentes**, si lo usan motores de más de una unidad; con uno solo y sin bucle de
  evaluación, vive en esa unidad, en «Lo propio».

**La pantalla de revisión del bucle de evaluación**, si lo hay, es una unidad `ui` propia —ahí una
persona confirma o corrige—, justo detrás del primer motor o bloque que produce ejecuciones reales;
sobra si la persona ya acepta o edita cada artefacto: sus primeras aprobaciones confirman los casos de
partida. El `DOM-*` de
esos casos lo crea la primera unidad con algo que evaluar.

**Varias unidades pueden compartir ruta**: la primera es dueña de los estados y del diseño, y las demás
declaran solo lo que añaden. Una regla que necesita algo posterior la completa la unidad que lo trae, dicho
en su «Hace cierta».

**Las pantallas de sesión** —entrar, salir, caducar, recuperar el acceso—, si se entra desde una
pantalla, son una unidad `ui` propia, que ninguna otra reimplementa. Por cada motor o flujo con
varios consumidores, la unidad más fina que lo atraviesa de punta a punta —origen, flujo,
motor, valor comprobable, una ruta—, justo detrás. Y el orden busca **algo que se vea cuanto
antes**: un motor o un flujo sin consumidor no va antes que quien lo usa.

### SCR-`<nnn>`-`<slug>` — `<NOMBRE_QUE_VE_EL_USUARIO>`

```
id: SCR-<nnn>
kind: <ui · backend · foundation>
platforms: [<web · android · ios · cli · desktop — o all si no tiene superficie>]
route: <la ruta, o null; con móvil, una por plataforma>
order: <número>
after: [<las unidades que tienen que estar firmadas antes — en una sola línea>]
uses: [<los apartados de compartido/ que hay que leer>]
ui_states: [cargando, vacio, error, lleno]   # y obsoleto si el dato puede llegar tarde; [] sin pantalla
design_ref:                                  # vacío: lo escribe /design-ref
```

- **Qué consigue el actor:** como `<actor>`, `<qué consigue>`, para `<beneficio>`.
  - **Llega desde:** `<pantalla, evento o enlace>`, con `<el dato que ya tiene que existir>`.
  - **Al terminar:** queda guardado `<…>`, responde `<…>`, deja en el registro `<…, o «nada»>`, se ve `<…>` y se va a `<…>`.
  - **Hace cierta:** `<BR-n, o el AGE-n que construye esta unidad>`: dónde ocurre el caso que vale y qué rechaza el que no se permite —o «ninguna»—.
  - **Mide:** `<el número de PRODUCT.md §10 o la métrica de §11 que se comprueba aquí, con su valor — o «nada»>`.
- **Cómo ocurre:** los pasos, en orden; las **variantes**, | Cuándo | Qué pasa | Cómo acaba |; **lo que valida al entrar**, | Campo | Tipo lógico | Obligatorio | Regla |; y si es una sola transacción y si repetirla es seguro, con la clave que reconoce una repetición.
- **Qué usa y por qué:** dato `<DOM-x/VU-n, DATA-y/VU-n>` · reglas de la entidad `<DOM-x/INV-n, la DOM-x/TR-n que ejecuta, las DOM-x/TP-n prohibidas>` · reglas de todo el sistema `<CORE-n>` · integración `<INT-y/F-n>` · motor `<ENG-z/R-n>` · flujo `<PIPE-w>` · arnés, bloques y ficheros de agentes `<AGT-…, BLQ-…, EST-…/FI-n, AGE-n>` · armazón `<ARM-n>`; lo que no use, «no aplica porque…».
- **Quién puede:** `<PERM-n>`: quién puede y quién no, en una frase; y lo que no puede ver la segunda identidad.
- **Estados de pantalla:** | Estado | Qué se ve | Qué se puede hacer | para cargando, vacío, error y lleno —y obsoleto, si toca—; en cuál se abre; cada acción que se deshabilita, con cuándo.
- **Qué puede fallar:** `ERR-1`, `ERR-2`…, cada uno con su tipo de `comun/errores.md`, cuándo ocurre —la condición, que es también cómo se provoca, y la `TP-n` o el `F-n` de donde viene—, el mensaje literal que se ve, qué puede hacer, qué responde y si persiste algo, qué queda en el registro y qué no pasa.
- **Lo propio: `<qué>`** —solo si tiene algo que no usa ninguna otra—, con la forma de su apartado de `compartido/`.
- **Lo que se ve:** componentes que reutiliza `<ARM-3: …>`; controles obligatorios —los que el diseño no puede perder—; dónde aparece cada dato, | Dato —su VU— | Dónde | Formato —unidad y redondeo, los de su regla— |; los textos literales que fija el producto; lo que se salga de `ARM-7`; las diferencias entre plataformas.
- **Los bordes** que cuenta `QUE-TENEMOS.md` para esta acción —dos veces, sin respuesta, en otro sitio, volver, la dirección, en el límite, la hora, el recuento— no tienen sección propia: lo que pasa en cada uno va a las «Variantes» de «Cómo ocurre» o a «Qué puede fallar», que es de donde el contrato de su oleada saca sus criterios.
- **Criterios:** solo los que dijo la persona, con su origen; un borde que dijo como criterio, con `(borde: <clase>)` detrás. Los demás, «lo rellena el contrato de su oleada».
- **Cómo se comprueba:** solo lo que pidió la persona. Lo demás, igual.

## DECISIONS.md — lo que decidiste al repartir

No cada frase: lo que tenía una alternativa real, lo irreversible, un actor o un `BR-*` que la
persona no nombró, lo que dejaste fuera sin que lo dijera, lo que llenó un hueco de «Lo que
falta siempre», y cada corte de unidad que no sea evidente. Cada una, `[propuesta]`:

### `<NOMBRE>` `[propuesta]`

- **Qué se decide:** `<…>` · **Por qué:** `<…>` · **Alternativa descartada:** `<…>` · **Irreversible:** `<sí · no>`
- **Apoyo:** `derivada:` —una línea de la persona que prohíbe la alternativa, con su origen—, `inclinada:` —una línea que solo inclina— o `juicio:` —sin línea: desde qué finalidad de `PRODUCT.md`—.
- **Lo que la desmentiría:** `<la condición observable, y qué comprobación tropezaría con ella>`
- **Dónde queda escrita:** `<los ID>`

## Para /init-build

Lo que no va al blueprint, tal como lo dijo la persona; lo que no dijo, `[pregunta abierta]`:

- **Arquitectura:** qué queda dentro y fuera del sistema, la estrategia, los bloques y los escenarios de ejecución.
- **Despliegue y entornos:** dónde corre el piloto, el destino de producción, los entornos y cómo se promueven los cambios.
- **Operación:** quién opera, copias y cómo se prueba una restauración, y los riesgos técnicos.
- **Observabilidad, compromisos y presupuesto:** registros, métricas y alertas, nivel de servicio, coste y volumen aceptables, y cómo te enteras de que algo se ha roto.
- **Stack:** runtime, backend, frontend, móvil, almacén, migraciones, pruebas, verificación visual, el framework de agentes si lo hay, el núcleo de agentes si la persona nombró uno hecho, y las direcciones locales.
- **La API propia, los tokens y el formato** (`ARM-5`, `ARM-6`) y dónde vive cada componente (`ARM-3`), si la persona dijo algo.
- **Órdenes:** instalar, preparar, arrancar, migrar, cargar datos, lint, pruebas, build, smoke —solo las que dijo la persona—.
- **Dónde leer los registros:** navegador, servidor, trabajos, base de datos, móvil y proveedores.
- **Credenciales y secretos:** cada variable, para qué sirve, su valor seguro por defecto, dónde se define y cómo se valida —nunca su valor—.
- **Lo que hay que pedir fuera:** cuentas, permisos, credenciales, un repositorio o una plantilla de otro equipo, una aprobación —qué, a quién y cuánto tarda—.
- **La marca** —logo, colores, tipografía, una app hermana, capturas o maquetas—: no la usa `/init-build`; tenla a mano para cuando `/anystack:design-ref` te pregunte por la identidad.

## Lo que falta siempre

Cada uno «sí», con dónde está escrito en este documento, o «no aplica», con su porqué:

- **La sesión entera** —salir, caducar, recuperar el acceso—: en `comun/acceso.md`, «La sesión».
- **Los otros estados de cada pantalla** —cargando, vacío y error, además de lleno— y lo que ve quien no tiene permiso: en cada unidad y en el «Al denegar» de su `PERM-n`.
- **Qué pasa cuando el servicio no responde**: en `comun/errores.md`.
- **El borrado**: en la conservación del «Dato» de su `DOM-*`.
- **Idioma y accesibilidad**: en `ARM-7`.
- **El despliegue de verdad, cómo te enteras de que algo se ha roto y lo que hay que pedir fuera**: en «Para /init-build».

Si hay que construirlo, además, como unidad: una decisión que solo está en «DECISIONS.md» no la
construye nadie.

## Preguntas abiertas

Todas las `[pregunta abierta]` del documento juntas —las de producto, que también están en
`PRODUCT.md` §13, y las técnicas—, cada una con qué cambia según la respuesta.

## Lo que no encaja

Lo de `QUE-TENEMOS.md` que no tiene sitio en ningún apartado, tal cual y con su origen. Vacío
es lo normal; si no lo está, la skill lo reparte o lo pregunta.

## Anexo: material original

El anexo de `QUE-TENEMOS.md` —la nota, el correo, el brief o la transcripción—, tal cual, sin
editar. Si no lo tenía, «ninguno».

---

## De dónde sale cada cosa

Los apartados de `QUE-TENEMOS.md` —las preguntas de cada uno, en `PROMPT_INI.md`; el 20 es su
checklist— y la parte de `blueprint.md` a la que va cada uno. Es el «Va a» de
`plugins/anystack/apoyo/preguntas.md`, con el nombre que lleva aquí cada fichero.

| § | Apartado de `QUE-TENEMOS.md` | Va a |
|---:|---|---|
| 1 | Producto y alcance | `PRODUCT.md`, §1 a §13: el problema y lo que cuesta, a §2; los principios, a §7; las palabras, a §8; las métricas, a §11; las dudas, a §13 y a «Preguntas abiertas» |
| 2 | Arquitectura y decisiones transversales | Lo de producto, a `PRODUCT.md`: la calidad con su orden (§10), las restricciones (§9) y los riesgos de producto (§12). El aislamiento entre clientes, a `comun/reglas.md`, como un `CORE-n`. Lo difícil de revertir, a «DECISIONS.md». Lo técnico, a «Para /init-build»: arquitectura, despliegue y entornos, operación, observabilidad |
| 3 | Conceptos y reglas de dominio | `DOM-<entidad>` —o «Lo propio» de su unidad—; las palabras prohibidas, a `PRODUCT.md` §8 |
| 4 | Lógica de aplicación | Cada acción, a su unidad: «Cómo ocurre», con «Lo que valida al entrar», y «Qué puede fallar»; cada consulta, a las consultas del «Dato» de su `DOM-*`, o a su `DATA-*`. Los bordes, a las «Variantes» de su acción o a su «Qué puede fallar»; los que la persona dijo como criterio, a «Criterios», con `(borde: <clase>)` |
| 5 | Lógica central especializada | `comun/reglas.md`, un `CORE-n` por regla; un cálculo con un solo sitio, a su `ENG-*` |
| 6 | Recorridos completos | `JOUR-<recorrido>` |
| 7 | Permisos y aislamiento | `comun/acceso.md`: roles, matriz, cada `PERM-n` con su «Al denegar», la sesión y las identidades de prueba |
| 8 | Estados, transiciones y concurrencia | El «Ciclo de vida» y «A la vez y a destiempo» del `DOM-*` de la entidad |
| 9 | Errores, recuperación y comunicación | La forma común —con las acciones de recuperación— y los tipos, a `comun/errores.md`; cada error concreto, a «Qué puede fallar» de su unidad, como `ERR-n` |
| 10 | Integraciones y proveedores externos | `INT-<sistema>`; lo que hay que pedir fuera, a «Para /init-build» |
| 11 | Datos, fuente de verdad y privacidad | El «Dato» del `DOM-*` —también el borrado—; una vista que cruza entidades, a su `DATA-*`; el camino de cada valor hasta la pantalla, a su `VU-n` y a «Lo que se ve» de la unidad que lo pinta |
| 12 | Motores de reglas, cálculo o agentes | `ENG-<motor>` |
| 13 | Agentes: el arnés | `AGT-<arnes>`; el framework y su versión, y el núcleo ya hecho si lo hay, a «Para /init-build», en «Stack». Si trabajan para una persona: las reglas, a `comun/agentes.md`; cada trabajo, a `BLQ-<bloque>`; los ficheros de lo que producen, a `EST-<obra>`; el principal y cada agente, a su fila de `AGT-<arnes>`, con quién paga, los topes, qué abre un turno y qué se hace sin él; la charla y los encargos, a `DOM-conversacion` y `DOM-encargo`; quién puede, a su `PERM-n`; cada pantalla, a su unidad |
| 14 | Pipelines y procesos | `PIPE-<flujo>` |
| 15 | Interfaz, experiencia y diseño visual | Cada pantalla, a su unidad: «Estados de pantalla» y «Lo que se ve»; cómo se comprobará, a su «Cómo se comprueba», si lo pidió la persona; lo común —tokens, responsive, accesibilidad—, a `comun/armazon.md`; la marca, al final de «Para /init-build», para `/design-ref` |
| 16 | Shell compartido, navegación y contratos comunes | `comun/armazon.md`; idioma y accesibilidad, a `ARM-7` |
| 17 | Casos de uso y criterios de aceptación | La unidad: «Qué consigue el actor», «Cómo ocurre» con sus variantes, «Quién puede» y «Qué puede fallar»; los criterios que dijo la persona, a «Criterios» |
| 18 | Plan de construcción y evidencia | `unidades/`: la cabecera de cada una (`after`, `uses`, `platforms`, `route`) y «Qué usa y por qué»; lo que pidió comprobar la persona, a «Criterios» y «Cómo se comprueba» |
| 19 | Stack, comandos y operación local | «Para /init-build»: stack, órdenes, dónde leer los registros, credenciales y secretos |
| — | Lo que falta siempre | «Lo que falta siempre», con dónde está cada «sí» |
| — | Anexo: material original | «Anexo: material original», tal cual |

## Antes de dar `blueprint.md` por bueno

- [ ] El problema, usuarios, alcance y fuera de alcance son comprensibles sin leer código.
- [ ] Cada regla importante tiene ejemplos permitidos y prohibidos.
- [ ] Cada dato visible tiene un origen canónico y una ruta hasta la interfaz.
- [ ] Existen datos reales y reproducibles para comprobar vacío, éxito, error y permisos.
- [ ] Los permisos cubren tanto permitir como denegar.
- [ ] Los estados tienen transiciones permitidas y prohibidas.
- [ ] Los errores indican mensaje, recuperación, respuesta técnica y registro.
- [ ] Las integraciones declaran fallo, timeout, reintento, idempotencia y observabilidad.
- [ ] Los cálculos, reglas y uso de IA tienen un contrato, trazabilidad y evidencia apropiada.
- [ ] Si los agentes trabajan para una persona: un principal, un `BLQ-*` por trabajo con su revisor o su porqué, el estado de `AGE-4` y la persona que aprueba lo que sale fuera. Si es una fábrica, su `EST-*`, con un dueño por fichero y los nombres de su oficio, no los de `blueprint/`.
- [ ] Si hay agentes, comparten un arnés: alias en vez de modelo, controles por los que pasa toda llamada, y cada herramienta con su origen comprobado en la documentación. Y lo que juzgan —un documento, una búsqueda, una clasificación, una respuesta— se mide con tráfico real: un modelo de otro fabricante lo revisa, una persona confirma o corrige, y lo confirmado pasa a ser un caso de prueba; o, sin juez, una persona lo lee todo, o se aplaza hasta una fecha o un número de ejecuciones, con su decisión.
- [ ] Los pipelines tienen activación, fuente, destino, idempotencia, reproceso, frescura, escala y runbook.
- [ ] Cada pantalla declara estados, accesibilidad, responsive, datos reales y navegación.
- [ ] El shell, las rutas, los componentes compartidos y las APIs internas están definidos una vez.
- [ ] Cada unidad de construcción tiene dependencias, criterios observables y una forma de verificarse con evidencia real.
- [ ] Las decisiones nuevas posteriores quedan registradas con qué se decidió, por qué, quién lo decidió y dónde se escribió.
- [ ] Todo lo que no está decidido queda como pregunta abierta, no como una suposición del modelo.
- [ ] Nada de `QUE-TENEMOS.md` se ha perdido: cada cosa está en su apartado, en «Lo que no encaja» o en «Anexo: material original».
- [ ] La cabecera dice de qué sale y quién lo escribió, y «Revisado por» está en «sin revisar»; las palabras de la persona van tal cual, lo que no dijo lleva su marca, y cada corte y cada decisión del modelo, `[propuesta]`.
- [ ] Cada `BR-*` lo cita al menos una unidad, con sus dos casos en su «Hace cierta»; cada número de calidad y cada métrica, una unidad que lo «Mide» o una decisión que diga por qué no.
- [ ] Cada apartado de `compartido/` lo usan dos unidades o más —o es un recorrido o un `BLQ-*`, o se gana una fundación, o lo nombra otro de `compartido/`—; cada `uses` nombra apartados que existen, y cada ID citado existe donde se dice.
- [ ] `after` solo nombra unidades que existen, en una línea y sin ciclos.
- [ ] Ninguna regla lleva palabras-señal, ninguna cifra va sin su origen, y cada rango dice si su extremo entra.
- [ ] Ni diseño, ni tecnología, ni órdenes inventadas, ni secretos; y los criterios, solo los de la persona.
- [ ] Los puntos de «Lo que falta siempre» dicen «sí», con dónde, o «no aplica», con su porqué.

> Aquí, «todo lo que no está decidido queda como pregunta abierta» se lee así: lo que solo puede
> contestar la persona se le pregunta; lo demás lo decidirá la skill con `apoyo/decidir.md`, con
> su apoyo dicho y su entrada en `DECISIONS.md`. Una pregunta abierta no llega a una unidad, y una
> suposición callada tampoco.
>
> Y antes de construir, «criterios observables y una forma de verificarse» se lee en lo que
> declara la unidad —«Cómo ocurre» y sus variantes, sus errores, sus estados, «Hace cierta» y
> «Mide»—: sus criterios y «Cómo se comprueba» los escribe el contrato de su oleada.
