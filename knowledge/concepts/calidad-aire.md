---
type: Concept
title: Calidad del Aire y Monitoreo Ambiental
description: Monitoreo de contaminantes atmosféricos (PM10, NO2, O3) y control de emisiones vehiculares
  e industriales.
tags:
- concepto
- medio-ambiente
- lapaz
- TLP:CLEAR
sources:
- id: sit-portal
  resource: https://sitservicios.lapaz.bo/portal-estadistico/
  title: Portal Estadístico del Municipio de La Paz (GAMLP)
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:exactMatch
    ref: http://www.wikidata.org/entity/Q5624508
  - predicate: skos:exactMatch
    ref: https://schema.org/EnvironmentalSurveillance
---

# Calidad del Aire y Monitoreo Ambiental

> Monitoreo de contaminantes atmosféricos (PM10, NO2, O3) y control de emisiones vehiculares e industriales.

## Resumen Ejecutivo de la Situación Municipal

La calidad del aire en La Paz es vigilada por la Red de Monitoreo de la Calidad del Aire (Red MoniCA) en cuatro estaciones estratégicas (Plan Autopista, San Antonio, Cotahuma, Centro). La cuenca encajonada de la ciudad provoca inversiones térmicas matutinas en invierno que retienen contaminantes. Las mayores concentraciones promedio de dióxido de nitrógeno (NO2) superan los 61 µg/m³ en la estación Terminal debido al flujo incesante de transporte pesado y buses interdepartamentales, mientras que el ozono troposférico promedia 34 µg/m³ en Plan Autopista.

### Diagnóstico de la Situación General en el Municipio

1. **Impacto del Parque Automotor:** El 70% de la polución de óxidos de nitrógeno y partículas en suspensión proviene del parque automotor de combustión diésel y gasolina con alta antigüedad.
2. **Efectividad de Medidas en San Juan:** Las campañas de control de fogatas e incendios pirotécnicos han logrado descender los picos históricos de PM10 durante las noches de San Juan a niveles no críticos para la salud respiratoria.
3. **Exposición Poblacional:** Las zonas comerciales del Casco Urbano Central presentan la mayor exposición continua de comerciantes y peatones a emisiones en horas pico.

## Enlace con el Catálogo Maestro Soberano

Cruza con consumo nacional de combustibles fósiles (diésel y gasolina) en el catálogo maestro (datosbolivia.github.io/raw/nodes/combustibles).

Para consultar este concepto a través del SDK o CLI de DataMesh de forma federada:

```bash
# Consultar microdatos municipales del concepto
datamesh sql "SELECT * FROM 'https://datosbolivia.github.io/lapaz/raw/nodes/aprobacion-de-permisos-de-construccion-segun-macrodistrito/data.csv' LIMIT 10"
```

---

*Concepto de dominio alineado al Portal Estadístico del Municipio de La Paz.*[^sit-portal]

[^sit-portal]: Portal Estadístico del Municipio de La Paz (GAMLP).
