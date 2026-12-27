---
type: Dataset
title: VIVIENDAS QUE TIENEN BAÑO SEGÚN MACRODISTRITO Y DISTRITO
description: 'MUNICIPIO DE LA PAZ: PORCENTAJE DE VIVIENDAS QUE TIENE BAÑO SEGÚN MACRODISTRITO Y DISTRITO,
  1992, 2001 Y 2018 ((En porcentaje)). Fuente: Instituto Nacional de Estadística. Censo Nacional de Población
  y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y
  2023.'
resource: /nodes/c250-viviendas-que-tienen-bano-segun-macrodistrito-y-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c250-viviendas-que-tienen-bano-segun-macrodistrito-y-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de VIVIENDAS QUE TIENEN BAÑO SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=250&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=250
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c250-viviendas-que-tienen-bano-segun-macrodistrito-y-distrito/datapackage.yaml
    sha256: c340ca2de2852700921c573b228e141b5ef9fb164830ab257125b477850f83be
  distributions:
  - path: /nodes/c250-viviendas-que-tienen-bano-segun-macrodistrito-y-distrito/data.csv
    sha256: 0d90b1ed86163854222c81e7988cd1c081ef0c71365ce29f83bf971a3d02e03b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2023-12-31'
---

# VIVIENDAS QUE TIENEN BAÑO SEGÚN MACRODISTRITO Y DISTRITO

MUNICIPIO DE LA PAZ: PORCENTAJE DE VIVIENDAS QUE TIENE BAÑO SEGÚN MACRODISTRITO Y DISTRITO, 1992, 2001 Y 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `250` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-12T20:19:18.858Z`
- **Registros extraídos:** 132 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c250-viviendas-que-tienen-bano-segun-macrodistrito-y-distrito/datapackage.yaml) y [`data.csv`](../nodes/c250-viviendas-que-tienen-bano-segun-macrodistrito-y-distrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c250-viviendas-que-tienen-bano-segun-macrodistrito-y-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=250&o=c`, API `GET cuadro/250`).
