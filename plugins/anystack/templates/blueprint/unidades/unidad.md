---
id: SCR-000
kind: ui                  # foundation · ui · backend
platforms: [web]          # web · android · ios · cli · desktop — o [all] si no tiene superficie
route: /<ruta>            # null si no tiene. Con móvil, una por plataforma: { web: /<ruta>, android: <enlace profundo>, ios: <enlace profundo> }
order: 10
after: [SCR-000]          # en una sola línea: de ella sale el mapa. Las unidades que tienen que estar firmadas antes
uses: [DOM-<entidad>]     # los ficheros de compartido/ que hay que leer para construirla
ui_states: [cargando, vacio, error, lleno]    # y obsoleto si el dato puede llegar tarde; [] si no tiene pantalla
design_ref:               # lo escribe /design-ref. Vacío en kind: ui = todavía sin contrato visual
redactado_por: "<PERSONA | /blueprint AAAA-MM-DD>"
---

# SCR-000 — `<NOMBRE_QUE_VE_EL_USUARIO>`

## Qué consigue el actor

Como `<ACTOR>`, `<QUÉ_CONSIGUE>`, para `<BENEFICIO>`. Hace cierta: `<BR-n>`.

- **Llega desde:** `<pantalla, evento o enlace>`, con `<el dato que ya tiene que existir>`.
- **Al terminar:** queda guardado `<QUÉ_CAMBIA>`, responde `<QUÉ>`, deja en el registro `<QUÉ,
  o «nada»>`, se ve `<QUÉ_AVISO>` y se va a `<DESTINO>`.

## Cómo ocurre

1. `<PASO>`
2. `<PASO>`

**Variantes:**

| Cuándo | Qué pasa | Cómo acaba |
|---|---|---|
| `<condición>` | `<…>` | `<…>` |

**Lo que valida al entrar:**

| Campo | Tipo lógico | Obligatorio | Regla |
|---|---|:-:|---|
| `<campo>` | `<tipo>` | sí/no | `<regla, o DOM-x/INV-n>` |

La acción `<es / no es>` una sola transacción, y repetirla `<es / no es>` seguro: una repetición
se reconoce por `<LA_CLAVE, o el CORE-n que la fija>`.

## Qué usa y por qué

Cada línea, un puntero con las reglas concretas que le aplican —a `compartido/`, o a «Lo
propio» de abajo, sin prefijo—, o «no aplica porque…».

- **Dato:** `<DOM-x/VU-1, DOM-x/VU-2 — o VU-1 de «Lo propio»>`
- **Reglas de la entidad:** `<DOM-x/INV-1, la transición que ejecuta DOM-x/TR-1, las prohibidas DOM-x/TP-2>`
- **Reglas de todo el sistema:** `<CORE-n>`
- **Integración:** `<INT-y/F-1 — o no aplica porque…>`
- **Motor:** `<ENG-z/R-1 — o no aplica porque…>`
- **Flujo:** `<PIPE-w — o no aplica porque…>`
- **Arnés de agentes:** `<AGT-… — o no aplica porque ningún motor de esta unidad llama a un modelo>`
- **Armazón:** `<ARM-1, ARM-3 — los componentes compartidos que usa>`

## Quién puede

`<PERM-n>`: `<quién puede y quién no, en una frase>`. Lo que no puede ver la segunda identidad
de prueba: `<QUÉ>`.

## Estados de pantalla

| Estado | Qué se ve | Qué se puede hacer |
|---|---|---|
| cargando | `<…>` | `<…>` |
| vacio | `<mensaje>` | `<acción principal>` |
| error | `<mensaje>` | `<reintentar…>` |
| lleno | `<contenido>` | `<acciones>` |

Se abre en `<ESTADO>`. Si el dato puede llegar tarde, también `obsoleto`. Y cada acción que se
deshabilita, con cuándo. Lo que ve quien no tiene permiso no es un estado: lo dice el «Al
denegar» de su `PERM-*`.

## Qué puede fallar

Los errores propios de esta unidad, cada uno con su tipo de `comun/errores.md`.

### ERR-1 — `<NOMBRE>`  (tipo: `<ERR-conflicto>`)

- **Cuándo ocurre:** `<la condición — que es también cómo se provoca>`
- **Qué se ve:** `<el mensaje literal>`
- **Qué puede hacer:** `<la salida>`
- **Qué responde:** `<el código, y si persiste algo o no persiste nada>`
- **Qué queda en el registro:** `<la línea que tiene que aparecer, o «la del tipo»>`
- **Qué no pasa:** `<lo que se comprueba mirando>`

## Lo propio: `<qué>`

> Solo si esta unidad tiene algo que no usa ninguna otra; cómo se escribe lo dice
> `blueprint/README.md`. Si no tiene nada, se borra.

## Lo que se ve

- **Diseño:** el de `design_ref`. **Componentes que reutiliza:** `<ARM-3: …>`
- **Controles obligatorios:** `<los que el diseño no puede perder: la acción principal, el campo
  que exige una regla, la salida de un error>`
- **Dónde aparece cada dato:**

| Dato | Dónde en la pantalla | Formato |
|---|---|---|
| `<DOM-x/VU-1>` | `<selector o componente — la fija /build-unit>` | `<ARM-6>` |

- **Textos:** `<los literales que fija el producto>`
- **Adaptación y accesibilidad propias:** `<lo que se salga de ARM-7, o «las de ARM-7»>`
- **Diferencias entre plataformas:** `<lo que cambia entre web, Android e iOS, o «ninguna»>`

## Criterios

Numerados, y cada uno con un hecho observable. Las formas: «Cuando…», «Si…», «Mientras
`<estado>`…», «Donde `<contexto o rol>`…».

- **AC1:** Cuando `<…>`, el sistema `<…>`.
- **AC2:** Si `<la condición de ERR-1>`, el sistema `<lo que ERR-1 promete>`.
- **AC3:** Cuando `<la segunda identidad pide por su id lo que no es suyo>`, el sistema `<lo deniega con …>`.

## Cómo se comprueba

Las órdenes llevan el nombre que les da `stack.md`; aquí no se inventa ninguna.

```yaml
tests: ["<COMMAND_TEST_UI>", "<COMMAND_TEST_API>"]
semilla: "<el dato que tiene que existir antes de probarla, y cómo se crea cada vez igual: <COMMAND_SEED>, una escritura por la API…>"
ordenes_propias: []       # la que solo vale para esta unidad —la de su flujo, el registro de su servicio—; la añade /build-unit
comprobacion_del_dato:
  consulta_al_almacen: "<la consulta real que enseña lo que se ve — la fija /build-unit>"
  sonda_de_la_api: "<el endpoint o servicio real — la fija /build-unit>"
  donde_se_ve: "<el selector o componente — la fija /build-unit>"
  se_espera: "Lo que se ve es lo que devuelve la API y lo que hay en el almacén, con los permisos de quien mira."
evidencia:
  web: [captura, consola, red]
  vistas: [{ nombre: escritorio, ancho: 1440, alto: 900 }, { nombre: movil, ancho: 390, alto: 844 }]
  movil: [captura, registro_del_dispositivo, grabacion_del_flujo]     # quita lo que no tenga
limpio: "sin errores en la consola, sin 5xx ni excepciones sin controlar, sin restricciones violadas"
```

## Antes de darla por buena

- `after` solo nombra unidades que existen, y `uses`, ficheros que existen.
- Cada ID citado en el cuerpo existe en el fichero que se nombra.
- Cada criterio nombra un hecho observable, y ninguno se esconde tras una palabra hueca.
- Cada `ERR-n` tiene un criterio que lo provoca, cada permiso su caso de negación, y cada
  variante de «Cómo ocurre», su criterio.
- Cada dato que se ve tiene su origen en el almacén y en la API.
- Nada depende de constantes del cliente, JSON local ni respuestas simuladas.
