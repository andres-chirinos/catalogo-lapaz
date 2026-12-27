---
type: Dataset
title: TIPO DE VIVIENDA SEGÚN DISTRITO
description: 'MUNICIPIO DE LA PAZ: TIPO DE VIVIENDA SEGÚN DISTRITO, 1992, 2001 Y 2018 ((En porcentaje)).
  Fuente: Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001 - Secretaría
  Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c243-tipo-de-vivienda-segun-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c243-tipo-de-vivienda-segun-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de TIPO DE VIVIENDA SEGÚN DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=243&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=243
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c243-tipo-de-vivienda-segun-distrito/datapackage.yaml
    sha256: 6fbe6bc6dfd86ec409fb800c603d62d663128144e8f87d9e02dfbab66bda2719
  distributions:
  - path: /nodes/c243-tipo-de-vivienda-segun-distrito/data.csv
    sha256: fd36f3beaa9845519345c70b5a03dc3c0628229015266284ed3d39a499fa1ae6
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2023-12-31'
---

# TIPO DE VIVIENDA SEGÚN DISTRITO

MUNICIPIO DE LA PAZ: TIPO DE VIVIENDA SEGÚN DISTRITO, 1992, 2001 Y 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `243` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-12T20:17:44.206Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c243-tipo-de-vivienda-segun-distrito/datapackage.yaml) y [`data.csv`](../nodes/c243-tipo-de-vivienda-segun-distrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c243-tipo-de-vivienda-segun-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=243&o=c`, API `GET cuadro/243`).
