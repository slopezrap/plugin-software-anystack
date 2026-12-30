---
id: INT-<sistema>
uses: []
redactado_por: "<PERSONA | /blueprint o /new-unit AAAA-MM-DD>"
---

# INT-<sistema> — `<NOMBRE_DEL_SISTEMA_DE_FUERA>`

> El contrato con algo que no controlas: una API de terceros, un webhook, una cola, pagos,
> correo, almacenamiento, un proveedor de modelos. Lo que más importa es qué pasa cuando el
> otro lado falla, tarda o responde raro.
>
> Si aún no se sabe cuál es, su nombre es `sin nombrar`: se escribe solo lo que el producto necesita de él,
> y sus números quedan «al conocerlo». Su unidad no se firma hasta entonces.

**Para qué se usa y qué la dispara:** `<…>` · **De dónde sale:** `<BR-n, o la línea de ORIGINAL.md>`

```yaml
direccion: "<saliente | entrante | las dos>"
protocolo: "<http | webhook | cola | sdk | fichero>"
tiempo_de_espera_ms: <NÚMERO>
reintentos: { politica: "<ninguna | lineal | exponencial | cola>", maximo: <NÚMERO> }
idempotencia: "<la clave con la que se reconoce una repetición, o «no aplica» y por qué>"
limites: "<peticiones por unidad de tiempo, tamaño, cuota — con número — y qué se hace al llegar>"
es_fuente_de_la_verdad_de: "<nada | qué dato>"
```

## Lo que se manda y lo que vuelve

| Se manda | Tipo lógico | Obligatorio | Regla |
|---|---|:-:|---|
| `<campo>` | `<tipo>` | sí/no | `<…>` |

| Vuelve | Tipo lógico | Para qué se usa dentro |
|---|---|---|
| `<campo>` | `<tipo>` | `<…>` |

**Qué dato sale del producto hacia fuera:** `<QUÉ, y si es personal>`

## Secretos y entornos

- **Secreto:** el nombre de la variable, `<NOMBRE>` —nunca su valor—, y cómo se autentica:
  `<CLAVE · OAUTH · FIRMA…>`.
- **Entorno de pruebas del proveedor:** `<su sandbox o modo de prueba, y cómo se obtiene una
  credencial de él>`.
- **Contra qué se comprueba:** `<el proveedor real o su entorno de pruebas — cuál>`. Lo que no
  vale lo dice `obra/stack.md`, «Integraciones».

## Si es un webhook

- **Cómo se sabe que es de quien dice ser:** `<la firma y con qué se verifica>`
- **Si llega dos veces o desordenado:** `<REGLA>`
- **Qué se responde y en cuánto tiempo:** `<…>`

## Cuando falla

| ID | Fallo | Qué hace el producto | Error que se ve | Reintenta | Qué queda guardado | Cómo se provoca en una prueba |
|---|---|---|---|:-:|---|---|
| F-1 | no responde o tiempo agotado | `<…, y su alternativa o modo degradado si lo tiene>` | `<ERR-integracion — el tipo>` | sí/no | `<…>` | `<apuntar el destino a algo inalcanzable, cortar el trabajo a medias, una bandera solo de pruebas, pasada como argumento a una orden de obra/stack.md, nunca como variable delante. Nunca una dependencia real>` |
| F-2 | rechazo del proveedor | `<…>` | `<…>` | sí/no | `<…>` | `<…>` |
| F-3 | límite alcanzado | `<…>` | `<…>` | sí/no | `<…>` | `<…>` |
| F-4 | respuesta que no cumple el contrato, o a medias | `<…>` | `<…>` | sí/no | `<…>` | `<…>` |

El error es un tipo de `comun/errores.md`; el mensaje lo pone la unidad en su `ERR-n`, citando
este `F-n`.

**Qué se registra y qué se mide:** `<QUÉ, y con qué identificador de correlación>` · **Qué se
guarda y se audita cuando sale bien:** `<…>`

## Antes de darlo por bueno

- Hay contrato de ida y de vuelta, tiempo de espera y reintentos con número.
- La idempotencia está dicha si la llamada se puede repetir.
- Ningún secreto escrito.
- Cada fallo lleva a un error con su salida.
- Qué se registra lleva su identificador de correlación.
- Está dicho el entorno de pruebas del proveedor y cómo se consigue su credencial.
