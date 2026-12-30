---
id: EST-<obra>
uses: [AGT-<arnes>]       # también el DOM-* al que pertenece cada obra
redactado_por: "<PERSONA | /blueprint o /new-unit AAAA-MM-DD>"
---

# EST-<obra> — los ficheros de `<LO_QUE_PRODUCE_LA_FÁBRICA>`

> Solo existe si el producto es una fábrica: agentes que, encargo a encargo, dejan una obra en
> ficheros —un informe, un curso, una campaña, una aplicación—. Aquí, qué ficheros tiene **cada
> obra que produce**, no los de este repositorio.
>
> **No es `blueprint/`.** Esa carpeta es cómo se define este producto para construirlo; la
> estructura de sus obras es la suya, con los nombres del oficio de quien la usa. Solo se parecen
> si la fábrica también hace software.

**Una obra es:** `<UN_CURSO · UNA_CAMPAÑA · UN_EXPEDIENTE>` · **De dónde sale:** `<BR-n, o la línea de ORIGINAL.md>`

**Dónde vive:** `<carpeta por obra, almacén de objetos o repositorio>` · **Quién la ve:** `<PERM-n>`

## El árbol

```
<obra>/
  <lo-que-pide>.md          <lo que dijo la persona, tal cual>
  <comun>/                  <lo que vale para toda la obra: se lee en cada encargo>
  <piezas>/<pieza>.md       <un fichero por pieza>
  <entregas>/               <lo terminado>
  <revisiones>/             <lo que encontró quien revisa; lo escribe el código>
```

## Fichero a fichero

| ID | Fichero | Para qué | Lo escribe | Lo leen | Forma que comprueba el código | Quién lo revisa | Tope |
|---|---|---|---|---|---|---|---|
| `FI-1` | `<ruta>` | `<…>` | `<el principal, un agente de un BLQ-*, el código, o la persona, al subirlo>` | `<agentes>` | `<esquema, campos, citas>` | `<BLQ-…, o nadie, y por qué>` | `<caracteres, o tamaño y número>` |

- **Un fichero, un dueño**: solo lo escribe quien dice su fila. Si dos escriben en la misma carpeta,
  son dos filas. Si otro lo cambia, el código lo
  repone y lo sabe el principal.
- **Los de estado, de permisos y de aprobaciones los escribe solo el código.**
- **Lo que un agente no puede olvidar está en un fichero de aquí**, no en su conversación.

## Las reglas

- **Si dos ficheros no dicen lo mismo, manda:** `<el orden, de más a menos>`
- **Qué lee cada encargo:** lo común, su pieza y lo que ella nombra; no la obra entera.
- **Versiones:** `<git · copia por entrega · en el nombre, y cuál vale>`, y cómo se vuelve atrás.
- **Cuando uno crece**, tres manos distintas:
  - **Lo mide el código**, sin modelo, al escribirse y al acabar cada encargo: que tiene su fila, la forma de
    su molde y sitio en su tope, y que lo que nombra existe. A quien lo escribió se lo dice en el momento, con
    la regla; al principal, al llegar a tres cuartos del tope y al pasarlo.
  - **Lo ordena** `<quién, con su BLQ-* si es un agente>`, cuando lo manda el principal y con nadie
    escribiendo ahí. Cada trozo se queda, se mueve, se funde o sale con la prueba de que ya no vale; las
    palabras de la persona, enteras; y entre dos reglas que se contradicen no elige él.
  - **Lo valida otro que no lo ordenó**, de cero y sin escribir: que ninguna regla cambie de sentido y que
    quien la busque la encuentre. Después lo acepta el principal.
- **Borrar una obra:** `<qué se borra, qué se conserva y cuánto tiempo — su DOM-*>`

## Los moldes

De cada `FI-n` que escribe un agente, un molde vacío que viaja con la aplicación, en `<RUTA — la fija /init-build>`: así
todas las obras salen con la misma forma y el código puede comprobarla.

## Antes de darlo por bueno

- Cada fichero que un `BLQ-*` lee o escribe tiene aquí su fila, y cada fila la usa alguno.
- No hay ningún fichero de la obra sin su fila: el que falte dará un aviso falso.
- Cada fila dice un solo dueño, la forma que comprueba el código y su revisor, o por qué no lo tiene.
- Los nombres son los del oficio de quien la usa, no los de `blueprint/`.
- Está escrito qué manda cuando dos no coinciden, quién ordena uno que crece y quién lo valida.
- Con solo estos ficheros y el estado de `AGE-4`, un agente nuevo puede seguir la obra sin haber leído ninguna conversación.
