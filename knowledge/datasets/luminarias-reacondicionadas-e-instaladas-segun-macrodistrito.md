---
type: Dataset
title: LUMINARIAS REACONDICIONADAS E INSTALADAS SEGUN MACRODISTRITO, 2010-2024 (p)
description: en 2024, se reacondicionaron e instalaron 683 luminarias en el Macrodistrito de La Paz, siendo
  el Macrodistrito Sur el que concentra la mayor cantidad (223), seguido por Periférica (120)
resource: /nodes/luminarias-reacondicionadas-e-instaladas-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/luminarias-reacondicionadas-e-instaladas-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de LUMINARIAS REACONDICIONADAS E INSTALADAS SEGUN MACRODISTRITO,
    2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=180)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F180.csv
  title: Espejo histórico en Kaggle (datasets/180.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/luminarias-reacondicionadas-e-instaladas-segun-macrodistrito/datapackage.yaml
    sha256: 7e728c7b44192be3cf1d05a8ad2af8993fb657ae26f6db9be081dfc7baac1527
  distributions:
  - path: /nodes/luminarias-reacondicionadas-e-instaladas-segun-macrodistrito/data.csv
    sha256: 3ef499f9d6b5619b8de5894692fa9b5f0e272e18ceabb5ebe4cfa6c3a9ea369f
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/180
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: skos:broader
    path: /concepts/seguridad-alumbrado.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# LUMINARIAS REACONDICIONADAS E INSTALADAS SEGUN MACRODISTRITO, 2010-2024 (p)

en 2024, se reacondicionaron e instalaron 683 luminarias en el Macrodistrito de La Paz, siendo el Macrodistrito Sur el que concentra la mayor cantidad (223), seguido por Periférica (120)[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Seguridad Ciudadana y Alumbrado Público
- **Entidad custodia / fuente:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=180` (última actualización SIT: `2025-07-23T20:49:31.156Z`).[^sit-datos-abiertos]
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/luminarias-reacondicionadas-e-instaladas-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/luminarias-reacondicionadas-e-instaladas-segun-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/luminarias-reacondicionadas-e-instaladas-segun-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=180`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/180.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
