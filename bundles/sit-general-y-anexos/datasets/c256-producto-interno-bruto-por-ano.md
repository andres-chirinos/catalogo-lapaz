---
type: Dataset
title: PRODUCTO INTERNO BRUTO POR AÑO
description: 'BOLIVIA: PRODUCTO INTERNO BRUTO POR AÑO, 2010 - 2021 (p) ((En bolivianos, dólares americanos
  y porcentaje)). Fuente: Instituto Nacional de Estadística.'
resource: /nodes/c256-producto-interno-bruto-por-ano/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c256-producto-interno-bruto-por-ano/datapackage.yaml
  title: Contrato Frictionless Data Package de PRODUCTO INTERNO BRUTO POR AÑO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=256&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=256
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c256-producto-interno-bruto-por-ano/datapackage.yaml
    sha256: 40f95fe67f2ef15321ce48b0039991d54cd8b1368f2d8797b33e9cfb17b6c915
  distributions:
  - path: /nodes/c256-producto-interno-bruto-por-ano/data.csv
    sha256: 078563d2a1fd114d82ee5cebb82e4167b5239f3ff84ddf5191772a96095df40a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
---

# PRODUCTO INTERNO BRUTO POR AÑO

BOLIVIA: PRODUCTO INTERNO BRUTO POR AÑO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `256` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística
- **Unidad de medida:** (En bolivianos, dólares americanos y porcentaje)
- **Última actualización SIT:** `2025-08-14T16:15:40.570Z`
- **Registros extraídos:** 210 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c256-producto-interno-bruto-por-ano/datapackage.yaml) y [`data.csv`](../nodes/c256-producto-interno-bruto-por-ano/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) A partir del año 2012 se actualizó en función a las proyecciones de la población, revisión 2020

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c256-producto-interno-bruto-por-ano/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=256&o=c`, API `GET cuadro/256`).
