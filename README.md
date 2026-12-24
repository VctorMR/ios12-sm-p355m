# Puerto de iOS 12.5.7 para Samsung SM-P355M

Este proyecto pretende portar el iOS 12.5.7 de iPad al Samsung SM-P355M con SoC MSM8916. El arranque se hace desde RAM, con lk2nd cargado en memoria, y el sistema iOS usa una microSD; la memoria interna no se escribe ni se modifica.

Base aceptada para arranque, rotación y Bluetooth: kernel `p355m-65` e imagen `ipad-sd-18`. El kernel `p355m-66b` añadió apagado y reinicio verificados; `p355m-67` añade Wi-Fi desde Ajustes y aún no se ha probado en la tablet.

El equipo funciona con XNU 18.7.0 y una interfaz de iPad de 768x1024. El estado siguiente distingue entre pruebas verificadas en tablet, resultados parciales y trabajo aún pendiente.

## Estado

| Elemento | Estado | Evidencia |
|---|---|---|
| Arranque desde RAM y iPad 768x1024 | Verificado | El kernel y la interfaz iPad llegaron a la pantalla de bloqueo y al inicio. |
| Arranque en 1, 2 y 4 CPU | Verificado | 1 CPU, 2 CPU y 4 CPU estuvieron en línea en ejecuciones separadas. |
| microSD y sistema iOS leído/escrito | Verificado | Las tarjetas `ipad-sd-10`, `11` y `12` se iniciaron y mantuvieron el sistema iOS; no usan la memoria interna. |
| 2048 | Verificado | Abrió y se pudo jugar en una prueba de 20 minutos. |
| Ajustes | Parcial | Abrió y varias páginas funcionaron; se cerró al entrar en la entrada Contactos. |
| Batería y pantalla apagada | Parcial | La batería y el cable se leen; el apagado y encendido de la pantalla funciona, pero quedan casos de desconexión por confirmar. |
| Safari | Verificado | La causa era un archivo lingüístico ausente; la protección de la caché evita el cierre y las páginas que antes cerraban Safari siguen abiertas. |
| Siri | No verificado | `siriactionsd` aborta en algunas ejecuciones; no hay una corrección probada completa en la tablet. |
| Temperatura crítica | No verificado | Solo se probó el límite que pasa a 1 CPU; la acción crítica a 85 C no se probó. |
| Apagado con batería vacía | No verificado | No existe una prueba que confirme el apagado automático por batería vacía. |
| CPU vuelve después de enfriarse | No verificado | No se confirmó la vuelta de la CPU secundaria después de enfriarse. |
| Red por USB | Verificado | Internet por PC con NCM y dirección obtenida por DHCP. |
| Wi-Fi fijado en la tarjeta | Verificado | El usuario confirmó navegación con la red USB desactivada; la red estaba fijada en la tarjeta y Ajustes no la controlaba. |
| Wi-Fi desde Ajustes | Preparado, no probado | El kernel 67 implementa selección, búsqueda y asociación; aún no se ha probado en la tablet. |
| Bluetooth encendido, búsqueda y emparejamiento | Verificado | Con el kernel 65 y la tarjeta 18 se verificaron encendido/apagado, búsqueda clásica y LE, emparejamiento y auriculares conectados. |
| Reconexión Bluetooth tras reiniciar | Verificado | Los auriculares se reconectaron con las claves guardadas sin emparejar de nuevo. |
| Sonido Bluetooth | No verificado | La conexión no usa la tubería Skywalk ausente; falta completar el anillo compartido y la ruta de audio. |
| Entrada por teclado Bluetooth | No verificado | El emparejamiento no crea `IOHIDResource`; no se confirmó escritura con teclado. |
| Radio | Parcial | Alimentación, firmware 1.5.1.2, calibración, respuestas HCI de Bluetooth y escaneo pasivo de 31 redes quedaron verificados. |
| Sonido y volumen | No verificados | Los botones de volumen se leen; no se confirmó reproducción ni volumen multimedia completo. |
| Vídeo | No verificado | No se confirmó reproducción de vídeo. |
| GPU | No probado | La implementación gráfica de Adreno no se realizó; queda al final. |
| iPadOS 13 | Solo estudio | Puede quedar como experimento posterior, no como sustituto del sistema actual. |

## Rendimiento medido

La comparación usa muestras distintas y no debe interpretarse como una prueba de velocidad aislada de todos los componentes.

| CPU | FPS mediano | FPS máximo | Evidencia |
|---|---:|---:|---|
| 1 | 9 | 13 | `stage38a`, 17 muestras |
| 2 | 14 | 30 | `stage38t`, 56 muestras |
| 4 | 17 | 36 | `stage41r`, 47 muestras |
| 4 | 16,8-22,0 | 42 | `stage44p` ejecución 1 a ejecución 2, con `ipad-sd-10` y `11`; uso similar |
| 4 | 39,0 ponderado | 59 | `stage45p` ejecución 2 con `ipad-sd-12`; mayoría en 2048, no comparable |

| Operación | Medición | Estado |
|---|---:|---|
| Copia del panel con `memcpy` | 3020 µs por MiB | Verificada |
| Copia con lectura anticipada | 944 µs por MiB | Verificada |
| Copia por fotograma después de las correcciones 61 | 1,1 ms | Verificada |
| Espera de tarjeta antes de `61a` | 2,46 millones de esperas en 320 s; 7700 por segundo | Verificada |
| Espera de tarjeta con `61a` | 0,42 millones en una ejecución de 6 minutos | Verificada |
| Escritura de tarjeta en `41q`, 4 CPU | 70 MiB, 5086 comandos, 275 s de escritura | Verificada |
| Escritura de tarjeta en `42s`, 4 CPU | 41 MiB, 2391 comandos, 127 s de escritura | Verificada |

## Índice

- [RESUMEN.md](RESUMEN.md): estado actual, arranque, límites y fallos conocidos.
- [PLAN.md](PLAN.md): siguiente orden de trabajo.
- [HISTORIAL.md](HISTORIAL.md): pruebas de 2026-12-23 y causas principales.
- [APRENDIZAJES.md](APRENDIZAJES.md): lecciones técnicas reutilizables.

Este repositorio contiene solo documentación: no hay archivos de Apple ni de Samsung, imágenes, registros ni código.
