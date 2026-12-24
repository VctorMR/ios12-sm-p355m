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
