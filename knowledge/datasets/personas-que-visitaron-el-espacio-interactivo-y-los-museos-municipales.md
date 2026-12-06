---
type: Dataset
title: PERSONAS QUE VISITARON EL ESPACIO INTERACTIVO Y LOS MUSEOS MUNICIPALES (1), 2010-2024 (p)
description: En 2013 más de 201 mil personas visitaron espacios interactivos y museos municipales y en
  2024 esta cantidad se redujo llegando a cerca de 165 mil personas.
resource: /nodes/personas-que-visitaron-el-espacio-interactivo-y-los-museos-municipales/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/personas-que-visitaron-el-espacio-interactivo-y-los-museos-municipales/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS QUE VISITARON EL ESPACIO INTERACTIVO Y LOS MUSEOS
    MUNICIPALES (1), 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=159)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F159.csv
  title: Espejo histórico en Kaggle (datasets/159.csv)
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
    path: /nodes/personas-que-visitaron-el-espacio-interactivo-y-los-museos-municipales/datapackage.yaml
    sha256: bad9157a05ef9c6ce315237189b78dc4dea8948e74ae6f3b3da96294947caf21
  distributions:
  - path: /nodes/personas-que-visitaron-el-espacio-interactivo-y-los-museos-municipales/data.csv
    sha256: 6956b14befbbac37a0aa79509ac80a906f47001b94c2a8be5b5d817557a3aa73
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/159
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# PERSONAS QUE VISITARON EL ESPACIO INTERACTIVO Y LOS MUSEOS MUNICIPALES (1), 2010-2024 (p)

En 2013 más de 201 mil personas visitaron espacios interactivos y museos municipales y en 2024 esta cantidad se redujo llegando a cerca de 165 mil personas.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Culturas, Museos y Turismo
- **Entidad custodia / fuente:** Secretaría Municipal de Culturas y Turismo - Dirección de Turismo
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=159` (última actualización SIT: `2025-07-28T20:33:23.603Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=414` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/personas-que-visitaron-el-espacio-interactivo-y-los-museos-municipales/datapackage.yaml) y [`data.csv`](../nodes/personas-que-visitaron-el-espacio-interactivo-y-los-museos-municipales/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/personas-que-visitaron-el-espacio-interactivo-y-los-museos-municipales/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=159`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/159.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
