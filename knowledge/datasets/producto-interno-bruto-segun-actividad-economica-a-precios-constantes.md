---
type: Dataset
title: PRODUCTO INTERNO BRUTO, SEGUN ACTIVIDAD ECONOMICA A PRECIOS CONSTANTES, 2010 - 2023 (p)
description: En 2023, el Producto Interno Bruto a precios constantes del departamento de la Paz alcanzó
  12.5 mil millones de bolivianos.
resource: /nodes/producto-interno-bruto-segun-actividad-economica-a-precios-constantes/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/producto-interno-bruto-segun-actividad-economica-a-precios-constantes/datapackage.yaml
  title: Contrato Frictionless Data Package de PRODUCTO INTERNO BRUTO, SEGUN ACTIVIDAD ECONOMICA A PRECIOS
    CONSTANTES, 2010 - 2023 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=137)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F137.csv
  title: Espejo histórico en Kaggle (datasets/137.csv)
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
    path: /nodes/producto-interno-bruto-segun-actividad-economica-a-precios-constantes/datapackage.yaml
    sha256: a70847b9b1a1db7e5f243211c4554626e431960f870b9e9588c20cd9c7c2a4e1
  distributions:
  - path: /nodes/producto-interno-bruto-segun-actividad-economica-a-precios-constantes/data.csv
    sha256: 261644f071e1d770137c072f7404617d6b7bab5aab7bac4bc8908a0faeb81937
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/137
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# PRODUCTO INTERNO BRUTO, SEGUN ACTIVIDAD ECONOMICA A PRECIOS CONSTANTES, 2010 - 2023 (p)

En 2023, el Producto Interno Bruto a precios constantes del departamento de la Paz alcanzó 12.5 mil millones de bolivianos.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Demografía, Población y Economía
- **Entidad custodia / fuente:** Instituto Nacional de Estadística
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=137` (última actualización SIT: `2025-07-23T17:38:30.245Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=254` (Capítulo 2).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/producto-interno-bruto-segun-actividad-economica-a-precios-constantes/datapackage.yaml) y [`data.csv`](../nodes/producto-interno-bruto-segun-actividad-economica-a-precios-constantes/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/producto-interno-bruto-segun-actividad-economica-a-precios-constantes/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=137`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/137.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
