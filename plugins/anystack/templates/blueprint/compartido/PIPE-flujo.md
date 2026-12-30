---
id: PIPE-<flujo>
uses: [DOM-<entidad>]     # lo que escribe; también el ENG-* cuyas reglas aplica, el INT-* del que lee o al que manda y el PIPE-* cuya etapa reutilice
redactado_por: "<PERSONA | /blueprint o /new-unit AAAA-MM-DD>"
---

# PIPE-<flujo> — `<NOMBRE>`

> El camino real por el que un dato llega al almacén: qué lo dispara, de dónde sale, en qué se
> transforma y dónde aterriza. Es dueño del **cómo y cuándo** se mueve el dato. No es suyo el
> esquema de lo que escribe (`DOM-*`), ni las reglas que aplica (`ENG-*`), ni quién puede leer
> el resultado (`comun/acceso.md`), ni el contrato del sistema del que lee (`INT-*`).
>
> Todo lo que escribe sale por un camino real —uno de los de `como_se_genera` de su `DOM-*`, que
> lo nombra en su `camino_de_escritura`—, y un flujo que no puede demostrar que corrió no ha corrido.
>
> Si lo que hace es mandar algo fuera, a una hora o por un evento, su destino es el registro de lo mandado, en su
> `DOM-*`; el `INT-*` al que manda va en `uses`; y no reintenta lo que no se sabe si salió. Lo que
> ya está fuera y lo que se intenta se guardan aparte. No se rellena: `soportado: false`, y por qué.

**Qué mueve y para qué:** `<…>` · **De dónde sale:** `<BR-n, o la línea de ORIGINAL.md>`

```yaml
disparo:
  clase: "<horario | evento | acción de usuario | API | manual | reproceso>"
  cuando: "<la expresión del horario, el evento o tema, o quién lo lanza>"
  lanzar_una_corrida: "<la orden real que lanza una ahora, para probarlo; con clase: horario, además cómo se hace que su programador dispare una ahora — la fija /init-build>"
origen: ["<la tabla, el flujo de eventos, el endpoint o el INT-* del que lee>"]
transformacion: ["<normalizar>", "<agregar>", "<aplicar ENG-<motor>>"]
destino: { almacen: "<clase de almacén>", recurso: "<tabla, colección o proyección>" }
garantias:
  orden: "<ninguno | por clave | global — y qué se rompe sin él>"
  entrega: "<al menos una vez | exactamente una vez | como mucho una vez: lo dudoso no se repite>"
  clave_de_idempotencia: "<campo o clave compuesta>"    # una restricción única real en su DOM-*
relleno:
  soportado: true
  procedimiento: "<la orden o los pasos para reprocesar un rango: con el disparo en pausa mientras corre, un recuento contra el origen al acabar, y el disparo de vuelta dentro de la frescura — o por qué no se soporta>"
  repetirlo_es_seguro: true
reintentos:
  politica: "<ninguna | lineal | exponencial>"
  maximo: <N>
  cola_muerta: "<dónde aterriza lo que agota los intentos>"
  como_provocar_un_fallo: "<cómo se fuerza en una prueba un fallo que se recupera y otro que agota los intentos: apuntar el destino a algo inalcanzable, cortar el trabajo a medias, una bandera solo de pruebas, pasada como argumento a una orden de `obra/stack.md`, nunca como variable delante. Nunca una dependencia real>"
frescura:
  maximo: "<la edad máxima del valor que una pantalla puede enseñar — un número>"
  retraso_tolerado: "<antes de avisar — un número>"
  se_mide_con: "<el campo de fecha o la métrica>"
volumen:
  perfil: "<registros por corrida y cómo crece>"
  tamano_de_lote: <N>
  concurrencia: <N>
  se_rompe_en: "<qué se rompe con diez veces más — con la orden que lo midió, o el literal «sin medir»>"
registro_de_corridas: "<el DOM-* donde queda cada corrida, con registros que entran y salen, duración y retraso>"
como_se_demuestra_que_corrio: "<el identificador de corrida o la consulta que enseña la última buena>"
```

| Etapa | Entra | Sale | Cómo falla |
|---|---|---|---|
| `<extraer>` | `<origen>` | `<lote crudo>` | `<…>` |
| `<transformar>` | `<lote crudo>` | `<registros>` | `<…>` |
| `<cargar>` | `<registros>` | `<destino>` | `<…>` |

- **Las correcciones:** `<un evento nunca se cambia: se corrige con otro · …>`

**Frescura por pantalla:**

| Dato | Edad máxima | Qué se ve si está pasado |
|---|---|---|
| `<VU-n>` | `<número>` | `<una marca · un tipo de error: ERR-<tipo>>` |

**Cuando falla:**

| Síntoma | Causa probable | Qué se hace | Cuándo se escala |
|---|---|---|---|
| `<la corrida falló>` | `<…>` | `<…>` | `<…>` |
| `<llega tarde>` | `<…>` | `<…>` | `<…>` |
| `<escribió a medias>` | `<…>` | `<reprocesar el rango>` | `<…>` |

## Cómo se prueba

| Qué se guarda en `evidence/<ID>/` | Qué demuestra |
|---|---|
| `logs/pipeline-run.txt` | Que corrió de verdad: disparo, corrida, registros que entran y salen, duración, salida |
| `logs/backfill.txt` | Que el relleno se ejecutó sobre un rango real y acabó limpio |
| `db/pipeline-output-check.txt` | Que el almacén tiene lo producido, con recuentos y valores de muestra, y el retraso medido con `se_mide_con`, dentro de `frescura.maximo` |
| `db/rebuild-check.txt` | Si escribe una proyección: que reconstruida de cero da los mismos valores que la corrida incremental |

## Antes de darlo por bueno

- El disparo tiene su expresión, no solo su clase, y la orden que lanza una corrida.
- Origen, transformación y destino nombrados; el destino existe en un `DOM-*` que nombra este
  flujo en su `camino_de_escritura`.
- Entrega, orden y clave de idempotencia cuadran con la política de reintentos, y la clave es
  una restricción única de ese `DOM-*`.
- Con una política de reintentos que no es `ninguna`, hay `como_provocar_un_fallo` y `maximo`
  es un número.
- La frescura tiene `maximo` y `retraso_tolerado` con número, y dice con qué se mide.
- `se_rompe_en` trae la orden que lo midió o dice «sin medir».
- `como_se_demuestra_que_corrio` es una consulta o una orden de verdad, y cada corrida queda
  registrada en algún sitio.
- El relleno y la tabla «Cuando falla» dicen qué se hace, no solo que se puede; un relleno que
  no se soporta dice por qué.
