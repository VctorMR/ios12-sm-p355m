# Estado actual

## Versiones actuales

- Base aceptada: kernel `p355m-65` e imagen `ipad-sd-18`, con rotación y Bluetooth verificados en la tablet.
- Kernel `p355m-66b`: apagado verificado con cable desconectado.
- Kernel `p355m-67`: Wi-Fi desde Ajustes construido, aún no probado en la tablet.

## Qué incluye cada kernel, 27 a 67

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
| `p355m-46` | Añadió sobre `p355m-45` la red USB por NCM y el arranque inicial de Wi-Fi y Bluetooth. |
| `p355m-47` | Añadió sobre `p355m-46` el soporte DHCP de iOS en la interfaz USB. |
| `p355m-48` | Añadió sobre `p355m-47` el límite de ejecución compatible con la hora real, el final manual y las teclas táctiles. |
| `p355m-49` | Añadió sobre `p355m-48` la asociación Wi-Fi. |
| `p355m-50` | Añadió sobre `p355m-49` la lectura de la configuración Wi-Fi guardada en la tarjeta. |
| `p355m-51` | Añadió sobre `p355m-50` la lectura correcta de las particiones SMEM de la radio. |
| `p355m-52` | Añadió sobre `p355m-51` el seguimiento de calibración y la protección contra el ruido NECP. |
| `p355m-53` | Añadió sobre `p355m-52` la selección de `en5` para Wi-Fi cuando la red USB está desactivada. |
| `p355m-54` | Añadió diagnóstico Bluetooth y configuración de dirección; confirmó la carga desde la caché y la necesidad de corregir MobileGestalt. |
| `p355m-55` | Añadió sobre `p355m-54` la envoltura de claves del llavero usada por Bluetooth. |
| `p355m-56` | Añadió sobre `p355m-55` el registro de llamadas fallidas y conexiones de Bluetooth. |
| `p355m-57` | Añadió sobre `p355m-56` el transporte de control Bluetooth por socket de flujo. |
| `p355m-58` | Añadió sobre `p355m-57` respuestas de prueba y registro de la inicialización HCI. |
| `p355m-59` | Añadió sobre `p355m-58` el canal USB de control con pantalla, toque y log. |
| `p355m-60` | Añadió sobre `p355m-59` el soporte del comando HCI 0x0c5b y completó el arranque Bluetooth. |
| `p355m-61` | Añadió sobre `p355m-60` la negativa repetida de parámetros para comandos del proveedor; dejó Bluetooth encendido y con búsqueda funcional. |
| `p355m-62` | Añadió el soporte de rotación 93, pero conservó un argumento de arranque demasiado largo; quedó sustituido por el cambio de nombre usado en `p355m-63`. |
| `p355m-63` | Añadió sobre `p355m-62` la lectura y publicación de rotación con `p3r=1`; confirmó el lector del acelerómetro y reveló signos incorrectos. |
| `p355m-64` | Aplicó con 93d la corrección parcial de signos x/z; el signo era incorrecto y no se debe arrancar. |
| `p355m-65` | Aplicó sobre `p355m-63` el mapa correcto de los tres signos; la rotación quedó verificada en la tablet. |
| `p355m-66` | Añadió sobre `p355m-65` el apagado y menú de arranque; no se debe arrancar por un puntero truncado en `ml_io_map`. |
| `p355m-66b` | Corrigió sobre `p355m-66` la declaración de `ml_io_map`; el apagado quedó verificado con cable desconectado. |
| `p355m-67` | Añade sobre `p355m-66b` Wi-Fi desde Ajustes; construido y listo para probar, no probado todavía en la tablet. |

## Tarjetas, 15 a 18

| Tarjeta | Qué añadió | Resultado |
|---|---|---|
| `ipad-sd-15` | Correcciones de Bluetooth, Contactos, Siri y telephony de la tarjeta 14. | Contactos dejó de cerrar Ajustes; la fila Bluetooth seguía ausente. |
| `ipad-sd-16` | Claves Bluetooth por arranque y habilitación de la fila Bluetooth en MobileGestalt. | La página apareció y Bluetooth pudo encenderse; faltaba completar el arranque del transporte. |
| `ipad-sd-17` | Añadió sobre la tarjeta 16 el cambio que evita el crash de audio por la ausencia de Skywalk. | Auriculares emparejados y conectados; Bluetooth quedó estable. |
| `ipad-sd-18` | Añadió sobre la tarjeta 17 la corrección del apagado Bluetooth. | Encendido y apagado con el dedo desde Ajustes, y reconexión después de reiniciar, sin emparejar de nuevo. |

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

- **Ajustes/Contactos:** se cerró al entrar en la entrada Contactos en la ejecución con `p355m-44`; las correcciones 80a están preparadas para la tarjeta 15 y aún no se han probado.
- **Siri:** `siriactionsd` abortó varias veces; la corrección 80b está preparada para la tarjeta 15 y aún no se ha probado.
- **Temperatura:** con el límite bajado a 43 C para la prueba, la protección dejó una sola CPU (a 46-47 C). No se ha visto la vuelta de la CPU al enfriarse ni la acción crítica a 85 C.
- **Batería:** no se confirmó el apagado automático cuando la batería esté vacía.
- **Tarjeta y cable:** alguna lectura del cable USB es dudosa; desde `p355m-41` se repite antes de mostrar "desconectado". La causa no se conoce.
- **Bluetooth:** con las tarjetas 16-18 se verificaron encendido/apagado, búsqueda clásica y LE, emparejamiento y auriculares conectados. La reconexión con claves guardadas quedó verificada después de reiniciar sin emparejar de nuevo. Faltan sonido y entrada desde teclado. No hay Skywalk; el canal de audio compartido y el controlador de teclado siguen pendientes.
