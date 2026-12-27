---
type: Dataset
title: CATEGORÍA OCUPACIONAL DE LA POBLACIÓN OCUPADA POR MACRODISTRITO Y DISTRITO
description: 'MUNICIPIO DE LA PAZ: CATEGORÍA OCUPACIONAL DE LA POBLACIÓN OCUPADA POR MACRODISTRITO Y DISTRITO,
  2018 ((En porcentaje)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c235-categoria-ocupacional-de-la-poblacion-ocupada-por-macrodistrito-y-dist/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c235-categoria-ocupacional-de-la-poblacion-ocupada-por-macrodistrito-y-dist/datapackage.yaml
  title: Contrato Frictionless Data Package de CATEGORÍA OCUPACIONAL DE LA POBLACIÓN OCUPADA POR MACRODISTRITO
    Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=235&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=235
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c235-categoria-ocupacional-de-la-poblacion-ocupada-por-macrodistrito-y-dist/datapackage.yaml
    sha256: 31a3d7063d04ab26711dff59d354e05fbd6d29d87591f4c06f397b43ef7137df
  distributions:
  - path: /nodes/c235-categoria-ocupacional-de-la-poblacion-ocupada-por-macrodistrito-y-dist/data.csv
    sha256: 2b0488a133e75ea63d249529d4439de9d466d7007cb5067cfa8568ff5b98b59f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2023-12-31'
---

# CATEGORÍA OCUPACIONAL DE LA POBLACIÓN OCUPADA POR MACRODISTRITO Y DISTRITO

MUNICIPIO DE LA PAZ: CATEGORÍA OCUPACIONAL DE LA POBLACIÓN OCUPADA POR MACRODISTRITO Y DISTRITO, 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `235` (Capítulo 2: Información General)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2025-02-24T15:23:10.544Z`
- **Registros extraídos:** 594 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c235-categoria-ocupacional-de-la-poblacion-ocupada-por-macrodistrito-y-dist/datapackage.yaml) y [`data.csv`](../nodes/c235-categoria-ocupacional-de-la-poblacion-ocupada-por-macrodistrito-y-dist/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c235-categoria-ocupacional-de-la-poblacion-ocupada-por-macrodistrito-y-dist/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=235&o=c`, API `GET cuadro/235`).
