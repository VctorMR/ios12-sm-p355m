# Herramientas: poner iOS en la SM-P355M desde Windows o Linux

`p355m` escribe en la tablet el menú de arranque, el kernel y una copia comprimida de iOS. Después, iOS se instala desde la propia tablet.

Solo sirve para la **Samsung SM-P355M**. Comprueba el cargador antes de escribir y se para si no es el suyo.

## Qué necesitas

- La tablet con nuestro lk2nd en RECOVERY. Solo se hace una vez (ver "Primera vez").
- Un cable USB de datos.
- La carpeta `paquete/` al lado de estas herramientas. **No está en GitHub**: lleva iOS y la identidad de tu tablet, y es solo para ti.
- Python 3.8 o posterior y `fastboot`. Si faltan, el lanzador pregunta y los baja a esta carpeta.

## Uso

Pon la tablet en fastboot: menú de arranque > Fastboot.

| Qué hace | Windows | Linux |
|---|---|---|
| Menú con números | doble clic en `p355m.cmd` | no tiene |
| Comprobar herramientas y paquete | `.\p355m.cmd comprobar` | `./p355m.sh comprobar` |
| Comparar la tablet con el paquete | `.\p355m.cmd verificar` | `./p355m.sh verificar` |
| Poner al día menú y kernel, sin tocar iOS ni tus datos | `.\p355m.cmd actualizar` | `./p355m.sh actualizar` |
| Instalar todo | `.\p355m.cmd instalar` | `./p355m.sh instalar` |
| Guardar en el PC lo que hay en la tablet | `.\p355m.cmd guardar` | `./p355m.sh guardar` |
| Arrancar iOS | `.\p355m.cmd arrancar` | `./p355m.sh arrancar` |

`--ensayo` hace todo menos escribir.

Para terminar una instalación nueva: menú de arranque > Recuperación > **Reinstalar iOS de cero**. Lo confirmas en la tablet y **borra Android y todos los datos**.

## Qué lo hace seguro

- Solo escribe en `cache` y `system`, las zonas del Android viejo. No toca BOOT, RECOVERY, EFS ni módem.
- Guarda una copia de cada zona antes de escribirla por primera vez.
- Comprueba la suma de cada bloque de 4 MB antes y después.
- El primer bloque se escribe el último: si se corta, lo que quedó a medias no arranca. Repite la orden y sigue donde se quedó.
- Nunca usa `fastboot flash`, `erase` ni `reboot`.

## Primera vez, con Android de fábrica

Este paso es manual, porque un error aquí puede dejar la tablet sin arranque de recuperación.

1. Haz copia de todas las particiones, sobre todo EFS. Guárdala también en otro disco.
2. Graba nuestro lk2nd en RECOVERY desde el modo Download, con Heimdall u Odin.
3. Entra en RECOVERY antes de abrir Android: Android vuelve a poner su recovery al arrancar.
4. Sigue con `instalar`.

No uses `fastboot flash boot` ni `fastboot flash lk2nd`: dañarían el arranque de fábrica.

## Si la tablet no aparece

- **Windows, "Driver":** Windows no trae driver para el cargador: sale como "Android" con un aviso (comprobado en Windows 11, 2-1-2027). Dos caminos:
  1. **Con WSL (el probado):** `usbipd bind --busid N` una vez como administrador, `usbipd attach --wsl --busid N`, y usa `./p355m.sh` dentro de WSL. La tablet se vuelve a conectar cada vez que se carga un cargador en la RAM: repite el `attach` cuando la herramienta espere, o déjalo fijo con `usbipd attach --wsl --busid N --auto-attach`.
  2. **Con driver (sin probar aquí):** descarga el "Google USB Driver". Administrador de dispositivos > "Android" > Actualizar controlador > Buscar en mi equipo > Elegir en una lista > Usar disco > `android_winusb.inf` > "Android Bootloader Interface". Elígelo a mano: puede que el identificador `18D1:D00D` no esté en su lista.
- **Windows con usbipd:** si el aparato está conectado a WSL, Windows no lo ve. Suéltalo con `usbipd detach`.
- **Linux:** crea `/etc/udev/rules.d/51-p355m.rules` con esta línea y vuelve a conectar el cable:

```
SUBSYSTEM=="usb", ATTR{idVendor}=="18d1", ATTR{idProduct}=="d00d", TAG+="uaccess"
```

## Hacer el paquete

Lo hace quien compila el kernel:

```
./p355m.sh paquete CARPETA CACHE.ext2 IOS.img lk2nd-v8.img lk2nd-v1n.img VERSION
```

## Pruebas

`pruebas/prueba.sh` prueba el programa entero contra una tablet simulada. No hace falta ningún aparato.

Probado con la tablet real el 2-1-2027, desde WSL: `comprobar`, `instalar --ensayo` e `instalar` (la copia de iOS, 517 bloques de 4 MB, unos 8 minutos, 0 distintos; después arrancó). Sin probar con la tablet: fastboot propio de Windows, un Linux sin WSL, `guardar` y la primera instalación sobre un Android de fábrica.
