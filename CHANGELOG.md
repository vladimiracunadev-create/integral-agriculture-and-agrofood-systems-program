# Registro de cambios

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/). Versionado semántico aplicado al currículo: un cambio de alcance (bloques, clases o metas) incrementa la versión y se documenta.

## [0.1.0] — 2026-12-25

### Añadido
- Diseño curricular inicial: 64 bloques de tamaño variable (19 a 30 clases) y 1.500 títulos de clase únicos agrupados en 8 áreas.
- Catálogo estructurado (`curriculo/catalogo.json` y `.csv`) con IDs permanentes `Bxx-Cnnn`, orden local, estado y ruta prevista.
- Malla curricular e índices navegables por bloque.
- 25 rutas formativas por edad, interés y oficio.
- Estándar pedagógico, plantilla de unidad, plan de ejecución y registro inicial de fuentes oficiales.
- Prompt maestro y reglas de colaboración (`AGENTS.md`).
- Validador estructural y de publicación sin dependencias externas.
- Documentación profesional: README, empieza aquí, FAQ, seguridad y límites, roadmap, guía de contribución, código de conducta, política de seguridad, soporte y cita.
- Siete figuras SVG accesibles generadas desde el catálogo (`herramientas/generar_visuales.py`).
- Verificador de coherencia del repositorio (`herramientas/verificar_repositorio.py`) e integración continua en GitHub Actions.
- Licencias: contenido CC BY-NC-SA 4.0, código MIT.

### Estado
- 0 de 1.564 unidades redactadas o verificadas. El modo `--publicacion` falla de forma intencional.
