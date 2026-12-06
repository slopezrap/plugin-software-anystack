# Cómo se cortan las unidades

Qué es una unidad, qué va en cada zona del blueprint, qué se gana una fundación, en qué orden se
construye y lo que falta siempre. Lo abren las skills que escriben o revisan el plan.

## Qué es una unidad

Una capacidad que un actor completa de principio a fin, con criterios propios que alguien puede
comprobar por separado. No un control, ni un campo, ni un paso de un flujo más largo, ni tres
capacidades juntas para ahorrar un fichero. Al cortar, sus criterios aún no están escritos —los
escribe el contrato de su oleada (`criterios.md`)—: se mide en lo que declara.

```
   no se puede escribir su «Al terminar» sin contar lo que hace otra pantalla   es un trozo: se junta
   su «Qué consigue el actor» cuenta más de un objetivo de un actor            son dos: se parte
```

Si es al escribir sus criterios cuando se ven dos objetivos, la unidad sale del frente de su
oleada sin criterios, y partirla es de la persona: edita el blueprint a mano y `/reslice`
(`criterios.md` §2).

Una unidad cuesta su vertical entera, su prueba en vivo y su firma, así que no nace de papeleo:
un defecto se arregla en la unidad que lo tiene, y lo que le falta a una evidencia se cierra
produciéndolo. Ninguno de los dos abre unidad.

Su `kind`: `ui` si un actor la ve; `backend` si es una capacidad sin pantalla; `foundation` si
es lo que otras necesitan para existir. Cada `BR-*` lo hace cierto al menos una unidad que lo
cita. Lo que nadie cita no se construye.

## Qué va en cada zona

```
   ¿vale para todo el producto?                    comun/        se lee en cada unidad: corto
   ¿lo usan dos unidades o más, o lo nombra en     compartido/   un fichero por cosa
    su `uses` otro fichero de compartido/?
   ¿es de una sola?                                en su fichero de unidad
```

Mientras no lo use una segunda ni lo nombre otro fichero de `compartido/`, se queda en la
unidad. Subirlo entonces a `compartido/` es una mudanza —mismo ID de regla, otro fichero—, no
un cambio de contrato.

## Algo que se vea, cuanto antes

Primero lo mínimo que sostiene; en cuanto haya una unidad visible que se pueda construir, va.
Un motor o un flujo sin consumidor no va antes que él: nada caza un contrato equivocado hasta
que llega quien lo usa.

## Las fundaciones

No son pantallas, pero se construyen y se firman antes que quien depende de ellas: toda unidad
que necesita una la lleva en su `after`.

- **El esquema base.** Crea el almacén desde cero. Cita `comun/reglas.md`, pero no el dato
  de una entidad: todavía no hay API ni cliente, así que no puede cumplir honestamente un
  contrato de valor único. Ese contrato lo llevan las unidades que leen y escriben por él.
- **Identidad y sesión**, si hay usuarios: construye la identidad, la sesión y sus servicios, y
  los prueba sin pantalla. Cita `PERM-*` y el `DOM-*` que guarda identidad y sesión. Además
  de cada `PERM-*`, prueba que la API rechaza una sesión caducada o cerrada aunque la pantalla
  aún la tenga, que la credencial no sale nunca en una URL, un registro ni la evidencia, y que
  un intento fallido deja rastro.
- **El armazón**, si el producto tiene más de una pantalla: el marco, la navegación, el
  inventario de componentes y el enganche de los tokens, una vez. Cita los `ARM-*`, y toda
  unidad `ui` lo lleva en su `after`. Prueba que la navegación enseña a cada rol exactamente
  lo que sus permisos dejan, y que ningún color, tamaño o espacio va escrito a mano fuera de los
  tokens.
- **Las pantallas de sesión**, si hay una sesión en la que se entra desde una pantalla: entrar,
  salir, que caduque y recuperar el acceso. No es una fundación: es una unidad `kind: ui`,
  con la identidad y el armazón en su `after`, y pasa por `/design-ref` como cualquier
  pantalla. Es la mitad visible de la fundación de identidad: llama a sus servicios y no los
  reimplementa, y ninguna otra unidad dibuja su propio inicio de sesión. Sin ella, el inicio
  de sesión se construye dentro de la primera pantalla que lo necesita, y salir, caducar y
  recuperar, dentro de ninguna. Sus controles obligatorios son los del método de entrada que
  fija `comun/acceso.md`; ese método y quién guarda la identidad son seguridad, y sus
  decisiones, irreversibles. Crear una cuenta y administrar usuarios son otros objetivos: sus
  propias unidades.
- **Un motor o un flujo**, solo si se gana la fundación:

```
   lo consume más de una unidad                                    fundación propia
   tiene criterios que se comprueban aparte de la pantalla:
     · rules_engine con dos reglas R-n o más
     · compute_engine con `ventana` distinta de `ninguna`,
       o con más de una transformación T-n
     · agent_graph, siempre
     · flujo con `reintentos.politica` distinta de `ninguna`       fundación propia
   nada de eso                                                     vive dentro de la unidad
                                                                   que lo usa
```

  Lo que decide es un valor de su fichero, no que el campo exista: los moldes traen todos
  los campos. Con un solo consumidor, la fundación va justo delante de él en `order`, y ese
  consumidor ya es su camino real.

- **El arnés de agentes** se cuenta por los motores con modelo que corren sobre él: si son de
  más de una unidad, es fundación, y su camino real es el primero de esos motores corriendo por
  él. Con uno solo y sin bucle de evaluación, vive en esa unidad, en su sección «Lo propio».
- **La pantalla de revisión del bucle de evaluación** no se cuenta así: siempre es una unidad
  `ui` propia —una persona confirma o corrige ahí, y eso es un criterio propio—, justo detrás
  del primer motor que produce ejecuciones reales.

## El esqueleto andante

Por cada fundación de motor o de flujo con varios consumidores se declara, en la misma
pasada, la unidad real más fina que la atraviesa de punta a punta —origen → flujo → motor →
valor comprobable → una ruta—, con su `order` justo detrás. Deliberadamente fina: sin pulir más
estados que los suyos. Puede pintarse en una ruta de depuración y no esperar al armazón ni a
un diseño: entonces su decisión la nombra en `sin_design_ref:`, que es lo único que deja a
una pantalla sin contrato visual entrar en una oleada. En cuanto use una ruta que los usuarios
verán, lleva el armazón en su `after` y pasa por `/design-ref`. Si el producto aún
no tiene superficie, es `kind: backend` y prueba la misma cadena por el almacén y la API.

Si la capacidad no se puede probar así de fina, no la cortes como fundación: nunca fue
separable del producto.

## Lo que falta siempre

Lo que nadie escribió no lo cita ninguna regla y sale sin hacer, con todo en verde. Esta lista
es corta y fija. La repasan `/audit-blueprint` e `/init-build` antes de construir, y
`/audit-product` después; cada punto es «sí» o «no aplica», y el «no aplica» también se
escribe, con su porqué, donde iría el «sí» —el párrafo de abajo—: sin él, lo decidido no se
distingue de lo olvidado.

- **la sesión entera**: salir, que caduque, recuperar el acceso;
- **los otros estados de cada pantalla**: `cargando`, `vacio` y `error`, además de `lleno`; y
  lo que ve quien no tiene permiso, que lo dice el «Al denegar» de su `PERM-*`;
- **qué pasa cuando el servicio no responde**, y qué ve el usuario mientras tanto;
- **el borrado**: qué desaparece cuando alguien borra su cuenta o un registro, y qué se conserva;
- **idioma y accesibilidad**, si este producto los necesita;
- **el despliegue de verdad**: dónde vive, con qué variables, quién lo lanza;
- **cómo te enteras de que algo se ha roto** en producción;
- **lo que hay que pedir fuera**: cuentas, permisos, credenciales, el repositorio o la plantilla
  que crea otro equipo, una aprobación — lo que no se consigue desde este repo y tarda días.
  Pedido tarde, deja parada una unidad terminada que no se puede firmar sin ello.

Un «sí, hace falta» se escribe en su fichero —`comun/acceso.md` para la sesión, la unidad
para sus estados, `comun/errores.md` para la caída del servicio, la sección «Dato» de su
`DOM-*` para el borrado, `ARM-7` de `comun/armazon.md` para idioma y accesibilidad— y, si hay
que construirlo, como unidad. Una decisión que se queda solo en `DECISIONS.md` no la construye
nadie. El despliegue, cómo te enteras de que algo se rompe y lo que hay que pedir fuera no son
del blueprint: los resuelve `/init-build`, en `obra/stack-infra.md`.

Es la lista que más `juicio:` produce, porque por definición nadie escribió nada sobre ella. Se
dice así en cada entrada; no se fuerza una cita para que parezca `derivada`. Un principio tan
general como «el usuario sabe siempre qué ha pasado» inclina el diseño de un error, pero no
dice si el borrador se conserva: eso es `inclinada:` como mucho.
