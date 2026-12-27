---
type: Concept
title: Demografía, Empleo y Pobreza Urbana
description: Estructura etaria, comercio en vía pública, líneas de pobreza y necesidades básicas insatisfechas.
tags:
- concepto
- demografia-y-economia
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
    ref: http://www.wikidata.org/entity/Q33829
  - predicate: skos:exactMatch
    ref: https://schema.org/QuantitativeValue
---

# Demografía, Empleo y Pobreza Urbana

> Estructura etaria, comercio en vía pública, líneas de pobreza y necesidades básicas insatisfechas.

## Resumen Ejecutivo de la Situación Municipal

La población del Municipio de La Paz ronda el millón de habitantes con una transición demográfica caracterizada por una reducción de la tasa de dependencia infantil y un incremento de la población activa. El sector terciario lidera la ocupación económica: la venta y reparación concentra el 25.5% del empleo, con más de 26.000 gremiales registrados en vía pública (donde 22.000 son mujeres trabajadoras). La línea de pobreza urbana en La Paz se sitúa en Bs 1.092 por persona al mes, mientras que la línea de extrema pobreza alcanza Bs 532.9.

### Diagnóstico de la Situación General en el Municipio

1. **Feminización del Comercio Informal:** Más del 84% de las patentes y asentamientos de comerciantes minoristas en ferias y vías públicas corresponden a mujeres jefas de hogar.
2. **Vulnerabilidad por NBI en Laderas:** Aunque el municipio exhibe mejores coberturas de servicios que el promedio nacional, distritos periurbanos de Periférica y San Antonio presentan carencias en calidad de vivienda y gas domiciliario.
3. **Aporte al PIB Departamental:** La economía paceña combina administración pública, servicios financieros y comercio formal en el centro y sur, con un dinamismo ferial artesanal e informal en Max Paredes.

## Enlace con el Catálogo Maestro Soberano

Cruza directamente con el PIB Departamental y la Encuesta de Hogares del INE en el catálogo maestro Datos Bolivia.

Para consultar este concepto a través del SDK o CLI de DataMesh de forma federada:

```bash
# Consultar microdatos municipales del concepto
datamesh sql "SELECT * FROM 'https://datosbolivia.github.io/lapaz/raw/nodes/aprobacion-de-permisos-de-construccion-segun-macrodistrito/data.csv' LIMIT 10"
```

---

*Concepto de dominio alineado al Portal Estadístico del Municipio de La Paz.*[^sit-portal]

[^sit-portal]: Portal Estadístico del Municipio de La Paz (GAMLP).
