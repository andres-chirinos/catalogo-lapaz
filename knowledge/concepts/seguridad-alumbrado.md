---
type: Concept
title: Seguridad Ciudadana y Alumbrado Público
description: Red de Estaciones Policiales Integrales (EPIs), módulos barriales y modernización de luminarias
  públicas.
tags:
- concepto
- seguridad-ciudadana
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
    ref: http://www.wikidata.org/entity/Q35535
  - predicate: skos:exactMatch
    ref: https://schema.org/GovernmentService
---

# Seguridad Ciudadana y Alumbrado Público

> Red de Estaciones Policiales Integrales (EPIs), módulos barriales y modernización de luminarias públicas.

## Resumen Ejecutivo de la Situación Municipal

La infraestructura de seguridad municipal articula una red de 104 Estaciones Policiales Integrales (EPIs) y módulos de vigilancia ciudadana, de los cuales 53 se encuentran en plena operación y 50 en etapas de acondicionamiento y refacción, albergando a 1.122 efectivos policiales comisionados. Paralelamente, la Unidad de Alumbrado Público ejecuta más de 13.000 mantenimientos correctivos y preventivos al año, expandiendo nuevos puntos de iluminación LED en barrios periféricos para erradicar puntos ciegos de riesgo delictivo.

### Diagnóstico de la Situación General en el Municipio

1. **Estado de las Infraestructuras:** De las 104 instalaciones policiales inspeccionadas, 94 presentan condición regular y requieren mejoras en sanitarios, celdas y comunicaciones.
2. **Eficiencia Energética en Alumbrado:** La migración paulatina de lámparas de vapor de sodio a tecnología LED ha reducido el consumo eléctrico municipal en más del 20% en avenidas principales.
3. **Distribución de Cobertura:** El Macrodistrito Sur y Periférica concentran la mayor adición de nuevos puntos de luminarias debido al crecimiento de urbanizaciones y accesos viales.

## Enlace con el Catálogo Maestro Soberano

Cruza con estadísticas de seguridad ciudadana y gasto gubernamental del INE en Datos Bolivia.

Para consultar este concepto a través del SDK o CLI de DataMesh de forma federada:

```bash
# Consultar microdatos municipales del concepto
datamesh sql "SELECT * FROM 'https://datosbolivia.github.io/lapaz/raw/nodes/aprobacion-de-permisos-de-construccion-segun-macrodistrito/data.csv' LIMIT 10"
```

---

*Concepto de dominio alineado al Portal Estadístico del Municipio de La Paz.*[^sit-portal]

[^sit-portal]: Portal Estadístico del Municipio de La Paz (GAMLP).
