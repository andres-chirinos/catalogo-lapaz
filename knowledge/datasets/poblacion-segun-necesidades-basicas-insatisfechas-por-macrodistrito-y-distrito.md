---
type: Dataset
title: POBLACION SEGUN NECESIDADES BASICAS INSATISFECHAS POR MACRODISTRITO Y DISTRITO, 2018, 2024
description: En 2024 la población según necesidades básicas insatisfechas en el municipio de La Paz alcanzó
  un 57%.
resource: /nodes/poblacion-segun-necesidades-basicas-insatisfechas-por-macrodistrito-y-distrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/poblacion-segun-necesidades-basicas-insatisfechas-por-macrodistrito-y-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de POBLACION SEGUN NECESIDADES BASICAS INSATISFECHAS POR MACRODISTRITO
    Y DISTRITO, 2018, 2024
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=138)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F138.csv
  title: Espejo histórico en Kaggle (datasets/138.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2024-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/poblacion-segun-necesidades-basicas-insatisfechas-por-macrodistrito-y-distrito/datapackage.yaml
    sha256: 3a0f3c7f18da4fe6b5ecee7b292f889ceab689da4ca8a3a7b5223986503fc0a0
  distributions:
  - path: /nodes/poblacion-segun-necesidades-basicas-insatisfechas-por-macrodistrito-y-distrito/data.csv
    sha256: 0669e6a2102bfabf6902055e0a2aae10148f7aa4ee4d4671ececd85318f3efa2
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/138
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

# POBLACION SEGUN NECESIDADES BASICAS INSATISFECHAS POR MACRODISTRITO Y DISTRITO, 2018, 2024

En 2024 la población según necesidades básicas insatisfechas en el municipio de La Paz alcanzó un 57%.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Demografía, Población y Economía
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal ODS 2018
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=138` (última actualización SIT: `2025-07-23T17:36:58.821Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=227` (Capítulo 2).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/poblacion-segun-necesidades-basicas-insatisfechas-por-macrodistrito-y-distrito/datapackage.yaml) y [`data.csv`](../nodes/poblacion-segun-necesidades-basicas-insatisfechas-por-macrodistrito-y-distrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/poblacion-segun-necesidades-basicas-insatisfechas-por-macrodistrito-y-distrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=138`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/138.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
