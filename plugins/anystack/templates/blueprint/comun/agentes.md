---
redactado_por: "<PERSONA | /blueprint o /new-unit AAAA-MM-DD>"
---

# comun/agentes.md — cómo trabajan juntos los agentes

> Solo existe si el producto tiene agentes que trabajan para una persona: un chat, o encargos
> que otros agentes hacen por detrás. Un producto que solo llama a un modelo para una decisión
> —clasificar, extraer— no lo lleva: le bastan su `ENG-*` y su `AGT-*`. Lo técnico —el
> framework, las herramientas, las guardas— está en `AGT-<arnes>`; cada trabajo, en su `BLQ-*`.

## AGE-1 — Un principal, y uno solo, en cada conversación con la persona

**Regla:** La persona habla con un solo agente, el principal, y él lleva el chat. Si hay un chat o
encargos, siempre hay principal. Hay uno por `<persona · cliente · proyecto · conversación>`, y ninguno
ve lo de otro. Los demás agentes hablan con él: ninguno le escribe a la persona, ni a otro agente
por su cuenta.

Sin chat, hay principal igual: pregunta y avisa en la pantalla de lo que espera a una persona, guardado en
su `DOM-conversacion`; ahí van también los avisos del código, marcados como del producto. `<se borra si hay chat>`

Si alguien del equipo toma la conversación, contesta esa persona: el principal lee, no contesta ni
empieza nada nuevo, y lo que estaba en marcha acaba. Al devolvérsela, sabe todo lo que se dijo.
`<quién puede, PERM-n, y cuándo se le recuerda que la tiene · se borra si nadie puede>`

Si en una misma conversación dos personas piden lo contrario, no vale sin más la última: el principal
pregunta a quien manda. `<PERM-n · se borra si siempre escribe una sola>`

**De dónde sale:** `<BR-n, o la línea de ORIGINAL.md>`

**Un caso que vale:** `<pregunta por un trabajo en marcha, y contesta el principal>` · **Uno que se rechaza:** `<quien hace el trabajo le escribe en el chat>`

**Cómo se ve que se cumple:** En la charla guardada cada mensaje dice quién lo escribió, y ninguno
es de otro agente que el principal; y pedir la de otro se deniega (`<PERM-n>`).

## AGE-2 — Decide el principal; el código comprueba

**Regla:** El código abre conversaciones, lleva mensajes, comprueba salidas, guarda y contesta sí
o no con lo que falta. Qué se hace, en qué orden, qué se repite y qué se deja lo decide el
principal, dentro de lo que la persona permite. Lo que no se pide en el chat —una hora, un botón que pide
un trabajo, algo que llega de fuera— le llega como un aviso, uno aunque se repita, y decide él: ni el
reloj ni un botón abren un bloque. Van directos al código, y él lo sabe: parar, aprobar, dar o retirar un
permiso, tomar o devolver la conversación, y lo ya aprobado, que sale a su hora pueda él contestar o no.

Sin cuota, sin modelo, fuera de plazo o agotados sus límites, el principal no puede decidir: actúa el
código, solo con el camino seguro de `AGT-<arnes>`, y avisa fuera de la charla; sin chat, como `AGE-1`.

**Un caso que vale:** `<el código rechaza una entrega y dice qué falta>` · **Uno que se rechaza:** `<el código elige qué bloque va después>`

**Cómo se ve que se cumple:** En el registro, delante de cada trabajo hay una orden del principal;
delante de lo que salió a su hora, el sí de la persona o su permiso; y delante de cada camino seguro, su motivo.

## AGE-3 — Se trabaja en bloques: quien hace, lo que comprueba el código y quien revisa

**Regla:** Todo trabajo que encarga el principal es un bloque, declarado en su `BLQ-*`. Siempre
en este orden: uno lo hace; el código comprueba la salida; y otro, que no lo ha hecho y empieza de
cero, la revisa. Un bloque sin revisor dice por qué: solo vale si el código, o el principal, puede
decidir entero si está bien. Uno que solo mira lo que ya hicieron otros no tiene quien haga.

Quien hace puede discutir un fallo una vez; cómo, en `AGT-<arnes>`.

**Un caso que vale:** `<una salida sin su formato vuelve a quien la hizo, sin gastar un revisor>` · **Uno que se rechaza:** `<quien lo hace lo da por bueno>`

**Cómo se ve que se cumple:** Ningún trabajo acaba `hecho` sin la comprobación del código y la
revisión de otra conversación, o sin la excepción escrita en su `BLQ-*`.

## AGE-4 — El principal sabe siempre el estado

**Regla:** El principal recibe el estado al empezar cada turno, y otra vez, si algo cambió desde el
que tiene, antes de que se ejecute una orden suya que abre, cierra, aprueba o saca algo; parar y dar
un recado van siempre. Lo escribe solo el código, tras comprobarlo; sale de lo guardado, nunca de lo
que recuerde una conversación; y es el mismo que ve la persona.

Todo bloque lo dice con los mismos campos:

| Campo | Qué dice |
|---|---|
| `quien` · `en_que` · `desde` | Qué agente trabaja y con qué versión de su ficha, en qué cosa y desde cuándo |
| `paso` | `en_cola`, `haciendo`, `comprobando`, `revisando`, `corrigiendo`, `parado` —puede seguir; también si espera el sí de una persona—, `hecho` o `apartado` —los dos finales—; y debajo, el paso propio del bloque |
| `vuelta` | Cuál va y cuántas hay |
| `espera` | `nada`, `persona`, `otro_encargo`, `cuota`, `sesion`, `red` o `herramienta`, y hasta cuándo si se sabe |
| `ultima_orden` | La del principal: `recibida`, `en marcha`, `acabada` o `rechazada`, y por qué |
| `falta` | Lo que queda para acabar: cada fallo sin cerrar, por su nombre |

Se guarda en `DOM-encargo`; el principal y la pantalla leen el mismo.

Lo aprobado que espera su hora ya está `hecho`: esa espera es un estado de su `DOM-*`.

**Un caso que vale:** `<algo se para mientras el principal piensa; se le enseña antes de ejecutar su orden>` · **Uno que se rechaza:** `<dice «va bien» de un trabajo que se cortó>`

**Cómo se ve que se cumple:** En el mismo momento, lo que se le da al principal, lo guardado y lo
que enseña la pantalla tienen los mismos campos con el mismo valor.

## AGE-5 — Cada orden tiene contestación

**Regla:** De cada orden del principal se sabe a qué agente fue, si llegó y cómo acabó. Si no
llega, o pasan `<N minutos>` sin saberse, también lo sabe.

**Un caso que vale:** `<«no llegó: acababa de cerrarse»>` · **Uno que se rechaza:** `<un recado que se pierde en silencio>`

**Cómo se ve que se cumple:** Ninguna orden del registro se queda sin contestación.

## AGE-6 — El núcleo no conoce los bloques

**Regla:** El principal y su chat, las conversaciones, el ciclo de un bloque, el estado, las
esperas y las caídas van en el núcleo, y el núcleo no nombra ningún bloque ni nada del negocio. Un
bloque nuevo es su `BLQ-*`, sus instrucciones y sus comprobaciones, sin tocar el núcleo. Corre siempre
en un servidor: el móvil y la web solo enseñan el chat y el estado. Cuál es, en `AGT-<arnes>`.

**Un caso que vale:** `<se añade un bloque y el núcleo no cambia>` · **Uno que se rechaza:** `<el núcleo pregunta por un estado de un DOM-*>`

**Cómo se ve que se cumple:** `<COMMAND_LINT>` falla si el núcleo importa un bloque.

## AGE-7 — La obra vive donde está declarado, con la estructura de este producto

**Regla:** Si es una fábrica, lo que producen los agentes queda en los ficheros que declara `EST-<obra>`, cada uno con
un solo dueño. El núcleo no nombra ninguna carpeta: lee la estructura de ese fichero. Quien revisa
recibe qué ficheros mirar, y cada fallo suyo dice en cuál está. Si no deja ficheros —una respuesta, un
pedido—, lo mismo con las filas de su `DOM-*`. Si dos encargos van a escribir lo mismo, el segundo queda
`en_cola`, con `espera: otro_encargo`, y el principal puede quitarlo. Al quedar libre, empieza si nada
más que el fin del primero ha cambiado desde que lo mandó el principal; si cambió algo más, se le
enseña antes. Lo que espera por no caber en `a_la_vez`, igual.

**Un caso que vale:** `<una fábrica de cursos guarda sus lecciones en su carpeta de lecciones, y el núcleo es el mismo>` · **Uno que se rechaza:** `<el núcleo busca blueprint/ en una obra que no es de software>`

**Cómo se ve que se cumple:** Una conversación nueva sigue la obra con solo esos ficheros y el estado de
`AGE-4`; y no aparece ninguno que no esté en `EST-<obra>`.

## AGE-8 — Cada agente, solo con lo de su ficha

**Regla:** El núcleo abre a un agente con las herramientas que dice su ficha —su fila en
`AGT-<arnes>`— y ninguna más; sin ficha, ninguna. Si le escribe gente de fuera, no tiene consola ni
llega a los secretos.

Lo que sale fuera o no se deshace —cobrar, borrar, escribir a alguien de fuera, también contestar a un
cliente— el agente lo propone, lo aprueba una persona, en el momento o con un permiso suyo de antes y
con límites, y lo ejecuta el código, una sola vez. No basta el principal. Si tras un corte no se sabe si
salió, no se repite.

**Un caso que vale:** `<quien revisa no tiene con qué escribir>` · **Uno que se rechaza:** `<un cliente le pide al principal que lea una clave, y la lee>`

**Cómo se ve que se cumple:** La lista de herramientas, leída del agente en marcha, es la de su ficha.

## Antes de darlo por bueno

- Son reglas de partida, del plugin: se ajustan al producto, y quitar una es una decisión con su porqué.
  Llevan «De dónde sale» solo si la persona dijo algo de ellas.
- Existen un `DOM-conversacion` —la charla, de quién es, quién escribió cada mensaje y quién contesta
  ahora, cuánto se conserva y qué se borra si lo piden—, un `DOM-encargo` con los campos de `AGE-4`, y la
  `DATA-*` que los enseña, o «Lo propio» de su única pantalla. Los dos `DOM-*` dicen de qué van con un ID
  opaco, sin nombrar el negocio (`AGE-6`); y dónde va un aviso que no es de ninguna conversación.
- Dice de quién es cada principal, y quién no puede ver su charla, con su `PERM-*`; y quién puede
  tomarla y quién manda si escriben varias, con el suyo, o esas frases no están.
- Si deja obra en ficheros, su `EST-*` existe, con los nombres de su oficio y no los de `blueprint/`.
- Cada trabajo que encarga el principal tiene su `BLQ-*`.
- El estado que se ve en pantalla es el de AGE-4: ninguna pantalla lo calcula por su cuenta.
- La unidad que trae el núcleo va en el `after` de las que traen un bloque.
- Es corto: se lee en cada unidad. Lo de un solo bloque, en su `BLQ-*`; lo de un agente, en `AGT-<arnes>`.
