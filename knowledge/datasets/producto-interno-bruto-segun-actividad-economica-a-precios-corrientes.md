---
type: Dataset
title: PRODUCTO INTERNO BRUTO, SEGUN ACTIVIDAD ECONOMICA A PRECIOS CORRIENTES, 2010 - 2023(p)
description: En 2023, el Producto Interno Bruto a precios corrientes del Departamento de La Paz.
resource: /nodes/producto-interno-bruto-segun-actividad-economica-a-precios-corrientes/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/producto-interno-bruto-segun-actividad-economica-a-precios-corrientes/datapackage.yaml
  title: Contrato Frictionless Data Package de PRODUCTO INTERNO BRUTO, SEGUN ACTIVIDAD ECONOMICA A PRECIOS
    CORRIENTES, 2010 - 2023(p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=136)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F136.csv
  title: Espejo histórico en Kaggle (datasets/136.csv)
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
      end: '2023-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/producto-interno-bruto-segun-actividad-economica-a-precios-corrientes/datapackage.yaml
    sha256: a4e429266383692a5a31bb33c0f2ac79d4c5d02a2fe211f4508fa51ea489e33c
  distributions:
  - path: /nodes/producto-interno-bruto-segun-actividad-economica-a-precios-corrientes/data.csv
    sha256: 610b1207deff343776f5bd64385d0be5afbb71625fdda023a01e7bb2f14213a7
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/136
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# PRODUCTO INTERNO BRUTO, SEGUN ACTIVIDAD ECONOMICA A PRECIOS CORRIENTES, 2010 - 2023(p)

En 2023, el Producto Interno Bruto a precios corrientes del Departamento de La Paz.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Demografía, Población y Economía
- **Entidad custodia / fuente:** Instituto Nacional de Estadística
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=136` (última actualización SIT: `2025-07-23T17:40:25.981Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=255` (Capítulo 2).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/producto-interno-bruto-segun-actividad-economica-a-precios-corrientes/datapackage.yaml) y [`data.csv`](../nodes/producto-interno-bruto-segun-actividad-economica-a-precios-corrientes/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/producto-interno-bruto-segun-actividad-economica-a-precios-corrientes/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=136`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/136.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
