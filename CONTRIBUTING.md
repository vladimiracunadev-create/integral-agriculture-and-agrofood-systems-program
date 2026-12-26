# Cómo contribuir

Gracias por querer mejorar este programa. Antes de proponer cambios lee [AGENTS.md](AGENTS.md), el [estándar pedagógico](documentacion/ESTANDAR-PEDAGOGICO.md), la [plantilla](documentacion/PLANTILLA-UNIDAD.md) y la [política de fuentes](fuentes/FUENTES.md).

## Tipos de aporte

| Aporte | Cómo |
|---|---|
| Error en un título, ruta o documento | Issue con la plantilla *Corrección* |
| Fuente oficial nueva o desactualizada | Issue con la plantilla *Fuente* (URL, organismo, fecha, jurisdicción) |
| Propuesta curricular (nueva clase, cambio de alcance) | Issue con la plantilla *Propuesta curricular* y justificación pedagógica |
| Redacción de una unidad | Pull request de **una unidad o lote pequeño** siguiendo la plantilla |

## Reglas clave

1. **Numeración consecutiva.** Bloques y clases se numeran en orden de estudio; si insertas algo en medio, `aplicar_ampliacion.py` renumera lo que sigue y registra la equivalencia en `curriculo/migraciones/`. No renumeres a mano.
2. **Las clases nuevas entran por una ampliación registrada** (`curriculo/ampliaciones/Axx-*.json`, con justificación por bloque) que se aplica con `python herramientas/aplicar_ampliacion.py`. Luego `python herramientas/construir_derivados.py` y `python herramientas/generar_visuales.py` actualizan CSV, malla, índices, README y figuras; revisa a mano rutas y documentos.
3. **Nada inventado:** fuentes primarias con fecha de consulta; datos sintéticos rotulados como tales.
4. **Seguridad:** sin dosis, tratamientos ni instrucciones peligrosas improvisadas; infancia siempre con supervisión y sin tareas riesgosas.
5. **No marques una unidad como `verificada`** sin revisión registrada; la extensión no basta.
6. **No uses `generar_catalogo.py`** para rehacer el catálogo: renumeraría IDs.
7. **Glosarios:** se edita solo `data/glosario/` y `data/glosario-extra/` (un término por objeto, con versión simple, técnica y bloques reales); las páginas de `documentacion/GLOSARIO*.md` y `documentacion/glosarios/` se generan. `python herramientas/glosarios.py --validar` rechaza repetidos, campos vacíos, bloques inexistentes, dosis y números de ley.

## Antes de abrir el pull request

```bash
python herramientas/validar_curriculo.py
python herramientas/construir_derivados.py --verificar
python herramientas/generar_visuales.py --verificar
python herramientas/verificar_repositorio.py
```

Los cuatro deben terminar sin errores. La CI repetirá estas comprobaciones.

## Estilo

- Español de Chile, claro y formal; definiciones simples y técnicas.
- Unidades del SI y agrícolas habituales (ha, kg/ha, m³, L/s, CLP) con conversión explícita.
- Figuras con texto alternativo, leyenda, unidades y fuente.

Al contribuir aceptas que tu aporte se publique bajo las licencias del repositorio ([contenido](LICENSE-CONTENT.md), [código](LICENSE)) y te comprometes con el [código de conducta](CODE_OF_CONDUCT.md).
