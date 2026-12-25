<div align="center">

# 🌱 Programa Integral de Agricultura, Ingeniería Agronómica y Sistemas Agroalimentarios

![Portada: 64 bloques, 1.500 clases previstas, 8 áreas y 25 rutas formativas](assets/portada.svg)

<!-- cifras:inicio -->
## **64 bloques · 1.500 clases previstas · 8 áreas · 25 rutas**
<!-- cifras:fin -->

**Del huerto en el balcón a la ingeniería agronómica: un currículo abierto en español de Chile que recorre el sistema alimentario completo.**
Suelo, agua, cultivos, ganadería, maquinaria, AgTech, alimentos, mercados, leyes, emergencias y desarrollo rural, con rutas para cada edad y oficio.

[![Validación](https://github.com/vladimiracunadev-create/integral-agriculture-and-agrofood-systems-program/actions/workflows/validacion.yml/badge.svg)](https://github.com/vladimiracunadev-create/integral-agriculture-and-agrofood-systems-program/actions/workflows/validacion.yml)

[![Versión](https://img.shields.io/badge/versión-0.1.0-e67e22?style=for-the-badge)](CHANGELOG.md)
[![Clases](https://img.shields.io/badge/clases-1.500%20·%2064%20bloques-15803d?style=for-the-badge)](curriculo/MALLA-CURRICULAR.md)
[![Estado](https://img.shields.io/badge/estado-diseño%20curricular-a16207?style=for-the-badge)](#-estado-honesto)
[![Idioma](https://img.shields.io/badge/idioma-español%20de%20Chile-7c3aed?style=for-the-badge)](documentacion/EMPIEZA-AQUI.md)
[![Python](https://img.shields.io/badge/python-3.10%2B%20sin%20dependencias-3776ab?style=for-the-badge)](herramientas/)
[![Contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-0f766e?style=for-the-badge)](LICENSE-CONTENT.md)
[![Código](https://img.shields.io/badge/código-MIT-3fb950?style=for-the-badge)](LICENSE)

[👋 Empieza aquí](documentacion/EMPIEZA-AQUI.md) ·
[🗺️ Malla](curriculo/MALLA-CURRICULAR.md) ·
[🧭 Rutas](documentacion/RUTAS-FORMATIVAS.md) ·
[📐 Estándar](documentacion/ESTANDAR-PEDAGOGICO.md) ·
[📋 Plantilla](documentacion/PLANTILLA-UNIDAD.md) ·
[🏛️ Fuentes](fuentes/FUENTES.md) ·
[🛡️ Seguridad y límites](documentacion/SEGURIDAD-Y-LIMITES.md) ·
[❓ FAQ](documentacion/PREGUNTAS-FRECUENTES.md) ·
[🛣️ Roadmap](ROADMAP.md) ·
[🤝 Contribuir](CONTRIBUTING.md)

</div>

---

> [!IMPORTANT]
> Es un programa de **aprendizaje y autoestudio**. No reemplaza una carrera acreditada, un título profesional, licencias de operación (maquinaria, drones, plaguicidas), autorizaciones sanitarias ni asesoría jurídica. Ver [seguridad y límites](documentacion/SEGURIDAD-Y-LIMITES.md).

> [!NOTE]
> **Estado honesto (25-12-2026):** la malla completa está diseñada —64 bloques y 1.500 títulos únicos con identificador estable—, pero **todavía no hay clases ni introducciones redactadas**. El validador de publicación total falla a propósito hasta que cada una de las 1.564 unidades esté escrita y verificada. Detalle en [estado honesto](#-estado-honesto).

## 🎯 Qué es

Un **currículo integral de agricultura** pensado para cualquier persona y territorio: niñas y niños que siembran su primer rabanito, familias que quieren autoconsumo en un departamento, productores campesinos, técnicos, agrónomos, especialistas en agua o AgTech, cooperativas y equipos de gestión pública.

No se reduce a la ingeniería agronómica ni a la programación: sigue el **recorrido completo del alimento**, desde la semilla y el suelo hasta la feria libre, el mercado mayorista, la mesa y la respuesta ante emergencias.

![Recorrido del alimento: nueve etapas desde aprender hasta proteger el sistema alimentario](assets/cadena-alimentaria.svg)

| Rasgo | Cómo se aplica |
|---|---|
| 🌍 **Universal** | Rutas desde los 5 años hasta la especialización; sin exigir predio, título ni conectividad para empezar |
| 🇨🇱 **Situado en Chile** | Diversidad climática, calendario del hemisferio sur, instituciones (MINAGRI, ODEPA, SAG, INDAP, INIA, DGA…) y normativa vigente; experiencias internacionales contextualizadas |
| 🔗 **Sistémico** | Suelo, agua, plantas, ganado, maquinaria, datos, alimentos, distribución, mercado, derecho, seguridad y resiliencia |
| 🧭 **Selectivo** | 25 rutas eligen bloques por edad u oficio: nadie necesita las 1.500 clases |
| 🔎 **Verificable** | Fuentes primarias fechadas, datos reales con licencia o sintéticos rotulados, nada inventado |
| 📏 **Profundo** | Cada clase y cada introducción de bloque: mínimo 5.000 palabras educativas netas, sin relleno |

## 📜 Reglas que no se negocian

| Regla | Qué significa |
|---|---|
| 🆔 IDs permanentes | Cada clase tiene un ID `Bxx-Cnnn` que nunca cambia; el orden visible es local a su bloque |
| 📐 Bloques de tamaño real | Entre 19 y 30 clases según la profundidad del tema; ningún bloque igualado artificialmente |
| 🚫 Nada inventado | Sin fuente oficial o científica verificable, la afirmación queda pendiente |
| 🧒 Infancia protegida | Sin maquinaria, plaguicidas, herramientas peligrosas ni agua posiblemente contaminada; nunca trabajo infantil |
| ⚖️ Obligación ≠ recomendación | Leyes, sanidad, inocuidad e insumos se citan con jurisdicción, versión y fecha |
| ✅ Extensión ≠ verificación | Una unidad larga no está verificada hasta superar revisión técnica, pedagógica y de fuentes |

Las reglas completas están en [AGENTS.md](AGENTS.md) y el encargo integral en [PROMPT-MAESTRO.md](PROMPT-MAESTRO.md).

## 🗺️ Las ocho áreas

![Mapa de áreas: clases previstas por área, cada segmento un bloque](assets/mapa-areas.svg)

```mermaid
flowchart LR
    A["B01–B03 · Infancia y autocultivo"] --> B["B04–B11 · Fundamentos científicos"]
    B --> C["B12–B20 · Suelo, agua y clima"]
    C --> D["B21–B34 · Sistemas productivos"]
    D --> E["B35–B45 · Ingeniería y AgTech"]
    D --> F["B46–B50 · Alimentos y mercados"]
    E --> F
    F --> G["B51–B56 · Economía y derecho"]
    G --> H["B57–B64 · Resiliencia y profesión"]
```

### 📘 Los 64 bloques

Cada enlace abre el índice navegable del bloque con sus clases, ID estable y estado.

<!-- bloques:inicio -->
<details open>
<summary><b>Acceso universal, infancia y autocultivo</b> · B01–B03 · 3 bloques · 72 clases</summary>

| Bloque | Tema | Clases |
|---|---|:-:|
| B01 | [Agricultura y naturaleza para niños](curriculo/bloques/B01.md) | 23 |
| B02 | [Huertos familiares y autocultivo para principiantes](curriculo/bloques/B02.md) | 28 |
| B03 | [Huertos urbanos, comunitarios, escolares e inclusivos](curriculo/bloques/B03.md) | 21 |

</details>

<details>
<summary><b>Fundamentos científicos y territoriales</b> · B04–B11 · 8 bloques · 189 clases</summary>

| Bloque | Tema | Clases |
|---|---|:-:|
| B04 | [Sistemas agroalimentarios y fundamentos de la agricultura](curriculo/bloques/B04.md) | 23 |
| B05 | [Botánica general y diversidad vegetal](curriculo/bloques/B05.md) | 24 |
| B06 | [Biología celular, genética y mejoramiento](curriculo/bloques/B06.md) | 25 |
| B07 | [Fisiología, ecofisiología y nutrición de plantas](curriculo/bloques/B07.md) | 25 |
| B08 | [Semillas, reproducción, propagación y viveros](curriculo/bloques/B08.md) | 23 |
| B09 | [Matemática, estadística y mediciones agronómicas](curriculo/bloques/B09.md) | 25 |
| B10 | [Química, microbiología y ciencia aplicada](curriculo/bloques/B10.md) | 21 |
| B11 | [Geografía agrícola de Chile y planificación territorial](curriculo/bloques/B11.md) | 23 |

</details>

<details>
<summary><b>Suelo, agua, clima y agroecología</b> · B12–B20 · 9 bloques · 220 clases</summary>

| Bloque | Tema | Clases |
|---|---|:-:|
| B12 | [Pedología y formación de suelos](curriculo/bloques/B12.md) | 21 |
| B13 | [Física y conservación hídrica del suelo](curriculo/bloques/B13.md) | 21 |
| B14 | [Química de suelos, fertilidad y fertilizantes](curriculo/bloques/B14.md) | 28 |
| B15 | [Biología del suelo, manejo orgánico y restauración](curriculo/bloques/B15.md) | 24 |
| B16 | [Hidrología, recursos hídricos y administración de cuencas](curriculo/bloques/B16.md) | 24 |
| B17 | [Ingeniería de riego y drenaje agrícola](curriculo/bloques/B17.md) | 29 |
| B18 | [Calidad del agua, contaminación y emergencia sanitaria](curriculo/bloques/B18.md) | 26 |
| B19 | [Meteorología agrícola y cambio climático](curriculo/bloques/B19.md) | 24 |
| B20 | [Agroecología, biodiversidad y agricultura sustentable](curriculo/bloques/B20.md) | 23 |

</details>

<details>
<summary><b>Sistemas productivos y gestión agronómica</b> · B21–B34 · 14 bloques · 331 clases</summary>

| Bloque | Tema | Clases |
|---|---|:-:|
| B21 | [Cereales, granos y pseudocereales](curriculo/bloques/B21.md) | 23 |
| B22 | [Leguminosas, oleaginosas y cultivos de rotación](curriculo/bloques/B22.md) | 20 |
| B23 | [Horticultura intensiva y especies de huerta](curriculo/bloques/B23.md) | 30 |
| B24 | [Fruticultura de hoja caduca y manejo de huertos](curriculo/bloques/B24.md) | 26 |
| B25 | [Frutos subtropicales, berries y frutos secos](curriculo/bloques/B25.md) | 23 |
| B26 | [Viticultura, enología y uva de mesa](curriculo/bloques/B26.md) | 21 |
| B27 | [Cultivos industriales, aromáticos, florales y no tradicionales](curriculo/bloques/B27.md) | 22 |
| B28 | [Praderas, forrajes, sistemas silvopastoriles y agroforestales](curriculo/bloques/B28.md) | 24 |
| B29 | [Ganadería, apicultura y producción animal vinculada al agro](curriculo/bloques/B29.md) | 24 |
| B30 | [Entomología agrícola y manejo integrado de plagas](curriculo/bloques/B30.md) | 26 |
| B31 | [Fitopatología, enfermedades y diagnóstico vegetal](curriculo/bloques/B31.md) | 26 |
| B32 | [Malezas, vegetación espontánea y manejo integrado](curriculo/bloques/B32.md) | 20 |
| B33 | [Diseño predial, operaciones y gestión agronómica](curriculo/bloques/B33.md) | 24 |
| B34 | [Cosecha, madurez y manejo de operaciones agrícolas](curriculo/bloques/B34.md) | 22 |

</details>

<details>
<summary><b>Ingeniería, AgTech y biotecnología</b> · B35–B45 · 11 bloques · 264 clases</summary>

| Bloque | Tema | Clases |
|---|---|:-:|
| B35 | [Maquinaria agrícola, vehículos e implementos](curriculo/bloques/B35.md) | 30 |
| B36 | [Ingeniería mecánica, hidráulica y mantenimiento industrial](curriculo/bloques/B36.md) | 24 |
| B37 | [Infraestructura rural, energía y electrificación](curriculo/bloques/B37.md) | 22 |
| B38 | [Agricultura de precisión, geomática y sistemas geográficos](curriculo/bloques/B38.md) | 22 |
| B39 | [Sensores, electrónica e internet de las cosas agrícola](curriculo/bloques/B39.md) | 22 |
| B40 | [Drones, observación remota y fotogrametría](curriculo/bloques/B40.md) | 21 |
| B41 | [Robótica agrícola, automatización y sistemas autónomos](curriculo/bloques/B41.md) | 25 |
| B42 | [Inteligencia artificial, modelos predictivos y agentes en agricultura](curriculo/bloques/B42.md) | 29 |
| B43 | [Ingeniería de software, datos y ciberseguridad agroalimentaria](curriculo/bloques/B43.md) | 25 |
| B44 | [Invernaderos, hidroponía, agricultura vertical y acuaponía](curriculo/bloques/B44.md) | 23 |
| B45 | [Biotecnología vegetal, bioeconomía e innovación biológica](curriculo/bloques/B45.md) | 21 |

</details>

<details>
<summary><b>Alimentos, abastecimiento y comercialización</b> · B46–B50 · 5 bloques · 127 clases</summary>

| Bloque | Tema | Clases |
|---|---|:-:|
| B46 | [Poscosecha, conservación y cadena de frío](curriculo/bloques/B46.md) | 23 |
| B47 | [Tecnología de alimentos, agroindustria y transformaciones](curriculo/bloques/B47.md) | 26 |
| B48 | [Inocuidad, certificaciones y trazabilidad de alimentos](curriculo/bloques/B48.md) | 25 |
| B49 | [Red de distribución, abastecimiento y logística alimentaria](curriculo/bloques/B49.md) | 26 |
| B50 | [Mercados agrícolas, ventas, ferias y comercialización digital](curriculo/bloques/B50.md) | 27 |

</details>

<details>
<summary><b>Economía, asociatividad, leyes y comercio</b> · B51–B56 · 6 bloques · 129 clases</summary>

| Bloque | Tema | Clases |
|---|---|:-:|
| B51 | [Economía agrícola, contabilidad y dirección empresarial](curriculo/bloques/B51.md) | 24 |
| B52 | [Cooperativismo, asociatividad y emprendimiento rural](curriculo/bloques/B52.md) | 20 |
| B53 | [Financiamiento agrícola, seguros y gestión del riesgo económico](curriculo/bloques/B53.md) | 20 |
| B54 | [Derecho agrario, aguas, ordenamiento territorial y ambiente](curriculo/bloques/B54.md) | 23 |
| B55 | [Legislación laboral, tributaria, sanitaria y seguridad agrícola](curriculo/bloques/B55.md) | 21 |
| B56 | [Comercio internacional y exportación agroalimentaria](curriculo/bloques/B56.md) | 21 |

</details>

<details>
<summary><b>Resiliencia, sociedad, investigación y ejercicio profesional</b> · B57–B64 · 8 bloques · 168 clases</summary>

| Bloque | Tema | Clases |
|---|---|:-:|
| B57 | [Emergencias agroalimentarias, continuidad operativa y resiliencia](curriculo/bloques/B57.md) | 22 |
| B58 | [Gestión ambiental, economía circular y recursos naturales](curriculo/bloques/B58.md) | 21 |
| B59 | [Desarrollo rural, inclusión y seguridad alimentaria](curriculo/bloques/B59.md) | 20 |
| B60 | [Institucionalidad, políticas públicas y servicios del agro chileno](curriculo/bloques/B60.md) | 22 |
| B61 | [Investigación agronómica, metodología y experimentación](curriculo/bloques/B61.md) | 20 |
| B62 | [Profesiones agrarias, ingeniería agronómica y extensión técnica](curriculo/bloques/B62.md) | 21 |
| B63 | [Innovación, transferencia tecnológica y transformación digital rural](curriculo/bloques/B63.md) | 19 |
| B64 | [Laboratorios, proyectos integradores y portafolios finales](curriculo/bloques/B64.md) | 23 |

</details>

<!-- bloques:fin -->

El listado plano está en la [malla curricular](curriculo/MALLA-CURRICULAR.md) y los datos estructurados en [catalogo.json](curriculo/catalogo.json) · [catalogo.csv](curriculo/catalogo.csv).

## 🧭 Rutas formativas

![25 rutas formativas agrupadas en seis familias](assets/rutas.svg)

Cada ruta indica su secuencia de bloques y la evidencia de logro esperada (diario de germinación, plan de siembra con costos, diseño de riego, red de distribución, plan territorial…). Tabla completa en [RUTAS-FORMATIVAS.md](documentacion/RUTAS-FORMATIVAS.md).

| Si eres… | Empieza por |
|---|---|
| 🧒 Niña o niño (con un adulto) | [B01](curriculo/bloques/B01.md) |
| 🪴 Principiante con balcón o patio | [B02](curriculo/bloques/B02.md) → [B03](curriculo/bloques/B03.md) |
| 👩‍🏫 Docente o familia | [B01](curriculo/bloques/B01.md), [B03](curriculo/bloques/B03.md), [B20](curriculo/bloques/B20.md) |
| 🚜 Productor familiar | [B04](curriculo/bloques/B04.md), [B11](curriculo/bloques/B11.md), [B15–B20](curriculo/bloques/B15.md) y tu rubro |
| 🎓 Estudiante de agronomía | [B04](curriculo/bloques/B04.md) → [B34](curriculo/bloques/B34.md) como base |
| 💻 AgTech, datos e IA | [B38–B43](curriculo/bloques/B38.md) con fundamentos de [B09](curriculo/bloques/B09.md) |
| 🏛️ Gestión pública | [B54–B60](curriculo/bloques/B54.md) |

## 🧱 Cómo será cada unidad

![Ciclo de vida de una unidad: planificada, borrador, en revisión y verificada](assets/ciclo-unidad.svg)

Cada clase seguirá el [estándar pedagógico](documentacion/ESTANDAR-PEDAGOGICO.md) y la [plantilla](documentacion/PLANTILLA-UNIDAD.md): objetivos observables, prerrequisitos por ID, desarrollo escalonado, caso chileno, visuales con texto alternativo, prácticas con y sin terreno, fórmulas con unidades, evaluación con rúbrica, glosario dual, seguridad y límites, fuentes verificadas y navegación. Las clases infantiles separan el material breve para el niño de la guía docente.

## 📊 Estado honesto

![Estado del desarrollo calculado desde los archivos reales](assets/estado.svg)

| Elemento | Estado |
|---|---|
| Malla: 64 bloques y 1.500 títulos únicos | ✅ Diseñada y validada |
| Catálogo JSON/CSV con IDs estables | ✅ Publicado (fuente de verdad) |
| 25 rutas formativas por bloques | ✅ Diseñadas · microitinerarios por ID pendientes |
| Estándar, plantilla, fuentes iniciales | ✅ Definidos |
| 64 introducciones de bloque (≥ 5.000 palabras c/u) | ⏳ Por redactar |
| 1.500 clases (≥ 5.000 palabras c/u) | ⏳ Por redactar |
| Revisión experta agronómica, jurídica y didáctica | ⏳ Pendiente; no se simula |

Meta de la edición: **más de 7.820.000 palabras educativas netas** (7.500.000 en clases + 320.000 en introducciones), además de material suplementario. Prioridad de la primera entrega: B01, B02, B03, B18 y B57 ([plan de ejecución](documentacion/PLAN-DE-EJECUCION.md)).

## ⚙️ Uso y validación

Solo requiere Python 3.10 o superior, sin dependencias externas.

```bash
git clone https://github.com/vladimiracunadev-create/integral-agriculture-and-agrofood-systems-program.git
cd integral-agriculture-and-agrofood-systems-program
python herramientas/validar_curriculo.py               # estructura del catálogo: debe pasar
python herramientas/verificar_repositorio.py           # cifras, enlaces, SVG y derivados: debe pasar
python herramientas/validar_curriculo.py --publicacion # publicación total: DEBE FALLAR mientras haya unidades pendientes
```

| Herramienta | Qué comprueba |
|---|---|
| [validar_curriculo.py](herramientas/validar_curriculo.py) | 64 bloques, 1.500 clases, IDs y títulos únicos, orden local, mínimos de 5.000 palabras y secciones obligatorias |
| [verificar_repositorio.py](herramientas/verificar_repositorio.py) | Coherencia catálogo ↔ CSV ↔ malla ↔ bloques ↔ README, enlaces locales, SVG válidos y accesibles |
| [generar_visuales.py](herramientas/generar_visuales.py) | Genera las figuras desde el catálogo; `--verificar` falla si alguna quedó desactualizada |
| [generar_catalogo.py](herramientas/generar_catalogo.py) | Creó el catálogo inicial desde `temario-base.txt`; **no se vuelve a ejecutar** para no renumerar IDs publicados |

La integración continua ([validacion.yml](.github/workflows/validacion.yml)) ejecuta todo lo anterior en cada push y pull request, y confirma que el modo publicación siga fallando mientras falten unidades. La validación automática es necesaria, no suficiente: no sustituye la revisión agronómica, jurídica, editorial ni didáctica.

## 🗂️ Estructura del repositorio

![Arquitectura de datos: temario base, catálogo, derivados y validación](assets/arquitectura.svg)

```text
.
├── README.md · AGENTS.md · PROMPT-MAESTRO.md
├── curriculo/
│   ├── catalogo.json          # fuente de verdad: bloques, clases, IDs, estados
│   ├── catalogo.csv           # misma información en tabla
│   ├── MALLA-CURRICULAR.md    # índice de los 64 bloques
│   ├── bloques/Bxx.md         # índice navegable de cada bloque
│   └── temario-base.txt       # fotografía de partida (no se regenera)
├── documentacion/             # empieza aquí, rutas, estándar, plantilla, plan, FAQ, límites
├── fuentes/FUENTES.md         # registro inicial y política de evidencia
├── herramientas/              # validadores y generadores (Python estándar)
├── assets/                    # figuras SVG generadas desde el catálogo
├── contenido/Bxx/             # (futuro) INTRODUCCION.md y Bxx-Cnnn.md
└── .github/                   # CI, plantillas de issues y pull requests
```

## 🌾 Principios

- **Educación universal y accesible:** rutas infantiles, escolares, domésticas, técnicas y profesionales, incluidas personas sin acceso a predio.
- **Agricultura como sistema completo:** suelo, agua, plantas, ganadería, maquinaria, automatización, mercados, distribución, legislación, seguridad y resiliencia.
- **Chile como territorio de aplicación;** experiencias internacionales contextualizadas, nunca trasplantadas sin adaptación.
- **Estabilidad de referencias:** no hay numeración global; al insertar una clase se conserva cada ID y solo cambia el orden visible dentro del bloque.
- **Límites claros:** aprendizaje autónomo no equivale a autorizaciones sanitarias, títulos profesionales, licencias de operación ni permisos legales.
- **Bajo consumo y offline-first:** materiales livianos, alternativas sin conectividad para proyectos rurales.
- Contenido **original, verificable, seguro, inclusivo y actualizado**.

## 📚 Documentación

| Documento | Para qué sirve |
|---|---|
| [Empieza aquí](documentacion/EMPIEZA-AQUI.md) | Orientación en cinco minutos según tu perfil |
| [Índice de documentación](documentacion/README.md) | Mapa de todos los documentos |
| [Rutas formativas](documentacion/RUTAS-FORMATIVAS.md) | 25 itinerarios por edad, interés u oficio |
| [Estándar pedagógico](documentacion/ESTANDAR-PEDAGOGICO.md) | Extensión, componentes, visuales, cálculos, evaluación |
| [Plantilla de unidad](documentacion/PLANTILLA-UNIDAD.md) | Estructura obligatoria de clases e introducciones |
| [Plan de ejecución](documentacion/PLAN-DE-EJECUCION.md) | Orden de desarrollo y controles de cambio |
| [Seguridad y límites](documentacion/SEGURIDAD-Y-LIMITES.md) | Riesgos, infancia, normativa y cuándo acudir a un profesional |
| [Preguntas frecuentes](documentacion/PREGUNTAS-FRECUENTES.md) | Dudas habituales |
| [Fuentes](fuentes/FUENTES.md) | Fuentes iniciales verificadas y ficha de fuente por clase |
| [Roadmap](ROADMAP.md) · [Cambios](CHANGELOG.md) | Hacia dónde va y qué cambió |
| [Contribuir](CONTRIBUTING.md) · [Conducta](CODE_OF_CONDUCT.md) · [Seguridad](SECURITY.md) · [Soporte](SUPPORT.md) | Participación |

## 📄 Licencia y cita

- **Contenido educativo** (textos, malla, rutas, figuras): [CC BY-NC-SA 4.0](LICENSE-CONTENT.md).
- **Código** (herramientas y CI): [MIT](LICENSE).
- Para citar el programa usa [CITATION.cff](CITATION.cff) o el botón *Cite this repository* de GitHub.

<div align="center">

Hecho en Chile 🇨🇱 · Vladimir Acuña · 2026

</div>
