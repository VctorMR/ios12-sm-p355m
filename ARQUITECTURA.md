# Cómo está hecho

## Arranque

1. El cargador de Samsung arranca **lk2nd** desde la partición RECOVERY. Una marca en BOOT evita que Android vuelva a poner ahí su recovery.
2. lk2nd busca en la zona `cache` y carga **nuestro menú**, otra versión de lk2nd que vive en la RAM.
3. El menú carga la imagen de iOS: un **cargador propio** (shim), el kernel XNU y su árbol de dispositivos.
4. El cargador prueba la RAM, reparte la memoria y salta a XNU.
5. XNU monta el volumen HFS+ de la zona `userdata` y arranca iOS.

## Memoria interna

| Zona de Android | Qué tiene ahora |
|---|---|
| RECOVERY | lk2nd |
| BOOT | El de fábrica, con una marca |
| `cache` (200 MB) | Menú, kernel actual y kernel anterior |
| `system` (3 GB) | Copia comprimida de iOS para reinstalar |
| `userdata` (12 GB) | iOS y los datos |
| EFS, módem y las demás | Sin tocar |

## Piezas propias

- **Kernel XNU:** controladores de pantalla, táctil, GPU, chip de vídeo, Wi-Fi, Bluetooth, sonido, cámaras, S Pen, sensores, batería, USB y memoria interna.
- **Biblioteca gráfica:** OpenGL ES sobre Mesa (freedreno), para que iOS dibuje con la Adreno 306.
- **Ayudante de aplicaciones** (`p355mipad`): instala `.ipa`, las firma en la tablet y aplica arreglos del sistema.
- **Ayudante del navegador:** reutiliza las piezas de la página que no cambian.
- **Ayudante de fondos:** reduce las imágenes grandes y las oscurece sin Metal.

## Opciones de arranque

`p3def=4` elige los valores probados. Estas palabras cambian uno solo:

| Palabra | Efecto |
|---|---|
| `p355m_memoff=1` | iOS usa 1280 MB, sin las zonas añadidas |
| `p355m_zip=0` | Sin compresión de memoria |
| `p355m_code=0` | Rescate: desactiva el código de bloqueo |
| `p355m_chg=0` | Sin carga rápida (solo en los kernels que la llevan) |

Los valores de memoria los aplica el cargador, no el kernel: tiene que verlos en la línea de arranque.
