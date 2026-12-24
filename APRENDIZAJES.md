# Aprendizajes técnicos

## Reloj redondeado y logd

`rtclock_usec_divisor` redondeaba 19,2 a 19. El resultado adelantaba los microsegundos hasta un 1 % y podía entregar 256 eventos a una ruta que esperaba menos. Corregir la división eliminó las muertes de `logd` observadas en tablet. Verificado.

## Búfer de journal y sysctlbyname

El búfer HFS era 128 KiB cuando la fórmula debía usar 640 KiB con 1,25 GiB de RAM. El port llamaba al nombre del kernel como si fuera `kernel_sysctlbyname`, por lo que la memoria quedaba en cero. Corregir el registro produjo menos commits y menos esperas. Verificado en tablet.

## Espera de tarjeta

Esperar 100 µs repetidamente produjo 7700 wake-ups por segundo y millones de esperas. Cambiar a pasos de 1 ms después de 4 ms redujo las esperas y las escrituras. Verificado.

## Copia de la pantalla

Una copia completa de panel puede ser más lenta que copiar solo el rectángulo cambiado. Al validar rectángulos inválidos y renovar periódicamente toda la pantalla se evita mantener píxeles viejos. La lectura anticipada y NEON redujeron la copia desde 3020 hasta 944 µs por MiB en la prueba. Verificado parcialmente: el resultado NEON final requiere pruebas de imagen.

## Imagen 11 y optimización 12

La imagen 11 confirmó el beneficio del reparto entre CPU con mediciones de uso similar: 16,8 a 22,0 FPS. La imagen 12 añadió bucles NEON y quitó una sombra que cubría toda la pantalla de inicio (el profiler del kernel es de `p355m-45`, no de la imagen), pero su ejecución ponderada tuvo 39 FPS por estar casi toda en 2048. Las ventanas grandes siguen cerca de 18-22 FPS; no hay ganancia probada para 12 respecto de 11 ni medición del Centro de Control.

## Copia parcial y arrastre

No todas las superficies se pueden tratar como una copia parcial segura. QuartzCore entrega cajas válidas, pero capas nuevas, superficies distintas o una comparación insegura requieren copia completa. Los diagnósticos de arrastre muestran que limitar la primera toma de dedo a solo 2 segundos es insuficiente en esta tablet. Verificado en log.

## Drag y límite de tiempo

El proceso `druid` cancelaba el arrastre si el primer toque tardaba más de 2 segundos. Con el límite en 20 segundos (y 8,6 para soltar), los iconos se mueven. Confirmado en tablet por el usuario.

## Safari y el escalador ausente

Safari puede cerrar WebCore cuando una navegación requiere hacer una captura y no existe `AppleM2ScalerCSCDriver`. WebCore no comprobaba el acelerador nulo. La corrección mínima debe evitar llamar al escalador ausente, no crear un servicio falso. Confirmado en una ejecución real de Safari.

## Red por USB y Wi-Fi

La conexión USB por NCM y DHCP funciona desde el PC. El cierre manual puede hacerse manteniendo las teclas táctiles junto a Home hasta que termine la sincronización. La red Wi-Fi quedó fijada en la imagen de tarjeta y no depende del interruptor de Ajustes. Confirmado el 24 de diciembre con la red USB desactivada.

## Cierre de Safari por CoreNLP

La falta de `RequiredAssets_root.bundle` hacía que CoreNLP llamara a un modelo ausente. La protección guardada en la caché impide esas llamadas nulas; el usuario confirmó que las páginas que antes cerraban Safari ahora permanecen abiertas.

## Watchdog

El watchdog se armó a 23 segundos y pasó una ejecución de 120 segundos sin falso reinicio. Eso verifica el arma y el ticking, no que un congelamiento real obligue a reiniciar. Falta la prueba deliberada del reinicio.

## Temperatura

Bajar el límite a 43 C permitió ver actuar la protección sin calentar la tablet: dejó una sola CPU a 46-47 C e iOS siguió funcionando. Con los límites normales (75 y 85 C) no ha hecho falta: el máximo medido es 58 C. La acción crítica a 85 C no se ha probado.

## Bluetooth

El arranque Bluetooth pasó por varias barreras verificables: el entorno del proceso, la caché de launchd, las claves del llavero, el transporte de flujo y la tabla HCI. El chip rechazó el comando 0x0c5b porque no aparecía en sus capacidades; la respuesta y la capacidad debían corregirse antes de continuar. Los comandos del proveedor necesitaron una negativa formada por el primer parámetro y ceros. Con esas correcciones, el enlace quedó encendido y la búsqueda clásica y LE quedaron verificadas.

Al conectar auriculares, `bluetoothd` encontró que XNU no ofrece Skywalk. El proveedor se resolvió con una corrección que evita el nexus; la conexión persistió y se confirmó en reinicio con las claves guardadas. La entrada queda bloqueada por la ausencia de `IOHIDResource` y el sonido por la ruta de audio que aún no existe. Con la tarjeta 18 quedó aceptada la corrección que evita que apagar Bluetooth siga una entrada vacía en la tabla de transporte en `+0x58`.

## Rotación

El acelerómetro respondió en el bus y publicó orientación a iOS. El primer mapa invirtió x/z y el kernel 64 quedó como referencia equivocada. El mapa corregido usa los tres signos opuestos al mapa Android y quedó verificado en la tablet con el kernel 65.

## Control USB, apagado y arranque

El canal UDP sobre USB quedó verificado para pantalla, toque, log y final manual. El menú v100 quedó verificado con "Power off"; el apagado real quedó verificado con el cable desconectado. El arranque desde la tarjeta no está probado. Un arranque normal de Android puede reconstruir o quitar lk2nd de RECOVERY, por lo que no se debe usar hasta establecer la protección necesaria.

## Wi-Fi desde Ajustes

Olvidar una red elimina su entrada y permite elegir otra; una contraseña incorrecta muestra el aviso. La espera larga dependía de `IONetworkStack` y no de una falta de hardware. El límite corto abre Ajustes sin los 300 s de espera. Dos fallos más: el controlador a veces no oía la red en su pasada rápida (ahora escucha primero el canal conocido), y no contestaba a la petición de los límites de señal; `wifid` tomaba un umbral de 0 dBm y descartaba todas las redes al unirse sola. El registro propio de `wifid`, activado con un archivo de ajustes, lo mostró en una línea.

## Reposo del procesador

Una medida de emergencia (no dormir, `wfi=0`) siguió puesta después de corregir la causa real del cuelgue. Los cuatro núcleos trabajaron al 100 % durante días. Los contadores de reposo lo descubrieron: conviene medir antes de optimizar y revisar los apaños antiguos cuando se arregla su causa.

## Medir antes de culpar a la GPU

La portada de YouTube parecía lenta por dibujar sin GPU. El medidor mostró que cerca del 65 % del tiempo se va en recorrer la lista de capas, no en pintar píxeles: una GPU no lo arreglaría.

## Leer los mensajes internos de iOS

Las fotos no se guardaban y ningún registro lo explicaba. iOS envía sus mensajes a un registro interno que aquí no se veía; un byte en la memoria de cada proceso los manda también a la salida de errores. Con una orden por USB para activarlo en cualquier app, el error apareció en la primera prueba. Conviene tener esta herramienta antes de desensamblar.

## Cambiar una pieza sin reiniciar

El complemento de la cámara se puede enviar por USB con iOS en marcha: cada intento cuesta unos 30 s en lugar de compilar el kernel y arrancar de nuevo.

## Los ajustes del iPad que se imita

La tablet se presenta como un iPad mini 2, y iOS toma de ahí tamaños y límites sin preguntar a la cámara. La grabación falló porque la calidad alta de ese iPad es 1920x1080. Cuando una función falla con el controlador ya correcto, conviene revisar qué supone iOS de ese modelo.

## Un tick negativo

El reloj de esta tablet va a 19,2 MHz y el de un iPad a 24 MHz. iOS convierte diferencias de tiempo sin signo: si un bloque de sonido llega un tick antes de lo previsto, el resultado es enorme. Con 24 MHz el desbordamiento sale negativo por casualidad y se ignora; con 19,2 MHz sale positivo y el sistema crea silencio hasta agotar la memoria. Bastó cambiar cuatro instrucciones para calcular con signo.

## Límites de memoria en cero

Los umbrales de memoria baja salían de un porcentaje entero que aquí daba cero, así que el sistema nunca cerraba procesos y la tablet se congelaba. Con 32 y 64 MB cierra lo que sobra y sigue funcionando.

## La línea de arranque tiene un final

Solo caben 255 caracteres. Al llenarse se cortaba el último argumento, la fecha, y la tablet arrancaba en otro mes. Los valores fijos están ahora dentro del kernel.

## Costo de tiempo

Preparar la tarjeta de 16 GB ocupó 149 s y una escritura completa tomó unos 26 minutos. Conservar la tarjeta evita repetir el trabajo inicial y la espera de 300 s consumía varios minutos al arrancar antes de la corrección. Las pruebas largas hay que ejecutarlas sin escribir cambios nuevos a ciegas: primero una tarjeta, luego una sola corrección.
