---
type: Dataset
title: DESAGÜE DEL BAÑO EN LA VIVIENDA SEGÚN DISTRITO
description: 'MUNICIPIO DE LA PAZ: DESAGÜE DEL BAÑO EN LA VIVIENDA SEGÚN DISTRITO, 1992, 2001 y 2018 ((En
  porcentaje)). Fuente: Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992,
  2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c251-desague-del-bano-en-la-vivienda-segun-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c251-desague-del-bano-en-la-vivienda-segun-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de DESAGÜE DEL BAÑO EN LA VIVIENDA SEGÚN DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=251&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=251
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c251-desague-del-bano-en-la-vivienda-segun-distrito/datapackage.yaml
    sha256: ac1a012190e5d28cc8f8a26473af43e7565f011945fc0d31d65a204e3df55793
  distributions:
  - path: /nodes/c251-desague-del-bano-en-la-vivienda-segun-distrito/data.csv
    sha256: f455385978ca6b3dd1c5470897d1e57e00f9a93b9dc380348c1bfc1b225c2543
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2023-12-31'
---

# DESAGÜE DEL BAÑO EN LA VIVIENDA SEGÚN DISTRITO

MUNICIPIO DE LA PAZ: DESAGÜE DEL BAÑO EN LA VIVIENDA SEGÚN DISTRITO, 1992, 2001 y 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `251` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-12T20:19:26.885Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c251-desague-del-bano-en-la-vivienda-segun-distrito/datapackage.yaml) y [`data.csv`](../nodes/c251-desague-del-bano-en-la-vivienda-segun-distrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c251-desague-del-bano-en-la-vivienda-segun-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=251&o=c`, API `GET cuadro/251`).
