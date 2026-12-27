---
type: Dataset
title: POBLACION SEGUN MACRODISTRITO Y DISTRITO, 1992, 2001,2025
description: En 2025, se proyecta que la población en el municipio de La Paz supere el millón de habitantes;
  Max Paredes es el macrodistrito con mayor población (206.865) seguido por Periférica (199.467).
resource: /nodes/poblacion-segun-macrodistrito-y-distrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/poblacion-segun-macrodistrito-y-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de POBLACION SEGUN MACRODISTRITO Y DISTRITO, 1992, 2001,2025
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=156)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F156.csv
  title: Espejo histórico en Kaggle (datasets/156.csv)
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
    path: /nodes/poblacion-segun-macrodistrito-y-distrito/datapackage.yaml
    sha256: 75f166d78469a374b391c75479f3121546c07032426d5e37cbbba3214a3d2b4e
  distributions:
  - path: /nodes/poblacion-segun-macrodistrito-y-distrito/data.csv
    sha256: 92cd2ac9b9f586f1877d8baf251860b28c7755c32c5fc63b05a3dfe6b6beb64a
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/156
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# POBLACION SEGUN MACRODISTRITO Y DISTRITO, 1992, 2001,2025

En 2025, se proyecta que la población en el municipio de La Paz supere el millón de habitantes; Max Paredes es el macrodistrito con mayor población (206.865) seguido por Periférica (199.467).[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Demografía, Población y Economía
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=156` (última actualización SIT: `2025-07-23T18:06:54.828Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=221` (Capítulo 2).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/poblacion-segun-macrodistrito-y-distrito/datapackage.yaml) y [`data.csv`](../nodes/poblacion-segun-macrodistrito-y-distrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/poblacion-segun-macrodistrito-y-distrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=156`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/156.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
