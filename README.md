# iOS 12.5.7 en una Samsung SM-P355M

iOS 12.5.7 de iPad funcionando en una Samsung Galaxy Tab A 8.0 (SM-P355M, chip MSM8916) con un kernel XNU 18.7.0 propio. Arranca solo desde la memoria interna, sin microSD ni PC.

Estado al 2 de enero de 2027. Es un proyecto personal para una sola tablet.

## Qué funciona

| Parte | Estado |
|---|---|
| Arranque | Desde la memoria interna, con menú propio: iOS, versión anterior, recuperación, fastboot y apagar |
| Recuperación | Reinstala iOS desde la propia tablet, sin PC ni microSD |
| Pantalla | 768x1024. iOS dibuja con la GPU (Adreno 306, OpenGL ES) |
| Memoria | 1790 MB para iOS, con compresión |
| Procesador | 4 núcleos a 1190 MHz, el máximo de fábrica |
| Wi-Fi y Bluetooth | Wi-Fi desde Ajustes. Auriculares Bluetooth con sonido |
| Sonido | Altavoz, micrófono y botones de volumen |
| Vídeo | H.264 con el chip de vídeo de la tablet |
| Cámaras | Las dos: fotos, vídeo y enfoque en la trasera |
| S Pen | Con presión, en Notas |
| Sensores | Giro de pantalla, inclinación, funda con imán |
| Ubicación | Aproximada, por Wi-Fi (la tablet no usa GPS en iOS) |
| Código de bloqueo | Bloquea la pantalla. **No cifra los datos** |
| Aplicaciones externas | `.ipa` propias o libres, por USB o con una tienda propia |
| Segundo monitor | Por Wi-Fi, con un visor propio compatible con spacedesk |

## Qué no funciona

- **Todo lo que necesita Metal:** la GPU no tiene controlador de Metal. Mapas y Buscar Amigos se cierran.
- **Servicios de Apple:** iMessage, FaceTime, avisos push y App Store piden la activación de un iPad real. Queda fuera del proyecto.
- **Fondos dinámicos:** Ajustes se cierra. Los fijos van bien.
- **Carga rápida:** ahora carga a 500 mA. La carga con los valores de fábrica está escrita, pero sin probar con un cargador de pared.
- **Páginas web pesadas:** el vídeo de YouTube en el navegador va peor que en una aplicación propia.

## Instalar o actualizar

Las herramientas para Windows y Linux están en [herramientas/](herramientas/LEEME.md).

Este repositorio **no** incluye iOS, firmware de Samsung ni Qualcomm, ni imágenes ya hechas.

## Documentos

- [ARQUITECTURA.md](ARQUITECTURA.md): cómo arranca, qué hay en cada zona y qué piezas son propias.
- [PLAN.md](PLAN.md): lo que queda.
- [HISTORIAL.md](HISTORIAL.md): causas y arreglos, por fecha.
- [APRENDIZAJES.md](APRENDIZAJES.md): lecciones técnicas reutilizables.
- [historico/](historico/): estado del proyecto en diciembre de 2026.
