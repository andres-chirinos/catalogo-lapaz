---
type: Dataset
title: PROCEDENCIA Y DISTRIBUCIÓN DEL AGUA EN LA VIVIENDA SEGÚN DISTRITO
description: 'MUNICIPIO DE LA PAZ: PROCEDENCIA Y DISTRIBUCIÓN DEL AGUA EN LA VIVIENDA SEGÚN DISTRITO,
  1992, 2001 Y 2018 ((En porcentaje)). Fuente: Instituto Nacional de Estadística. Censo Nacional de Población
  y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y
  2023.'
resource: /nodes/c249-procedencia-y-distribucion-del-agua-en-la-vivienda-segun-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c249-procedencia-y-distribucion-del-agua-en-la-vivienda-segun-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PROCEDENCIA Y DISTRIBUCIÓN DEL AGUA EN LA VIVIENDA SEGÚN
    DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=249&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=249
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c249-procedencia-y-distribucion-del-agua-en-la-vivienda-segun-distrito/datapackage.yaml
    sha256: e87a2c688f8ffb18131bc11fbb4444a99ac70c559c65343ff7c8ba3138c308d4
  distributions:
  - path: /nodes/c249-procedencia-y-distribucion-del-agua-en-la-vivienda-segun-distrito/data.csv
    sha256: ec9eab42e699b12e5b690bcee49e50d4da7a3d8d48a95f95b2731eb762320116
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2023-12-31'
---

# PROCEDENCIA Y DISTRIBUCIÓN DEL AGUA EN LA VIVIENDA SEGÚN DISTRITO

MUNICIPIO DE LA PAZ: PROCEDENCIA Y DISTRIBUCIÓN DEL AGUA EN LA VIVIENDA SEGÚN DISTRITO, 1992, 2001 Y 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `249` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-12T20:19:06.980Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c249-procedencia-y-distribucion-del-agua-en-la-vivienda-segun-distrito/datapackage.yaml) y [`data.csv`](../nodes/c249-procedencia-y-distribucion-del-agua-en-la-vivienda-segun-distrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c249-procedencia-y-distribucion-del-agua-en-la-vivienda-segun-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=249&o=c`, API `GET cuadro/249`).
