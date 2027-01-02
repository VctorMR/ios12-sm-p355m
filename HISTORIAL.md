# Historial de pruebas del 2026-12-23

## Línea temporal

| Hora | Etapa | Resultado | Aprendizaje |
|---|---|---|---|
| 00:02 | Primera escritura del sistema iOS en la tarjeta | Verificado: montaje de escritura y creación del journal; no llegó a launchd. | La tarjeta recibe escritura, pero el arranque inicial puede ser lento y ocupar tiempo. |
| 00:07 | stage6b, 1 CPU | Verificado: launchd y SpringBoard llegaron vivos; no presentó panel. | Apple userland puede arrancar antes de la salida gráfica. |
| 00:13-00:23 | stage6c | Verificado: llegaron frames vacíos y SpringBoard reinició 16 veces. | SpringBoard fallaba al convertir una superficie; era distinto de un problema de modem. |
| 08:44-08:55 | stage6c, segunda ejecución | Verificado: SpringBoard quedó vivo toda la ejecución; no presentó panel. | La corrección de wallpaper funcionó, pero la tarjeta siguió siendo el principal cuello de botella. |
| 09:21-09:31 | stage8b | Verificado: home screen, toque y desbloqueo por botón. | El táctil BT532 y el botón principal quedaron operativos. |
| 09:38-09:58 | stage8c | Verificado: apps, Ajustes y notificaciones parciales; sin arranque estable completo. | El sistema iOS iPhone tenía muchos límites de interfaz y activos incorrectos. |
| 10:20-10:40 | stage9b | Verificado: tarjeta a 50 MHz y arranque iPad parcial; se encontró una corrupción por memoria física. | La corrección debía aplicarse al caller después de vaciar la cola. |
| 11:40-12:03 | stage16a | Verificado: Apple logo sin llegar al inicio; congelamiento inicial. | El bucle de caché podía consumir el tiempo previsto sin llegar a WFI. |
| 13:35-13:37 | stage22t | Verificado: pasó el punto de congelamiento y llegó a SpringBoard. | `p355m-26` eliminó el congelamiento inicial observado. |
| 14:33-14:53 | stage22a run 1 | Verificado: iPad llegó a pantalla de bloqueo y completó 20 minutos; Ajustes no abrió. | El arranque inicial tardó por trabajo de primer inicio y persistencia de la tarjeta. |
| 14:54-15:14 | stage22a run 2 | Verificado: pantalla de bloqueo en 3 minutos 20 segundos sin reparar tarjeta. | Conservar la tarjeta evita repetir trabajo de primer inicio. |
| 15:15-15:35 | stage39a run 1 | Verificado: Ajustes abrió dos veces; se encontró un diccionario con un valor nulo. | La entrada de ajustes fallaba por un icono Wallet ausente en caché. |
| 15:46-16:06 | stage39a run 2 | Verificado: Ajustes y iconos corrigieron parcialmente; hubo panic en diagnósticos después de casi 20 minutos. | Los volcados periódicos causaban el panic y debían desactivarse por defecto. |
| 16:27-16:38 | stage28t | Verificado: bloqueo manual produjo panic `Wake reason is empty`. | No bloquear la pantalla hasta la corrección de suspensión. |
| 17:29-17:49 | stage30k run 1 | Verificado: iconos reales, power lock/unlock, 20 minutos y 2048 fallaba al iniciar. | El juego tenía una estructura del objeto base incorrecta. |
| 17:54-18:00 | stage30b | Verificado: batería no llegaba al usuario ni al log. | El driver de batería no coincidía con MSM8916. |
| 18:06 | stage32a | Verificado: watchdog armado a 23 segundos pasó 120 segundos sin falso reinicio. | El watchdog estaba preparado, pero aún no se probó su acción al congelar. |
| 18:09-18:29 | stage33d | Verificado: 2048 abrió y se jugó; se completaron 20 minutos. | El arrastre seguía cancelado por el watchdog de toque. |
| 18:32-18:35 | stage32b/c | Verificado: CPU 1 entró en línea; iOS arrancó con 2 CPU y completó 120 segundos. | La iniciación de SMP y las IPIs funcionan; `logd` sigue bajo observación. |
| 18:37-18:43 | stage35b | Verificado: batería 88 %, 4171 mV, -114 mA y pantalla retroiluminada. | La corrección de batería funcionó; `logd` murió de nuevo. |
| 19:04-19:24 | stage37h | Verificado: 20 minutos, batería y temperatura; el apagado de pantalla respondió a power/Home. | La regla táctil de despertar estaba mal y hacía volver una imagen oscura. |
| 19:29-19:35 | stage38a | Verificado: 1 CPU, 6 minutos, sin muerte de `logd` ni otros abortos. | La corrección de reloj de microsegundos eliminó las muertes observadas. |
| 19:36-19:41 | stage38s | Verificado: 2 CPU, 5 minutos, sin abortos; FPS mediano 13 y máximo 21. | Dos CPU dan una mejora visible, pero las muestras son pocas. |
| 19:43-20:03 | stage38t | Verificado: 20 minutos con 2 CPU, 14/30 FPS, batería descendiendo lentamente. | La batería y el límite largo son más estables con 2 CPU. |
| 20:10-20:15 | stage41h | Verificado: protección térmica aparcó la CPU 1 a 46-47 C, con el límite bajado a 43 C para la prueba. | La acción automática de 1 CPU funciona; el límite crítico no se probó. |
| 20:18-20:23 | stage41q | Verificado: 4 CPU en línea y mejora de FPS; escritura incompleta al vencimiento. | La cola HFS/Journal era el principal coste de escritura. |
| 20:26-20:47 | stage41r | Verificado: 20 minutos, 4 CPU, 57-58 C, mediana 17 FPS y máximo 36. | El nuevo límite de 4 CPU fue estable en esa ejecución. |
| 20:50-20:57 | stage42s | Verificado: menos escritura y menos espera de tarjeta; búfer HFS de 655360 bytes confirmado. | La sincronización y el búfer mayor redujeron el coste de tarjeta. |
| 21:13-21:19 | stage43c | Verificado: Safari confirmó arreglo y copia de panel más rápida. | Part copy y lectura anticipada redujeron mucho el coste de copia. |
| 21:22-21:29 | stage43s | Verificado: no hubo abortos y la copia bajó a 1,1 ms por frame. | El dibujo de iOS quedó como principal parte de cada frame. |
| 21:41-21:48 | stage44p | Verificado: profiler recogió costes de backboardd y 59 % de trabajo de helpers. | Ajustes cerró al abrir Contactos y Siri siguió abortando. |
| 22:03-22:09 | stage44p ejecución 2 | Verificado con `ipad-sd-11`: 16,8 a 22,0 FPS ponderados con uso similar; 59,6 a 45,5 ms por frame y 2274 a 3138 frames. | El reparto entre CPU mostró una mejora medible de fluidez en una ejecución de comparación. |
| 22:22-22:28 | stage45p ejecución 1 | Verificado con `ipad-sd-12`: arrancó, llegó a bloqueo y no tuvo abortos; 17 frames y ninguna interacción. | No hay datos de velocidad ni prueba útil de NEON; no tocar en ejecución anuló la medición. |
| 22:42-22:49 | stage45p ejecución 2 | Verificado con `ipad-sd-12`: sin abortos, 2066 frames, 135 líneas táctiles y FPS ponderado 39,0 frente a 21,2 (los 22,0 de la fila anterior salen de otra forma de ponderar). | Casi toda la ejecución fue en 2048, que redibujaba poco: la ganancia de la tarjeta 12 no quedó demostrada por los números. |
| 23 de diciembre, 23:20-23:39 | stage48u | Verificado: internet por USB desde el PC con NCM y dirección DHCP; se terminó manualmente. | Se confirmó el enlace y también el cierre manual con las teclas táctiles junto a Home. |
| 23 y 24 de diciembre, 23:58-00:08 | stage51w5 | Verificado: radio encendida, firmware 1.5.1.2, calibración pendiente y cierre limpio. | La lectura de particiones SMEM quedó corregida. |
| 24 de diciembre, 00:13-00:22 | stage52w5 | Verificado: calibración terminada, respuestas HCI de Bluetooth y escaneo pasivo de 31 redes. | La radio quedó operativa; no se confirmó emparejamiento ni página Bluetooth. |
| 24 de diciembre, 00:35-00:48 | stage53x6, tarjeta 14 | Verificado por el usuario: navegación por Wi-Fi con la red USB desactivada; el router muestra la tablet. Registro: 14.841 paquetes recibidos y 11.137 enviados, 0 perdidos, 59 °C, 0 fallos. Final manual correcto. La página de Bluetooth no aparece en Ajustes. | El interruptor de Ajustes no controla esta red y la red queda fija en la tarjeta. |
| 24 de diciembre | Tarjetas 15-18 y kernels 54-65 | Verificado: se habilitó la página y el enlace Bluetooth, se completó el emparejamiento y se corrigieron las señales de rotación. | El transporte encontró errores 0x0c5b y en comandos del proveedor; al conectar audio apareció la ausencia de Skywalk. |
| 24 de diciembre | kernel 65 y tarjeta 18 | Verificado: auriculares conectados, rotación correcta y reconexión después de reiniciar sin emparejar de nuevo. | Sonido e entrada por teclado siguen sin completar; faltan correcciones separadas. |
| 24 de diciembre | v100 y kernel 66b | Verificado: menú de arranque, tecla de apagado y apagado con cable desconectado. | El arranque desde la tarjeta y la selección Android no están probados; un arranque Android normal puede retirar lk2nd. |
| 24 de diciembre, 04:24 | Tarjeta de 16 GB, imagen 19 | Verificado: los 1175 bloques quedaron escritos; la partición iOS tiene 90 aplicaciones y la partición de arranque contiene el menú y el kernel 67. | El arranque sin PC quedó confirmado por la primera ejecución del usuario. |
| 24 de diciembre, 05:09 | Kernel 72 | Verificado: el arrastre por USB volvió a funcionar después de corregir el punto y coma del ensamblador. | En el ensamblador de Apple para arm64, `;` empieza un comentario: se perdía la lectura del reloj. |
| 24 de diciembre, 05:32-05:44 | Ajustes y kernels 75 | Verificado: la lista Wi-Fi, el olvido y la unión funcionan; una contraseña incorrecta muestra el aviso. | La espera de 300 s era `IONetworkStack`; fijar el límite corto abrió Ajustes sin esperar. |
| 24 de diciembre, 06:17-06:26 | Kernels 75 con `wfi=1` | Verificado: inactividad 82-94 % con pantalla encendida y 97-99 % apagada; temperatura descendió de 58 a 41-46 grados. | La espera WFI estaba desactivada desde la corrección temprana y se había dejado de usar. |
| 24 de diciembre, 07:06-07:17 | Imagen 21, kernel 75 | Verificado: los 1175 bloques se escribieron sin diferencias; mediaserverd siguió vivo y varias aplicaciones dejaron de cerrar. | Música, Libros y FaceTime usan ahora el servicio multimedia y la base creada; TV quedó con página vacía. |
| 24 de diciembre, 07:31 | Kernel 76 | Verificado: iOS se une por sí mismo a la red conocida después de corregir los límites RSSI. | Sin respuesta a los límites de señal, el umbral quedaba en 0 y `wifid` descartaba la red. |
| 24 de diciembre, 07:41 | Kernel 77 e imagen 23 | Verificado en el host: el decodificador H.264 usa el número de uso de IOSurface. | La reproducción se comprobó después en la tablet. |
| 24 de diciembre, 08:07 | Kernel 77, tarjeta 23 | Verificado: primer vídeo H.264 en la tablet, con imagen, colores y movimiento correctos. | En ese primer arranque el Wi-Fi fue muy lento hasta apagar y encender Bluetooth; no se repitió en los siguientes y la causa sigue abierta. |
| 24 de diciembre, 08:41 | Kernel 79 | Verificado por el usuario: sonido Bluetooth, YouTube a 360p y funda con imán. | La primera versión de la funda (kernel 78) no encendía al abrir: consultaba un estado que no cambia cuando iOS apaga la pantalla. |
| 24 de diciembre, 09:35 | Kernel 82 | Verificado con micrófono y por el usuario: altavoz de la tablet y botones de volumen. Vídeo a 26-32 imágenes por segundo. | Un argumento de diagnóstico dejó la fecha en noviembre y rompía las páginas https; se quitó. |
| 24 de diciembre, 09:51 | Kernels de prueba 127, 129 y 131 | Verificado: la cámara frontal responde y entrega fotos de 800x600 sin errores. | La primera foto salió oscura: solo cabía una imagen en el tiempo límite. Con 10 imágenes la exposición se ajusta. |
| 24 de diciembre, 08:54 | Kernel 80 | Verificado: los botones de volumen muestran y cambian el nivel sin bloquear la interfaz. | Estaban desactivados desde que faltaba `mediaserverd`. La prueba se hizo enviando la tecla por USB. |
| 24 de diciembre, 10:18 | Kernel 84 | Verificado con capturas: al encender ya no se ven imágenes antiguas; el panel se pinta de negro al apagarse. | La luz se enciende 1,2 s antes de que iOS dibuje. El primer límite de seguridad (1 s) saltaba antes de tiempo; quedó en 4 s. |
| 24 de diciembre, 10:33-10:48 | Caché 136 | Medido: la portada de YouTube parada pasa de 18 a 6,5 s de procesador por minuto. | Una sola capa animada provocaba 57 recorridos por segundo de 1254 capas sin dibujar nada; ahora se espera 50 ms tras un recorrido vacío. |
| 24 de diciembre, 10:40-10:50 | Kernels 140 y 142 | Verificado: la app Cámara muestra primero barras de prueba y después la cámara real, 1518 imágenes seguidas sin cortes. | Dos caídas del servicio multimedia: una lista que debía ser modificable y unos datos que iOS lee de la propia imagen sin comprobar si existen. |
| 24 de diciembre, 11:06-11:15 | Caché 144 y kernel 145 | Verificado: foto tomada y guardada en Fotos. El kernel 145 quedó en la tarjeta. | iOS devolvía un error si no había compresor JPEG por hardware, sin probar el suyo por software. Se cambió una instrucción. |
| 24 de diciembre, 11:29-11:54 | Kernels 146, 149 y 150 | Verificado: cámara trasera en vivo a 15 imágenes por segundo, cambio entre cámaras y foto guardada. El encendido de la cámara baja de 2,8 a 0,22 s. | Media imagen salía constante: un registro del sensor no correspondía a la velocidad del enlace. Además cada línea se rellena hasta un múltiplo de 8 bytes. |
| 24 de diciembre, 12:01-12:10 | Kernel 147put | Verificado: vídeo de 10 s grabado con la cámara trasera y reproducido en Fotos, 149 imágenes sin errores y 9 saltadas. | iOS pedía 1920x1080, el tamaño del iPad que imita la tablet, y el codificador lo rechazaba. Se corrigieron las medidas en el archivo de ajustes de cámara. |
| 24 de diciembre, 14:47-15:10 | Kernel 155 | Verificado: cuatro núcleos a 998, 1094 y 1190 MHz, 12 minutos de aplicaciones sin cierres a 1190 MHz, 59 C como máximo. | Se siguieron los voltajes grabados en el chip y el orden del controlador de fábrica. |
| 24 de diciembre, 15:20-15:38 | Kernel 158 | Verificado: vídeo con sonido grabado y reproducido, comprobado con un tono. | Una resta de tiempos sin signo pedía cantidades enormes de silencio y llenaba la memoria. |
| 24 de diciembre, 15:41-15:43 | Kernel 153gpu | Verificado: la GPU enciende, se identifica y acepta el microcódigo. La primera ejecución de órdenes terminó, pero el controlador la dio por fallida. | Cada paso se comprueba antes de leer un registro que podría bloquear el bus. |
| 24 de diciembre, 15:48-15:59 | Kernel 159 | Verificado con toques simulados: S Pen como dedo y como lápiz con presión. | iOS distingue el lápiz por un único valor del evento. |
| 24 de diciembre, 16:33-16:38 | Kernel 162gpu | Verificado: primeros dibujos de la GPU, sin píxeles erróneos, y una escritura fuera de su zona queda bloqueada. | Un punto y coma en una línea de ensamblador anulaba la lectura del reloj; por eso la primera prueba parecía fallida. |
| 24 de diciembre, 16:49-17:10 | Kernels 161 y 165 | Verificado: instalar, actualizar y borrar una aplicación externa; enfoque automático de la cámara trasera. | Se usa el instalador propio de iOS. |
| 24 de diciembre, 17:12-17:15 | Kernel 164gpu | Verificado: GPU a 200, 310 y 400 MHz, 220 megapíxeles por segundo al copiar. | El límite es la memoria: 310 MHz rinde igual que 400. |
| 24 de diciembre, 20:08-20:22 | Kernel 167 | Verificado: «Pantalla» muestra un escritorio simulado a 20 imágenes por segundo; el cable responde en 2-3 ms y el Wi-Fi en 60-230 ms. | El controlador USB no creaba una interfaz de red para iOS. |

## Causas principales y correcciones

- **Congelamiento inicial:** un bucle de caché y acarreo de 32 bits dentro de un registro de 64 bits bloqueaba el arranque. Fue corregido por `p355m-26`, que evita ese camino y desactiva WFI por defecto. Verificado en tablet y QEMU.
- **Panic por suspensión:** el apagado real no estaba desactivado y un `Wake reason` vacío producía un panic. Fue corregido por el código de botones y suspensión de `p355m-30k`. Verificado en tablet.
- **Panic por diagnósticos:** seguía un puntero liberado al escribir el estado de puertos/tareas. `p355m-27` desactivó esos volcados por defecto. Verificado en tablet.
- **Ajustes:** Wallet era nulo porque el icono de escala 1 no estaba en la caché. `ipad-sd-4` corrigió el diccionario y `stage39a run 2` confirmó que Ajustes volvió a abrir.
- **Safari:** faltaba `AppleM2ScalerCSCDriver` y WebCore no comprobaba el resultado nulo. `ipad-sd-10` cambió una instrucción en la caché compartida; el arreglo quedó confirmado en tablet.
- **Muerte de logd:** `rtclock_usec_divisor` se redondeaba mal y hacía llegar 256 eventos a un sitio que no esperaba más. `56-usec.patch` corrigió el divisor. `p355m-38` quedó confirmado en tablet con 1, 2 y 4 CPU.
- **Arrastre de iconos:** el proceso del arrastre lo cancelaba si el primer toque tardaba más de 2 s. `ipad-sd-9` subió ese límite a 20 s y el usuario confirmó que los iconos se mueven. La animación de temblor se quitó a propósito.
- **Escritura excesiva:** el búfer HFS era 128 KB aunque el cálculo esperado era 640 KB. `p355m-42` corrigió el tamaño y confirmó menos comandos y esperas.
- **Dibujo lento:** las copias completas esperaban reglas y usaban una sola vía de memoria. `p355m-43` añadió región cambiada, prefetch, ticks exactos y dos CPU en copias grandes; las mediciones quedaron verificadas.
- **Reparto de trabajo:** `ipad-sd-11` pasó de 16,8 a 22,0 FPS ponderados con uso similar. La tarjeta `ipad-sd-12` llegó a 39 FPS en una ejecución dominada por 2048, pero la ganancia no se puede atribuir a la tarjeta por falta de una comparación fija. El Centro de Control no fue medido y el propietario considera mejor el rendimiento.

## Del 25 de diciembre de 2026 al 2 de enero de 2027

- **GPU:** iOS dibuja con la Adreno 306 mediante OpenGL ES.
- **Memoria interna:** iOS, sus datos, el arranque y la copia para reinstalar viven en el chip. Ya no hace falta la microSD.
- **Chip de vídeo:** el vídeo H.264 se decodifica por hardware.
- **Fondos de pantalla rotos:** las imágenes de 2524x2524 no cabían en el tope de 16 MB por objeto de la GPU, y el oscurecido usaba Metal.
- **Aplicaciones que no abrían con muchas abiertas:** la memoria de la GPU (224 MB) se llenaba. Ahora se cierra la aplicación dormida que lleva más tiempo sin usarse.
- **Vídeo lento en el navegador:** Yozora rehacía unas 80 piezas de la página 6 veces por segundo, casi todas iguales. Ahora se reutilizan.
- **iOS con menos memoria de la debida:** al acortar la línea de arranque se quitó la opción de memoria. El kernel la tenía entre sus valores, pero quien reparte la memoria es el cargador y no los ve. iOS pasó de 1790 a 1280 MB durante un día. Ahora el cargador entiende `p3def=4`.
- **Memoria sin comprimir:** en un iPad, el árbol de dispositivos pide el compresor; el nuestro no lo hacía. Las páginas de las aplicaciones se quedaban fijas en la RAM, 564 MB con solo el navegador abierto.
- **Cierre al guardar una imagen en el navegador:** a Yozora le faltaban los textos que explican por qué pide acceso a Fotos, cámara y micrófono.
- **Cierre de `bluetoothd` tras reinstalar:** al acabar el asistente inicial, el programa de Apple avisa a un objeto ya borrado. Ahora lo conserva.
- **Idiomas del teclado:** solo inglés y español. Ahorra unos 520 MB.
- **Pantalla azul al arrancar:** era el fondo de diagnóstico de nuestro cargador.
