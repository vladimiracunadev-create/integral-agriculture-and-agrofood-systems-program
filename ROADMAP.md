# Hoja de ruta

El avance se mide en **unidades verificadas** sobre el total del catálogo vigente (hoy 2.115: 2.044 clases + 71 introducciones) y en palabras educativas netas revisadas, nunca en archivos creados.

| Fase | Alcance | Criterio de salida | Estado |
|---|---|---|---|
| 0 · Diseño | Malla, catálogo, rutas, estándar, fuentes iniciales, herramientas, CI | Validador estructural en verde | ✅ v0.1.0 |
| 0b · Ampliación A01 | +5 bloques (B65–B69), +469 clases, reordenamiento de seguridad | Aprobación del titular | ✅ Malla aprobada |
| 0c · Ampliación A02 | B70 Nutrición humana, alimentos y salud (+32 clases) | Aprobación del titular | ✅ Malla aprobada |
| 0d · Ampliación A03 | Marco legal por etapas: 21 clases en sus bloques y B71 (+22); caso río Mapocho 2026 | Aprobación del titular | 🔎 En revisión |
| 1 · Primera entrega prioritaria | B01 infancia, B02 autocultivo, B03 huertos, B18 calidad hídrica, B57 emergencias | Introducción y clases verificadas por bloque completo | ⏳ |
| 2 · Fundamentos | B04–B20, B67, B68 y glosarios de base | Prerrequisitos disponibles para bloques técnicos | ⏳ |
| 3 · Sistemas productivos | B21–B34, B65, B69 | Bloques completos con casos chilenos | ⏳ |
| 4 · Ingeniería y AgTech | B35–B45 | Laboratorios reproducibles y offline-first | ⏳ |
| 5 · Alimentos, nutrición y mercados | B46–B50, B70 | Datos reales con fuente y fecha | ⏳ |
| 6 · Gestión y normativa | B51–B56, B71 | Normas citadas en versión consolidada y fecha | ⏳ |
| 7 · Resiliencia y proyectos | B57–B64, B66 | Proyectos integradores y portafolios | ⏳ |
| 8 · Publicación total | Todas las unidades del catálogo | `validar_curriculo.py --publicacion` en verde | ⏳ |

## Transversal

- Nuevas auditorías (A02…) solo con brechas justificadas y revisión de dependencias.

- Microitinerarios por ID de clase para cada una de las 31 rutas.
- Glosario por bloque y glosario global deduplicado.
- Revisión humana especializada (agronómica, jurídica, sanitaria, didáctica) registrada sin inventar revisores.
- Actualización anual de fuentes e inmediata ante cambios normativos, sanitarios o emergencias verificadas.
- Sitio estático liviano cuando exista contenido redactado que lo justifique.
