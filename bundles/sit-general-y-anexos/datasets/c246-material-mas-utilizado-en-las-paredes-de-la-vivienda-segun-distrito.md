---
type: Dataset
title: MATERIAL MÁS UTILIZADO EN LAS PAREDES DE LA VIVIENDA SEGÚN DISTRITO
description: 'MATERIAL MÁS UTILIZADO EN LAS PAREDES DE LA VIVIENDA SEGÚN DISTRITO ((En porcentaje)). Fuente:
  Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001 - Secretaría Municipal
  de Planificación. Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c246-material-mas-utilizado-en-las-paredes-de-la-vivienda-segun-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c246-material-mas-utilizado-en-las-paredes-de-la-vivienda-segun-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de MATERIAL MÁS UTILIZADO EN LAS PAREDES DE LA VIVIENDA SEGÚN
    DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=246&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=246
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c246-material-mas-utilizado-en-las-paredes-de-la-vivienda-segun-distrito/datapackage.yaml
    sha256: 37d76153113fedc241f214e87103f3d217faa0a7ff6d3b3483cbac0bb3f2dea9
  distributions:
  - path: /nodes/c246-material-mas-utilizado-en-las-paredes-de-la-vivienda-segun-distrito/data.csv
    sha256: accf5ab35f30c687bbfb409053f7ca0fffd366980c02f85c32ea5d586ffa4a6e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2023-12-31'
---

# MATERIAL MÁS UTILIZADO EN LAS PAREDES DE LA VIVIENDA SEGÚN DISTRITO

MATERIAL MÁS UTILIZADO EN LAS PAREDES DE LA VIVIENDA SEGÚN DISTRITO.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `246` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2025-03-21T16:09:23.624Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c246-material-mas-utilizado-en-las-paredes-de-la-vivienda-segun-distrito/datapackage.yaml) y [`data.csv`](../nodes/c246-material-mas-utilizado-en-las-paredes-de-la-vivienda-segun-distrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Categoría no considerada en el Censo de Nacional de Población y Vivienda 1992

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c246-material-mas-utilizado-en-las-paredes-de-la-vivienda-segun-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=246&o=c`, API `GET cuadro/246`).
