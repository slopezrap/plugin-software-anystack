# /build-unit — probar en vivo (paso 5)

Lo abre el paso 5 (cuándo, lo dice allí) y el paso 8, sobre lo que cambió un arreglo. Recórrelo
entero.

Tres cosas no se negocian: **sin runtime vivo no hay prueba**; lo que se ve se compara contra
valores que tú anotaste antes; y la evidencia la abres tú.

---

## 1. Antes de arrancar

- Deja listo el objetivo con `<COMMAND_PREPARE_TARGET>`, y otra vez después de cada arranque
  que reinstale: su estado se degrada solo entre corridas, y lo que se cae —un permiso, una
  sesión, una semilla— falla con un síntoma que no nombra su causa.
- Arranca tú, una vez por plataforma, en segundo plano, y espera a que responda. Tú y no el
  agente: lo que arranca un agente se para cuando él termina, y `/fit-unit` anda su tramo sobre
  esa misma instancia. Recorre los escenarios sobre ella: cada relanzamiento reconstruye la app
  entera.
- Si ya hay un runtime vivo, solo vale si trae el código de esta unidad: en una oleada la app
  lleva viva desde la primera unidad, y reutilizarla sin más da un verde falso sin avisar. Si
  tocaste código que debería estar sirviendo, recárgalo o relánzalo antes de probar.
- Si necesitas un registro o un dato de entorno, `Read` de `obra/stack-infra.md`. Si vas a
  escribir o tocar un guion de preparación y captura, lee antes en ese fichero cómo se
  escriben: fallan de formas que no se parecen a su causa.
- El emulador, el almacén de pruebas y el perfil del navegador son estado compartido: antes de
  instalar o sembrar, mira que no los esté usando otra sesión. Si la está usando, espera o usa
  otro objetivo; no instales ni siembres encima.

## 2. Anota los valores, tú

Si la unidad enseña un dato: consulta el almacén con `<COMMAND_DB_QUERY>`, llama a la API de
verdad y deja los dos en `result.txt` con `valor:`.

- Si enseña una lista, el valor no es un escalar: anota también cuántas filas devuelve para ese
  usuario. Y si hay filas de otro que no deberían aparecer, anota una: es el caso que tiene que
  estar ausente.
- Si el dato viene de un flujo que declara volumen, haz una corrida con ese volumen —un relleno
  real, o una semilla de ese tamaño—: lo que se rompe con miles de filas no aparece con diez. Si
  no hay con qué alcanzarlo, deja una línea `pendiente:`.

## 3. Mírala tú antes de gastar un agente

Si tiene pantalla: una captura por plataforma, abierta. Si algo está visiblemente mal —el texto
dice otra cosa, falta un control, un elemento cruza por encima de otro—, arréglalo ahí.

Y con el peor dato que le pueda llegar, no con la semilla bonita: el nombre largo con guion, el
correo sin cortes, cero y miles, el texto sin espacios —el catálogo de la skill `break-ui`, si
está instalada—, sembrado en el almacén, nunca con un interruptor en la interfaz.

Si es web y está `impeccable`, pásale su detector a esa página, una corrida por ancho, con la
salida a `evidence/<ID>/`: mide lo que la captura no dice —un contraste que no llega, un texto
que desborda—. Tras un inicio de sesión, engánchalo a un navegador que ya esté dentro, o
escaneará en verde la pantalla de entrada; enganchado no cambia de página ni de ancho, así que
lleva tú la página a esa pantalla y a ese tamaño antes de cada corrida. Si no pudo escanear, no
es un verde. Lo de calidad que marque —un contraste, un desborde— se arregla aquí, como lo de
la captura; lo que marque como gusto no se toca: lo decidió el diseño aprobado.

## 4. `validate-runtime`, uno por plataforma

Empieza sin contexto: lo que no le pases, no lo sabe. Dale:

- el ID, la plataforma, la ruta de la unidad y las URLs locales;
- el asidero del runtime que arrancaste —no la orden de arranque—, y que trae el código de
  esta unidad;
- los criterios numerados y los estados de `ui_states`, exactamente ésos;
- los valores que anotaste, el recuento de filas y la fila que debe estar ausente;
- el bloque «Cómo se comprueba» de la unidad, entero: la consulta, la sonda, dónde se ve, los
  anchos y la evidencia que pide;
- cómo se obtiene la identidad de prueba —de `comun/acceso.md`; nunca una contraseña en el
  encargo ni en la evidencia—, y la segunda identidad, si un permiso distingue usuarios;
- lo que hay que provocar, ya derivado: el punto 6;
- si trae un flujo con reintentos, su `como_provocar_un_fallo` y los números de frescura o
  volumen que se vayan a medir: `validate-runtime` lo busca por ese nombre y, sin él, para.

Mientras conduce, no edites lo que ese runtime sirve. Lo que veas tú mientras tanto, apúntalo en
`result.txt` y arréglalo cuando vuelva.

- Si actúan dos personas que se afectan —una envía y la otra recibe—, las dos a la vez, cada
  una en su sesión. Por turnos se prueban dos pantallas; lo que se rompe es lo que pasa entre
  ellas. Sin con qué abrir dos sesiones, ese criterio no está probado: dilo así.
- Con más de una plataforma, compara lo que devolvió cada una entre sí, no solo contra la API.

## 5. Que la pantalla escriba

`BD == API == pantalla` no prueba que la pantalla escriba: el botón puede estar muerto —la
petición que no sale, el servicio que responde bien sin guardar, el flujo que no corrió— con
los tres valores iguales. Si la unidad cambia algo:

```
   1. consulta el almacén, antes      <COMMAND_DB_QUERY>, y anota
   2. la acción, en la pantalla       no llames tú al servicio: se pulsa el botón
   3. que la petición salió           la red que validate-runtime está leyendo
   4. consulta el almacén, después    la misma consulta, y compara
```

Y recorre el camino de escritura declarado: si en medio hay un motor o un flujo, comprueba en
su registro o en su salida que corrió. Que el dato aparezca al final no prueba que pasara por
donde debía.

## 6. Lo declarado: el camino infeliz

Deriva la batería de `${CLAUDE_PLUGIN_ROOT}/apoyo/bateria.md` con su alcance de `/build-unit`
(«Alcance según quién la corre») y pásasela a `validate-runtime` junto a los criterios, sobre el
runtime que ya está vivo.

## 7. Si trae un motor o un flujo

Su prueba no es que una llamada salga bien: es que su evidencia declarada quede en
`evidence/<ID>/` con la salida real.

- Recalcula a mano un ejemplo resuelto antes de lanzar nada. Si no da lo que el fichero dice,
  la regla o el motor están mal: para aquí.
- Motor determinista: `evidence/<ID>/result.json` con `engine_assertions` —los tres literales
  observados y `same_value`—, escrito por la corrida de verificación que pasa la tabla por el
  motor y lee el almacén, con su orden en `produced_by`. Nunca a mano.
- Motor con modelo: su evaluación —conjunto, umbral, `passed/total`—, el punto de control leído
  del almacén, la alternativa disparada y el perímetro leído del agente en ejecución. Y si esta
  unidad cierra el bucle de evaluación, su `eval_loop`.
- Flujo: su sección de `bateria.md`, entera, en la unidad que lo trae.

## 8. Abre la evidencia y compruébala contra lo que afirma

Que un fichero exista y pese no prueba nada: una captura puede estar en blanco, ser del
fotograma siguiente o enseñar otro estado con muy buen aspecto.

- Primero, sin ojos: `shasum` sobre las capturas de `evidence/<ID>/`. Dos que dicen enseñar
  estados distintos con la misma huella son la misma imagen: uno no se capturó, y es un intento
  gastado.
- Después, abre cada artefacto que afirma algo —un estado, un valor, una lista vacía—. Si el
  estado tiene una marca propia, búscala.

Ábrelos tú, no el agente que los capturó, y afirma sobre la imagen ya tomada: quien captura no
es quien afirma.

## 9. Lo que salga

- Un criterio o algo declarado falla en vivo: arréglalo y vuelve a probar eso, con los tres
  intentos de `SKILL.md`.
- `validate-runtime` no puede correr —no arranca el emulador, no hay navegador, falta la
  orden—: bloquea la unidad. Un `BD == API` sin la pantalla no es una unidad terminada.
- Una integración de mentira tampoco es runtime. Si un criterio depende de algo de fuera y la
  prueba corre contra un modo local que lo imita, ese criterio no está probado: vale el entorno
  de pruebas del propio proveedor. Sin él, bloquéala, diciendo qué falta y a quién se pide.
- Un trabajo programado se prueba disparado por su programador, no llamando a su función.
- Lo que no se pudo comprobar por algo que no es de esta unidad —una vecina del recorrido que
  aún no existe—: una línea `pendiente:`, y sigue.
