# Infraestructura y registros, por extenso

> Un hueco aquí no impide construir; impide juzgar nada de lo desplegado.

Es el compañero frío de `obra/stack.md`: no se carga solo, se lee con `Read` cuando hace falta.
La duda entre los dos se resuelve así: **¿lo necesita la obra para correr una orden, o lo
necesita una persona para entender el despliegue?** Lo primero va en `stack.md`; lo segundo,
aquí.

## Arquitectura

En responsabilidades y consecuencias, no como lista de tecnologías.

- Qué queda dentro del sistema y qué sistemas, proveedores o equipos quedan fuera: `<…>`
- La estrategia —web, móvil, API, procesos de fondo, eventos— y por qué: `<…>`
- Los grandes bloques y qué responsabilidad tiene cada uno: `<…>`
- Los escenarios que más importan en ejecución —la operación normal, un fallo de proveedor, un
  pico de carga, una actualización de datos, la recuperación tras un error— y qué hace el
  sistema en cada uno: `<…>`

## Despliegue y entornos

- Entornos que existen y para qué: `<LOCAL / DESARROLLO / PRE / PRODUCCIÓN — y quién toca cada uno>`
- Cómo sale: `<CONTENEDORES, IMÁGENES, ORQUESTADOR O NINGUNO, CI>`
- El único objetivo contra el que la obra construye, migra y siembra: `<LOCAL O DESARROLLO — el de «URLs locales» de stack.md>` —la suite, sobre su propio almacén en él—
- Si ese objetivo es remoto, la orden que corre aparte con el reloj movido es «no aplica» en
  `stack.md`: trabaja sobre una copia del almacén local.
- Versiones fijadas en producción: `<CÓMO, o «no aplica»>`
- Inquilinos, regiones o residencia del dato, si condicionan algo: `<… o «no aplica»>`

## Credenciales y secretos

- Dónde viven y qué se commitea: `<p. ej. solo .env.example>`
- Cómo consigue la obra un valor local que funcione: `<…>`
- Cómo se rotan: `<… o «no aplica»>`
- El proveedor del juez, si hay evaluación en vivo: `<SU CREDENCIAL, aparte de la del modelo que juzga — o «no aplica»>`

| Variable de configuración | Para qué | Valor seguro por defecto | Dónde se define | Cómo se valida |
|---|---|---|---|---|
| `<NOMBRE>` | `<…>` | `<…>` | `<…>` | `<…>` |

Nunca un secreto real aquí, en `stack.md` ni en `evidence/`.

## Lo que hay que pedir fuera

Lo que el producto necesita y no se consigue desde este repo, y tarda días: cuentas, permisos,
credenciales, el repo o la plantilla que crea otro equipo, una aprobación de una tienda o de un
proveedor. Pedido tarde, deja parada una unidad terminada que no se puede firmar sin ello.

- `<QUÉ — QUIÉN LO DA — QUÉ UNIDADES LO ESPERAN — sin pedir / pedido el <fecha> / concedido>` — o «nada»

## Observabilidad, compromisos y presupuesto

- Métricas, trazas, paneles: `<… o «todavía ninguno»>`
- Cómo te enteras de que algo se ha roto en producción: `<…>`
- Compromisos de servicio: `<los números de PRODUCT.md §10, y dónde se miden>`
- Topes de coste que conviene saber antes de correr algo caro: `<… o «ninguno» — con el
  presupuesto del juez, si hay evaluación en vivo: su conjunto de casos solo crece>`

## Operación

- Quién opera el sistema: `<…>`
- Copias de seguridad, y cómo se prueba que se puede restaurar: `<… o «no aplica»>`

| Riesgo técnico o de operación | Impacto | Probabilidad | Qué lo mitiga | La señal de que ha pasado |
|---|---|---|---|---|
| `<RIESGO>` | `<…>` | `<…>` | `<…>` | `<…>` |

## Trampas medidas

> Una entrada por trampa: qué pasó, qué parecía desde fuera, cuándo se midió y qué la cierra.
> Es la forma larga, para una persona; la corta va donde muerde (`trampas.md` de `/build-unit`).

Las de abajo vienen con el molde, por los servidores que trae `.mcp.json` y las skills de
terceros. Las del producto se añaden detrás, con su fecha.

- **Espejo corporativo de npm → `ETARGET` o un 403 al instalar o actualizar una skill de
  terceros.** Se corre esa orden con `npm_config_registry=https://registry.npmjs.org`; la
  configuración global no se toca.
- **Proxy corporativo de npm → el servidor MCP no arranca**, y Claude Code dice
  `CONNECTION_CLOSED`, sin nada que apunte a la causa. Por eso los servidores de `.mcp.json`
  fijan `npm_config_registry` al registro público, solo para esos procesos.
- **zsh: `PIPESTATUS` no existe**, y un guarda en rojo queda grabado en verde. Es `pipestatus`,
  en minúscula y desde 1. Mejor no usar tubería: salida a fichero y `echo "exit=$?"` detrás.
- **Dos proyectos, un perfil de Chrome → «el navegador está ocupado».** `chrome-devtools-mcp`
  usa por defecto un solo perfil compartido, y solo un navegador puede usarlo a la vez. Aquí va
  con `--isolated`: un perfil temporal y un navegador limpio en cada corrida, sin estado de la
  anterior que tape un fallo. Si el producto pide una sesión que no se quiere repetir en cada
  prueba, se cambia por `--user-data-dir=${HOME}/.cache/chrome-devtools-mcp/<este-proyecto>`,
  con el nombre escrito tal cual —`.mcp.json` expande `${HOME}`, pero no promete
  `${CLAUDE_PROJECT_DIR}` en los argumentos—, aceptando que la segunda corrida hereda las
  cookies de la primera.
- **Muchas sesiones a la vez → una más se queda sin `browser-mcp`.** No lanza Chrome: se
  engancha al tuyo por una extensión, y según su documentación cada sesión lleva su servidor en
  un puerto de un rango fijo. Ese rango es su techo de sesiones a la vez.
- **El mismo servidor MCP en dos ámbitos → gana el que no querías.** Se declara en uno solo.
  Con el mismo nombre en el ámbito de usuario y en `.mcp.json`, la pestaña Code de la app de
  escritorio usa el de usuario, entero —los campos no se mezclan—, que no lleva `--isolated`, ni
  el registro fijado, ni las marcas que apagan su telemetría. Se quita el de usuario (`claude mcp remove <nombre> -s user`); a una
  carpeta que no tenga el servidor se le da su `.mcp.json`, no se vuelve a declarar en el de
  usuario.
- **`npx skills@1.10.1 install` y `npx impeccable@4.13.2 install` dejan además un árbol
  duplicado en `.agents/`**, que Claude Code no lee. Va en `.gitignore`.

## Cómo se escriben los guiones de preparación y captura

Los guiones con los que un producto se prepara, se corre y se captura son código, y fallan de
tres formas que no se parecen a su causa:

- **Un control puesto en un camino que el infractor no toma no es un control.** El guarda que
  comprueba que no sale un secreto va en el cuello de botella por el que pasa todo lo que sale,
  no dentro de uno de los procesos que escriben evidencia: el siguiente proceso inventará otra
  ruta.
- **Lo que se arranca en segundo plano lleva candado de instancia única y muere solo.** Dos
  vigías sobre el mismo objetivo se estorban —el segundo actúa sobre lo que el primero ya
  cerró—, y nada de una corrida sigue vivo al día siguiente.
- **Un reintento no puede pisar lo bueno**: se escribe a un temporal y solo se promueve si vale;
  si no, el reintento fallido borra la captura que ya había salido bien.

## Dónde leer los registros, en detalle

`stack.md` guarda una línea por fuente. Aquí, la orden entera, cómo es una línea sana y cómo
es una que engaña.

- consola del navegador: `<…>`
- servidor: `<…>`
- trabajos: `<…>`
- almacén: `<…>`
- proveedores: `<…>`
- Android / iOS: `<… o «no aplica»>`
