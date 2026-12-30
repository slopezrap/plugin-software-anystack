---
redactado_por: "<PERSONA | /blueprint o /new-unit AAAA-MM-DD>"
---

# comun/acceso.md — quién puede qué

> Roles, permisos, sesión y cómo entra quien verifica.

## Roles

| Rol | Quién es |
|---|---|
| `<ROL>` | `<ACTOR_DE_PRODUCT.md>` |

## Matriz

Leer y escribir se miran por separado. Una acción que no es ninguna de las cuatro —aprobar,
enviar, exportar— lleva su propio `PERM-n`.

| Rol | Recurso | Crear | Leer | Editar | Borrar | Condición |
|---|---|:-:|:-:|:-:|:-:|---|
| `<ROL>` | `<RECURSO>` | sí/no | sí/no | sí/no | sí/no | `<p. ej. solo lo suyo>` |

## La sesión

- **Cómo se entra:** `<contraseña · enlace mágico · inicio único de la organización · passkey>`.
  Es intención de producto; quién guarda la identidad es una decisión de stack.
- **Cuánto dura y cómo caduca:** `<NÚMERO_Y_QUÉ_VE_EL_USUARIO>`
- **Cómo se sale:** `<QUÉ_SE_INVALIDA>`
- **Cómo se recupera el acceso:** `<EL_PRODUCTO_LO_HACE · LO_HACE_EL_PROVEEDOR_DE_IDENTIDAD>`
- **Quien no tiene cuenta pero sí algo suyo** —una conversación, un carrito—: `<qué lo identifica,
  cuánto dura y qué pasa en otro dispositivo · se borra si no hay nadie así>`

Sin sesión —una API sin usuarios, una herramienta sin entrada—: «no aplica», con su porqué.

## Identidades de prueba

La prueba en vivo entra con estos roles, y demostrar lo que un rol no puede ver pide una
segunda identidad. Aquí va cómo se obtiene cada una, **nunca un secreto**, que acabaría en el
repo y en la evidencia: una orden de semilla, el nombre de una variable de entorno, un atajo
solo de pruebas.

| Rol | Cómo la obtiene quien verifica |
|---|---|
| `<ROL>` | `<la semilla · la variable NOMBRE · un atajo de pruebas>` |
| `<SEGUNDO_ROL — demuestra lo que el primero no debe ver>` | `<…>` |

## PERM-1 — `<QUIÉN_PUEDE_QUÉ>`

**Regla:** `<EL_ROL puede / no puede HACER_ESTO sobre ESTE_RECURSO cuando…>`

**De dónde sale:** `<BR-n, o la línea de ORIGINAL.md>`

**Se permite cuando:** `<CONDICIONES>`

**Se deniega cuando:** `<CONDICIONES>`

**Al denegar:** en pantalla, `<MENSAJE_O_ESTADO>` · en la API, `<ERR-permiso u otro>` · en el
registro, `<QUÉ_QUEDA>`

**Casos mínimos:**

| Caso | Quién | Sobre qué | Resultado |
|---|---|---|---|
| permitido | `<ROL>` | `<lo suyo>` | pasa |
| denegado | `<ROL>` | `<lo de otro, pidiéndolo por su id>` | se deniega |

## Antes de darlo por bueno

- Cada permiso dice quién, sobre qué, qué acción y con qué condición.
- Cada permiso tiene su caso de negación, y la negación dice qué se ve y qué responde la API.
- La seguridad no se delega en la interfaz: quien llama directo al servicio recibe el mismo no.
- Si hay usuarios, al menos dos identidades de prueba, y ningún secreto escrito.
