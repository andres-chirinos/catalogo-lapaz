---
type: Dataset
title: TASA DE DEPENDENCIA DEMOGRÁFICA (1) SEGUN MACRODISTRITO Y DISTRITO, 1992,2001,2023
description: La tasa de dependencia demográfica del municipio de La Paz según macrodistrito y distrito
  para el año 2023 alcanzó 46,1%
resource: /nodes/tasa-de-dependencia-demografica-segun-macrodistrito-y-distrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/tasa-de-dependencia-demografica-segun-macrodistrito-y-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de TASA DE DEPENDENCIA DEMOGRÁFICA (1) SEGUN MACRODISTRITO
    Y DISTRITO, 1992,2001,2023
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=108)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F108.csv
  title: Espejo histórico en Kaggle (datasets/108.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2001-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/tasa-de-dependencia-demografica-segun-macrodistrito-y-distrito/datapackage.yaml
    sha256: 97a12505a020f7a43754b4ff08c7a33930c0cb2d2c5b481485428eddd2df78ff
  distributions:
  - path: /nodes/tasa-de-dependencia-demografica-segun-macrodistrito-y-distrito/data.csv
    sha256: 929d7d86a6ce394f610864305593f89a6d0f9436be4890ea6cddb345bc9f914e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
---

# TASA DE DEPENDENCIA DEMOGRÁFICA (1) SEGUN MACRODISTRITO Y DISTRITO, 1992,2001,2023

La tasa de dependencia demográfica del municipio de La Paz según macrodistrito y distrito para el año 2023 alcanzó 46,1%[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Demografía, Población y Economía
- **Entidad custodia / fuente:** Instituto Nacional de Estadística - Censo Nacional de Población y Vivienda 2001, Secretaría Municipal de Planificación - Encuesta Municipal ODS – 2018
- **Frecuencia de actualización:** Anual
- **ID histórico en SIT / Kaggle:** `dab_id=108`.[^sit-datos-abiertos][^kaggle-mirror]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=223` (Capítulo 2).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/tasa-de-dependencia-demografica-segun-macrodistrito-y-distrito/datapackage.yaml) y [`data.csv`](../nodes/tasa-de-dependencia-demografica-segun-macrodistrito-y-distrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/tasa-de-dependencia-demografica-segun-macrodistrito-y-distrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=108`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/108.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
