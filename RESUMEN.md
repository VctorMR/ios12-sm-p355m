# Estado actual

## Versiones actuales

- Kernel actual: `p355m-45`, aceptado por el propietario como base.
- Imagen de tarjeta actual: `ipad-sd-12`, escrita, verificada y aceptada por el propietario como base.
- `p355m-45` = `p355m-44` + el profiler opcional del kernel de la tarea 65; el profiler está desactivado por defecto.
- `ipad-sd-11` añadió a la 10 cinco cambios de reparto y prioridad del dibujo entre CPU.
- `ipad-sd-12` añade sobre la 11 los bucles de dibujo NEON de la tarea 65 y quita una sombra de pantalla completa en la pantalla de inicio; no se hizo una comparación fija entre las imágenes 11 y 12.

## Qué incluye cada kernel, 27 a 44

| Kernel | Qué añadió |
|---|---|
| `p355m-27` | Conservó la corrección de congelamiento inicial y desactivó por defecto los volcados periódicos de puertos y tareas. |
| `p355m-28` | Incluyó las correcciones de fluidez `30a`, `30b` y `30c` sobre `p355m-27`. |
| `p355m-29` | Añadió las correcciones de fluidez a la base usada para el arranque con botones. |
| `p355m-30` | Añadió lectura y control limitado de los botones, desactivó el reposo real y añadió la vuelta segura a lk2nd. |
| `p355m-31` | Añadió el informe de reloj y fusa, sin subir voltajes ni cambiar frecuencias. |
| `p355m-32` | Añadió las correcciones de múltiples CPU y el watchdog para pruebas de arranque de dos núcleos. |
| `p355m-33` | Incluyó diagnóstico adicional de arrastre y touch. |
| `p355m-34` | Añadió apagado real de la pantalla mediante `21c` sobre la base previa. |
| `p355m-35` | Incluyó la corrección de batería/PMIC y sincronización antes del límite de tiempo. |
| `p355m-36` | Añadió `55-aks`, un cambio en el servicio de claves que usa Ajustes para el código de bloqueo. |
| `p355m-37` | Activó batería por defecto y añadió el informe de reloj por defecto. |
| `p355m-38` | Añadió la corrección de `rtclock_usec_divisor` y eliminó la muerte de `logd` detectada en pruebas. |
| `p355m-39` | Cambió el despertar táctil: toque no enciende la pantalla; Home/encendido conserva una vía de salida. |
| `p355m-40` | Activó por defecto la protección térmica que aparca CPU secundaria por calor. |
| `p355m-41` | Añadió reintentos y estabilización de la lectura USB para la batería. |
| `p355m-42` | `60a`: retiene los cambios de archivos en los últimos 25 s para que el guardado final termine; `60b`: registro del diario; `60c`: diario HFS de 640 KB; `61a`: menos esperas activas a la tarjeta. |
| `p355m-43` | Añadió las optimizaciones de pantalla `61b` a `61f`: región cambiada, copia rápida, tick de 60 Hz y diagnósticos. |
| `p355m-44` | Añadió el profiler `64a` de muestras de backboardd y SpringBoard. |
| `p355m-45` | Añade el profiler del kernel de tarea 65 sobre `p355m-44`; permanece desactivado por defecto. |

## Cómo se hace una ejecución

1. Se arranca por RAM con lk2nd; no se escribe la memoria interna.
2. Se conserva la tarjeta actual salvo una decisión explícita de escribir una imagen nueva.
3. Se usa una sola prueba y un solo cambio nuevo por arranque.
4. Se registra el resultado con fotografías y el log; se separa lo comprobado, lo inferido y lo no probado.
5. Si falla, se corrige antes de seguir al siguiente cambio.

## Seguridad y límites

- `op2_maxboot` puede ser de 60 a 1200 segundos; se usa 1200 segundos para una ejecución larga.
- 1, 2 y 4 CPU están permitidas en las imágenes de arranque; las pruebas actuales usan 4.
- Con 2 o 4 CPU la protección térmica está siempre activa: 75 C deja una sola CPU y 85 C guarda y reinicia.
- No se suben voltajes ni se cambia el reloj sin autorización específica.
- No se activa `op2_gpu` sin autorización específica.
- No se leen ni escriben particiones internas, firmware ni datos privados.
- No se publica, carga ni añade al repositorio ningún archivo de Apple o Samsung.

## Fallos conocidos

- **Ajustes:** se cerró al entrar en la entrada Contactos en la ejecución con `p355m-44`.
- **Siri:** `siriactionsd` abortó varias veces; no existe una solución probada completa.
- **Temperatura:** con el límite bajado a 43 C para la prueba, la protección dejó una sola CPU (a 46-47 C). No se ha visto la vuelta de la CPU al enfriarse ni la acción crítica a 85 C.
- **Batería:** no se confirmó el apagado automático cuando la batería esté vacía.
- **Tarjeta y cable:** alguna lectura del cable USB es dudosa; desde `p355m-41` se repite antes de mostrar "desconectado". La causa no se conoce.
