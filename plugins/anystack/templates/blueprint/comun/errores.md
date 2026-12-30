---
redactado_por: "<PERSONA | /blueprint o /new-unit AAAA-MM-DD>"
---

# comun/errores.md — la forma común de un error

> Qué tiene todo error del producto y qué tipos hay. Los errores concretos —«el código de
> descuento caducó»— viven en su unidad, `ERR-1`, `ERR-2`…, con la forma de su molde, y cada uno
> dice de qué tipo de aquí es. Un fichero de `compartido/` cita solo el tipo, nunca un `ERR-n`
> de una unidad, que no es único.

## Lo que cumple todo error

- **Lo que ve el usuario:** `<UN_MENSAJE_SIN_JERGA, DÓNDE_APARECE, Y_QUÉ_PUEDE_HACER>`
- **Lo que responde el servicio:** `<LA_FORMA_COMÚN: código, cuerpo, identificador de correlación>`
- **Lo que queda en el registro:** `<NIVEL_Y_CAMPOS>`
- **Lo que no pasa nunca:** enseñar una traza · perder lo que el usuario había escrito ·
  reintentar sin fin · dejar una escritura a medias · sacar un secreto o un dato personal a un
  registro · `<LO_PROPIO_DE_ESTE_PRODUCTO>`
- **Cuando el servicio no responde:** `<QUÉ_VE_EL_USUARIO_MIENTRAS_TANTO_Y_DESPUÉS>`

## Los tipos

El ID de un tipo es su nombre: `ERR-validacion`, `ERR-permiso`… Quita el que el producto no
tenga y añade el que le falte. Los códigos y los niveles son técnicos: si la persona no los dijo,
se quedan en hueco.

| Tipo | Cuándo | Qué puede hacer el usuario | Respuesta del servicio | Registro |
|---|---|---|---|---|
| `ERR-validacion` | La entrada no vale o está incompleta | Corregir el campo | `<CÓDIGO — la fija /init-build>` | `<NIVEL — la fija /init-build>` |
| `ERR-permiso` | No está autorizado | Pedir acceso o cambiar de cuenta | `<CÓDIGO — la fija /init-build>` | `<NIVEL — la fija /init-build>` |
| `ERR-no-encontrado` | No existe o no puede verlo | Volver, listar o crear | `<CÓDIGO — la fija /init-build>` | `<NIVEL — la fija /init-build>` |
| `ERR-conflicto` | El estado cambió o hay un duplicado | Refrescar y resolver | `<CÓDIGO — la fija /init-build>` | `<NIVEL — la fija /init-build>` |
| `ERR-red` | Sin conexión o tiempo agotado | Reintentar | `<CÓDIGO — la fija /init-build>` | `<NIVEL — la fija /init-build>` |
| `ERR-servidor` | Fallo interno inesperado | Reintento limitado y aviso | `<CÓDIGO — la fija /init-build>` | `<NIVEL — la fija /init-build>` |
| `ERR-sesion` | Si hay sesión: caducó o se cerró | Entrar otra vez, sin perder lo escrito | `<CÓDIGO — la fija /init-build>` | `<NIVEL — la fija /init-build>` |
| `ERR-tope` | Si hay un tope de gasto o de uso: se agotó | `<esperar, subirlo o la alternativa>` | `<CÓDIGO — la fija /init-build>` | `<NIVEL — la fija /init-build>` |
| `ERR-integracion` | Falla un sistema de fuera | Lo que diga su `INT-*` | `<CÓDIGO — la fija /init-build>` | `<NIVEL — la fija /init-build>` |

El mensaje no afirma lo que la condición no sostiene: «alguien lo cambió» cuando solo caducó es
un mensaje falso.

## Antes de darlo por bueno

- La forma común dice qué se ve, qué responde el servicio y qué se registra.
- Cada tipo tiene su salida para el usuario.
- Está dicho qué ve el usuario cuando el servicio no responde.
