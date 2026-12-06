---
type: Dataset
title: MATERIAL MÁS UTILIZADO EN LOS TECHOS DE LA VIVIENDA POR GESTIÓN SEGÚN DISTRITO
description: 'MUNICIPIO DE LA PAZ: MATERIAL MÁS UTILIZADO EN LOS TECHOS DE LA VIVIENDA POR GESTIÓN SEGÚN
  DISTRITO, 1992, 2001 Y 2018 ((En porcentaje)). Fuente: Instituto Nacional de Estadística. Censo Nacional
  de Población y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares
  2018 y 2023.'
resource: /nodes/c245-material-mas-utilizado-en-los-techos-de-la-vivienda-por-gestion-segun/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c245-material-mas-utilizado-en-los-techos-de-la-vivienda-por-gestion-segun/datapackage.yaml
  title: Contrato Frictionless Data Package de MATERIAL MÁS UTILIZADO EN LOS TECHOS DE LA VIVIENDA POR
    GESTIÓN SEGÚN DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=245&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=245
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c245-material-mas-utilizado-en-los-techos-de-la-vivienda-por-gestion-segun/datapackage.yaml
    sha256: ec4f55c83651f2acfff9db01693bb49e7a0eca6ce77dd6f9c7f2f473ecb43b9f
  distributions:
  - path: /nodes/c245-material-mas-utilizado-en-los-techos-de-la-vivienda-por-gestion-segun/data.csv
    sha256: 3794dc07a29fe4390cd0dbddf2d4c68c3dce44dcb31d4d234e1046bdc13d777a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2023-12-31'
---

# MATERIAL MÁS UTILIZADO EN LOS TECHOS DE LA VIVIENDA POR GESTIÓN SEGÚN DISTRITO

MUNICIPIO DE LA PAZ: MATERIAL MÁS UTILIZADO EN LOS TECHOS DE LA VIVIENDA POR GESTIÓN SEGÚN DISTRITO, 1992, 2001 Y 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `245` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2025-02-24T15:49:50.238Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c245-material-mas-utilizado-en-los-techos-de-la-vivienda-por-gestion-segun/datapackage.yaml) y [`data.csv`](../nodes/c245-material-mas-utilizado-en-los-techos-de-la-vivienda-por-gestion-segun/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c245-material-mas-utilizado-en-los-techos-de-la-vivienda-por-gestion-segun/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=245&o=c`, API `GET cuadro/245`).
