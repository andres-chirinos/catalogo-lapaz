---
type: Dataset
title: PRINCIPALES MIRADORES TURÍSTICOS DEL MUNICIPIO, 2024 (p)
description: Los miradores más importantes del Municipio de La Paz y sus direcciones.
resource: /nodes/principales-miradores-turisticos-del-municipio/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/principales-miradores-turisticos-del-municipio/datapackage.yaml
  title: Contrato Frictionless Data Package de PRINCIPALES MIRADORES TURÍSTICOS DEL MUNICIPIO, 2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=165)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F165.csv
  title: Espejo histórico en Kaggle (datasets/165.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2024-01-01'
      end: '2024-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/principales-miradores-turisticos-del-municipio/datapackage.yaml
    sha256: 9c2ea6943b33ad184790e373e4b269107f220a6b5f4c5a73caef4e9583a48967
  distributions:
  - path: /nodes/principales-miradores-turisticos-del-municipio/data.csv
    sha256: a49c9ddfe123465b2a1befb2f9a159dde13b5b9fea57a8f417e7fc105eecae43
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/165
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

# PRINCIPALES MIRADORES TURÍSTICOS DEL MUNICIPIO, 2024 (p)

Los miradores más importantes del Municipio de La Paz y sus direcciones.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Culturas, Museos y Turismo
- **Entidad custodia / fuente:** Secretaría Municipal de Culturas y Turismo - Dirección de Turismo y Espacios Culturales
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=165` (última actualización SIT: `2025-07-23T15:39:59.732Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=49` (Capítulo 4).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/principales-miradores-turisticos-del-municipio/datapackage.yaml) y [`data.csv`](../nodes/principales-miradores-turisticos-del-municipio/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/principales-miradores-turisticos-del-municipio/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=165`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/165.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
