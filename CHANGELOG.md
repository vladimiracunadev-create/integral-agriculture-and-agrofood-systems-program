# Registro de cambios

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/). Versionado semántico aplicado al currículo. Por decisión del titular, **la versión se mantiene en 0.1.0 hasta que apruebe los contenidos**: los cambios posteriores a la primera publicación se registran abajo como revisión de 0.1.0 sin publicar.

## [0.1.0 · revisión sin publicar] — 2026-12-25

### Añadido
- **Ampliación A01** (`curriculo/ampliaciones/A01-auditoria-2026-12-25.json`): auditoría de brechas de los 64 bloques. Las 1.500 clases pasan a ser referencia inicial.
  - +355 clases en los 64 bloques existentes, cada bloque con su justificación.
  - 5 bloques nuevos con 114 clases: B65 Producción animal (26), B66 Agricultura patrimonial, indígena y campesina (22), B67 Del huerto a la cocina (22), B68 Jardinería, paisajismo y arboricultura urbana (22), B69 Bosque nativo, silvicultura y plantaciones (22).
  - Total: 69 bloques, 1.969 clases, 2.038 unidades; meta de más de 10.190.000 palabras educativas netas.
- 4 rutas formativas nuevas (29 en total): jardinería y paisajismo, cocina y alimentación del huerto, bosque nativo y silvicultura, saberes patrimoniales y campesinos; 6 rutas existentes incorporan los bloques nuevos.
- Herramientas `aplicar_ampliacion.py` y `construir_derivados.py`; índices de bloque con columna de origen y navegación anterior/siguiente; malla agrupada por área.
- README con secciones para instructores, uso, IA, calidad y CI, qué es y qué no es, idea fuerza, programas hermanos y pie con estrellas, forks y seguir.
- Guía del formador, índice de ampliaciones, avisos de terceros y de marcas.
- **Ampliación A02** (`curriculo/ampliaciones/A02-nutricion-humana-2026-12-25.json`), a pedido del titular: bloque B70 Nutrición humana, alimentos y salud (32 clases) con nutrientes, alimentos de alto valor nutritivo y mito de los superalimentos, métodos de cocción, y enfermedades asociadas a la dieta como factores de riesgo, sin prescripciones. Nueva ruta «Alimentación y salud» (30 rutas).
- Total tras A01 y A02: 70 bloques, 2.001 clases, 2.071 unidades.
- **Ampliación A03** (`curriculo/ampliaciones/A03-marco-legal-y-caso-mapocho-2026-12-25.json`), a pedido del titular: 21 clases legales insertas en el bloque de cada etapa (hogar, escuela, agua, sanidad, seguros, datos, comercio electrónico, publicidad de alimentos, arbolado, ejercicio profesional) y bloque B71 Marco jurídico del sistema agroalimentario por etapas (22 clases), en el área de economía y leyes. Incorpora el caso del río Mapocho 2026 en B16, B18, B48, B53, B54, B57, B65 y B71. Nueva ruta «Cumplimiento legal agroalimentario» (31 rutas).
- Total tras A01–A03: 71 bloques, 2.044 clases, 2.115 unidades; meta de más de 10.575.000 palabras educativas netas.
- A01 y A02: malla aprobada por el titular el 2026-12-25.

### Cambiado
- Orden local corregido sin cambiar IDs: seguridad antes de la práctica en B01 (B01-C021) y B35 (B35-C026, B35-C030); asociación y rotación antes de la planificación en B02 (B02-C028).
- `validar_curriculo.py` ya no fija 64/1.500: exige que la fotografía inicial siga intacta y que el catálogo no tenga menos que ella.
- `generar_catalogo.py` se niega a ejecutarse si el catálogo existe, para no borrar ampliaciones.
- AGENTS (regla 2), nota de alcance en PROMPT-MAESTRO, plan, roadmap, FAQ, guías y CI alineados con el catálogo vigente.

### Estado
- 0 de 2.115 unidades redactadas o verificadas. A01 y A02 aprobadas como malla; A03 pendiente de aprobación.

## [0.1.0] — 2026-12-25 (primera publicación)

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
