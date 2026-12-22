---
paths:
  - "**/test/**"
  - "**/tests/**"
  - "**/__tests__/**"
  - "**/integration_test/**"
  - "**/e2e/**"
  - "**/*.test.*"
  - "**/*.spec.*"
---

# Trampas al escribir o leer tests

- **El test que no puede fallar.** síntoma: verde con la aserción detrás de un `if`, de un
  `return` previo o de un `try` que se traga el fallo · comprobación: rompe a propósito lo que
  afirma y míralo en rojo una vez · regla: un test que nunca has visto fallar no prueba nada.
- **El test que caduca.** síntoma: pasa hoy y falla dentro de un mes sin que nadie toque nada ·
  comprobación: busca una fecha escrita a mano al lado de la hora de verdad · regla: lo que siembra
  un test y aquello con lo que el código lo compara salen del mismo reloj, y lo fija el test.
- **El test que lee `evidence/`.** síntoma: verde hasta que a esa unidad se le retira la prueba, y
  entonces cae · comprobación: busca `evidence/` o `history/` en los tests · regla: esa carpeta se
  mueve; lo que un test compara vive con los tests.
- **El superusuario.** síntoma: los permisos —`PERM-*`, políticas por fila, grants— pasan en
  local y fallan desplegados · comprobación: con qué rol conectan el test y el trabajo · regla:
  lo que prueba un permiso corre con el rol acotado que el producto declara, nunca con el dueño
  del almacén, que se salta las políticas.
