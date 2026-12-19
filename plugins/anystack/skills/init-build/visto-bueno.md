# /init-build — el visto bueno (paso 5)

> Lo abre el paso 5 de `SKILL.md`, después del commit `init-build:`, y el paso 1 cuando ese
> commit ya existe y falta la respuesta. Los pasos que nombra son los de `SKILL.md`.

Si vienes del paso 1, mira antes si un «no» se cortó: `git status --porcelain blueprint/ obra/`
enseña cambios, o la última entrada de `DECISIONS.md` lleva `supersedes` y ningún commit
`init-build: … sustituye a …` la nombra. Entonces termina lo que le falte —lo que escribió la
rechazada, rehecho con el paso 4—, enséñaselo y commitéalo; después pregunta. En modo autónomo
(`decidir.md` §8) nadie pudo decir que no: no lo mires.

Enséñale a la persona, corto:

- **el producto**, en su lenguaje: qué es, para quién y qué resultado busca, y lo que queda
  fuera de la v1, de `PRODUCT.md`;
- **lo que hay**: cuántas unidades y de qué clase, las fundaciones, cuáles se construyen
  primero y qué cadenas las siguen, y qué pantallas esperan a `/design-ref`;
- **lo decidido en su nombre**: primero las irreversibles —framework, almacén, cadena de
  verificación—, cada una con qué se decidió, con qué apoyo, la alternativa descartada y su
  `trip_wire`; después las de `juicio:`; de las demás, un recuento; y lo que alguna cambió en
  `PRODUCT.md` desde que lo aprobó. Es la lista más importante del arranque: fija lo que
  heredan todas las unidades, y aquí ningún test puede desmentirla;
- qué no se pudo resolver y lo que hay que pedir fuera —una plataforma sin con qué
  verificarse, una orden que no se pudo averiguar, una cuenta—, con quién lo da y qué unidades
  lo esperan. Escrito también en «Lo que hay que pedir fuera» de `obra/stack-infra.md`: es lo
  que mira el paso 1 de `/build-unit` para no construir una unidad entera y descubrirlo al
  probarla;
- si el proyecto hay que crearlo desde cero.

Y pregunta, una vez: «¿se construye así?». En modo autónomo (`decidir.md` §8) no preguntes:
dilo, y sigue sin el commit de su sí —lo decidido queda sin ver, y `/build-loop` lo pone el
primero en su resumen—.

- Con su sí: en `PRODUCT.md`, `last_reviewed: <hoy>` y `approved_through:` con la última
  entrada de `DECISIONS.md`, y commit `init-build: aprobado por <quien>`. Lo que aprobó ya lo
  vio: `/build-loop` no lo enseña otra vez antes de subir (`estado.md` §5).
- Con un «no» a una: qué va en su lugar lo dice ella. Una entrada nueva, a su nombre, que
  sustituye a la rechazada —`supersedes`—, y lo que aquélla escribió —su `written_to`,
  `stack.md`, `stack-infra.md`, las órdenes que dependían de ella—, rehecho con el paso 4. No
  hay código que revertir: no se ha construido nada. Enséñale lo que cambió, commit
  `init-build: <DEC nueva> sustituye a <DEC rechazada>`, y después el de su sí.
- Si la sesión se cierra sin respuesta, no se pierde nada: al relanzar, el paso 1 trae aquí. Y
  si nadie contesta nunca, `/build-loop` las enseña antes de la primera subida —en modo
  autónomo, las primeras de su resumen—.
