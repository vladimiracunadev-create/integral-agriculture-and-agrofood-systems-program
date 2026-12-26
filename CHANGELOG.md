# Registro de cambios

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/). Versionado semántico aplicado al currículo. Por decisión del titular, **la versión se mantiene en 0.1.0 hasta que apruebe los contenidos**: los cambios posteriores a la primera publicación se registran abajo como revisión de 0.1.0 sin publicar.

## [0.1.0 · revisión sin publicar] — 2026-12-25

### Añadido
- **Ampliación A01** (`curriculo/ampliaciones/A01-auditoria-2026-12-25.json`): auditoría de brechas de los 64 bloques. Las 1.500 clases pasan a ser referencia inicial.
  - +355 clases en los 64 bloques existentes, cada bloque con su justificación.
  - 5 bloques nuevos con 114 clases: B33 Producción animal (26), B66 Agricultura patrimonial, indígena y campesina (22), B04 Del huerto a la cocina (22), B05 Jardinería, paisajismo y arboricultura urbana (22), B31 Bosque nativo, silvicultura y plantaciones (22).
  - Total: 69 bloques, 1.969 clases, 2.038 unidades; meta de más de 10.190.000 palabras educativas netas.
- 4 rutas formativas nuevas (29 en total): jardinería y paisajismo, cocina y alimentación del huerto, bosque nativo y silvicultura, saberes patrimoniales y campesinos; 6 rutas existentes incorporan los bloques nuevos.
- Herramientas `aplicar_ampliacion.py` y `construir_derivados.py`; índices de bloque con columna de origen y navegación anterior/siguiente; malla agrupada por área.
- README con secciones para instructores, uso, IA, calidad y CI, qué es y qué no es, idea fuerza, programas hermanos y pie con estrellas, forks y seguir.
- Guía del formador, índice de ampliaciones, avisos de terceros y de marcas.
- **Ampliación A02** (`curriculo/ampliaciones/A02-nutricion-humana-2026-12-25.json`), a pedido del titular: bloque B55 Nutrición humana, alimentos y salud (32 clases) con nutrientes, alimentos de alto valor nutritivo y mito de los superalimentos, métodos de cocción, y enfermedades asociadas a la dieta como factores de riesgo, sin prescripciones. Nueva ruta «Alimentación y salud» (30 rutas).
- Total tras A01 y A02: 70 bloques, 2.001 clases, 2.071 unidades.
- **Ampliación A03** (`curriculo/ampliaciones/A03-marco-legal-y-caso-mapocho-2026-12-25.json`), a pedido del titular: 21 clases legales insertas en el bloque de cada etapa (hogar, escuela, agua, sanidad, seguros, datos, comercio electrónico, publicidad de alimentos, arbolado, ejercicio profesional) y bloque B59 Marco jurídico del sistema agroalimentario por etapas (22 clases), en el área de economía y leyes. Incorpora el caso del río Mapocho 2026 en B18, B20, B52, B58, B60, B63, B33 y B59. Nueva ruta «Cumplimiento legal agroalimentario» (31 rutas).
- Total tras A01–A03: 71 bloques, 2.044 clases, 2.115 unidades; meta de más de 10.575.000 palabras educativas netas.
- A01 y A02: malla aprobada por el titular el 2026-12-25.
- **Migración M01 · numeración consecutiva** (a pedido del titular): los bloques se numeran B01–B71 en orden de estudio y las clases de cada bloque desde C001 sin saltos. Los bloques añadidos quedan en su lugar dentro del área: Del huerto a la cocina (B04) y Jardinería (B05) tras huertos; Bosque nativo (B31) tras praderas y agroforestería; Producción animal (B33) tras ganadería; Nutrición humana (B55) al cierre de alimentos y mercados; Marco jurídico por etapas (B59) antes de los bloques de leyes específicas; Agricultura patrimonial (B66) tras desarrollo rural. Equivalencias anterior → nueva en `curriculo/migraciones/M01-numeracion-consecutiva-2026-12-25.csv`; rutas, documentos y archivos de ampliación usan la numeración nueva. `aplicar_ampliacion.py` renumera y registra la migración automáticamente; el validador exige numeración sin saltos y sigue las migraciones para comprobar la fotografía inicial.
- **Ampliación A04** (`curriculo/ampliaciones/A04-quimica-ciclos-agua-y-tecnologia-2026-12-25.json`), tras consulta del titular: 27 clases insertas donde la progresión lo pide, sin bloques nuevos. Composición química de la planta, carbono-hidrógeno-oxígeno y movilidad de nutrientes (B09); metabolitos secundarios y fundamentos de toxicología (B12); fabricación de fertilizantes nitrogenados y amoníaco verde (B16); ciclos del carbono, nitrógeno, fósforo y azufre (B17); fundamentos del tratamiento de agua (B20) y depuración de aguas residuales y humedales construidos (B64); oxígeno disuelto en hidroponía (B48); control automático (B45); clasificación toxicológica de plaguicidas (B34), protección personal e intoxicaciones agudas (B61), toxinas naturales en alimentos (B52), plaguicidas y polinizadores (B22); prevención en el hogar y en la infancia (B01, B02); robótica educativa (B03); ética del trabajo, ambiental, dilemas reales (B06) y declaraciones ambientales honestas (B64). Renumeración registrada en `curriculo/migraciones/M02-A04.csv`.
- Total tras A01–A04: 71 bloques, 2.071 clases, 2.142 unidades; meta de más de 10.710.000 palabras educativas netas.
- **Ampliación A05** (`curriculo/ampliaciones/A05-contraste-malla-agronomia-2026-12-25.json`), a pedido del titular: contraste con el plan vigente de Ingeniería Agronómica de la Universidad de Chile, el major de Agronomía UC y el catálogo FAO eLearning. Se añaden 13 clases: física para la agricultura (6) al inicio de B12, bioquímica metabólica (B12), fundamentos de ecología (3) al inicio de B22, modelación de sistemas agropecuarios (B11), cerveza artesanal autorizada (B51) y lectura científica en inglés (B68). Mallas UACh, UOH y el detalle UC no pudieron leerse y quedan pendientes de contraste. Renumeración en `curriculo/migraciones/M03-A05.csv`.
- Total tras A01–A05: 71 bloques, 2.084 clases, 2.155 unidades; meta de más de 10.775.000 palabras educativas netas.
- **Glosarios** (`documentacion/GLOSARIO.md`), a pedido del titular, con el mismo diseño del programa jurídico hermano: 1.198 términos con versión simple y técnica (equivalente en inglés, con qué no confundirlos y bloques donde se estudian), 158 palabras del vocabulario del campo chileno, 125 conceptos frente a frente, 185 equivalencias inglés–español con falsos amigos y 126 siglas. Diccionario por letra y por área, figura `assets/glosarios.svg` y tabla en el README. Datos en `data/glosario/` y `data/glosario-extra/`; las páginas las genera `construir_derivados.py` y `herramientas/glosarios.py --validar` (también en CI) rechaza repetidos, campos vacíos, bloques inexistentes, dosis y números de ley. Las renumeraciones actualizan también las referencias del glosario. Redacción asistida, pendiente de revisión experta por área.
- La insignia de clases y bloques del README se calcula desde el catálogo (decía 69 bloques).
- Retirado `PROMPT-MAESTRO.md` por decisión del titular: era el encargo con que se generó el programa, no material del programa. Sus requisitos vigentes están en `AGENTS.md` y `documentacion/ESTANDAR-PEDAGOGICO.md`; el texto queda en el historial de git.
- Los IDs citados en esta sección siguen la numeración vigente.

### Cambiado
- Orden corregido: seguridad antes de la práctica en B01 (B01-C013) y B39 (B39-C008, B39-C009); asociación y rotación antes de la planificación en B02 (B02-C006).
- `validar_curriculo.py` ya no fija 64/1.500: exige que la fotografía inicial siga intacta y que el catálogo no tenga menos que ella.
- `generar_catalogo.py` se niega a ejecutarse si el catálogo existe, para no borrar ampliaciones.
- AGENTS (regla 2), nota de alcance en PROMPT-MAESTRO, plan, roadmap, FAQ, guías y CI alineados con el catálogo vigente.

### Estado
- 0 de 2.155 unidades redactadas o verificadas. A01 y A02 aprobadas como malla; A03, A04 y A05 pendientes de aprobación.

## [0.1.0] — 2026-12-25 (primera publicación)

### Añadido
- Diseño curricular inicial: 64 bloques de tamaño variable (19 a 30 clases) y 1.500 títulos de clase únicos agrupados en 8 áreas.
- Catálogo estructurado (`curriculo/catalogo.json` y `.csv`) con IDs `Bxx-Cnnn`, orden local, estado y ruta prevista.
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
