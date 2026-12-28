# InfoPol · Consulta policial Chile

**[Abrir InfoPol](https://55-49.github.io/InfoPol/)**

Portal gratuito e independiente de consulta y ayuda de memoria para el servicio policial en Chile.

## Funcionalidades

- **Consulta documental:** búsqueda de procedimientos, reglamentos, rubros, actas, Tránsito, Procesal penal y Ley 20.000. Los resultados documentales y convenios se cargan de forma independiente.
- **[Actas Word](https://55-49.github.io/InfoPol/#actas):** 58 formularios editables con vistas previas, descarga, guardados y elección entre lista y cuadrícula.
- **Tips de partes:** catálogo y modelos con filtros de materia opcionales.
- **[Beneficios y convenios](https://55-49.github.io/InfoPol/#beneficios):** descuentos de CAEP, Bienestar y otras fuentes. Confirma la vigencia con el proveedor.
- **[Mi espacio](https://55-49.github.io/InfoPol/#favoritos):** favoritos, consultas recientes, preferencias de Inicio y preparación de la biblioteca sin conexión.
- **Novedades normativas:** portada generada desde el catálogo documental, con fecha y estado de cada referencia. La publicación de una norma no implica necesariamente su entrada en vigencia.
- **Tránsito:** infraccionario consultable por palabra, artículo y materia, basado en las fichas y referencias del portal. El material importado requiere contraste con la normativa vigente.
- **Información pública:** selección de ciudad y personalización de los módulos de tiempo, pronóstico, aire y sismos.

## Actualización de interfaz · 27/12/2026

Inicio más compacto, accesos personalizables, mejoras de accesibilidad visual y navegación híbrida, búsqueda progresiva, vistas alternativas de actas, historial documental local y caché opcional mediante Service Worker. Los archivos Word y las imágenes de vista previa se mantienen separados del HTML.

La revisión documental de base corresponde al **22/12/2026**. Esta actualización de interfaz no constituye una revisión jurídica nueva. Las novedades se generan desde el catálogo local, no desde una consulta legislativa en tiempo real.

## Actualización del 28/12/2026

- Etiquetas de navegación visibles en teléfonos y tablets; ilustración de Inicio integrada al fondo completo.
- Botones de guardar y vista previa de actas de 44 × 44 px en lista y cuadrícula; descarga alineada.
- Revisión selectiva: Ley 21.866 publicada el 24/12/2026 (CVE 2924757), actualizada en Novedades y Remuneraciones. [Fuente oficial](https://www.diariooficial.interior.gob.cl/publicaciones/2026/12/24/44632-B/01/2924757.pdf).
- Pruebas de regresión para anchos de 360, 390, 768 y 1024 px y preservación de recursos offline.

## Consulta sin conexión

En **Mi espacio → Preparar biblioteca sin conexión**, guarda los recursos públicos del portal antes de desconectarte. Requiere una primera visita por HTTPS y un navegador compatible. Los datos externos, como meteorología y beneficios en línea, no se actualizan sin Internet. El navegador puede eliminar la caché para liberar espacio.

Las preferencias y los favoritos se almacenan en el navegador; no se necesita una cuenta. No introduzcas datos personales o información reservada.

## Desarrollo

GitHub Pages publica el HTML y los archivos estáticos. La nueva interfaz se encuentra en `assets/infopol-ui-20261227.css` y `assets/infopol-ui-20261227.js`; `sw.js` administra los recursos locales guardados. El flujo `.github/workflows/verificar-infopol.yml` ejecuta pruebas de Chromium sobre el repositorio completo.

InfoPol no es un sitio oficial ni reemplaza la normativa vigente, las instrucciones institucionales o las del Ministerio Público.

[Enviar una sugerencia o reportar un error](https://github.com/55-49/InfoPol/issues). Los reportes son públicos: no incluyas datos personales ni información reservada.
