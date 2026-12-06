---
type: Dataset
title: PREVALENCIA DE INSEGURIDAD ALIMENTARIA EN LOS HOGARES
description: 'MUNICIPIO DE LA PAZ: PREVALENCIA DE INSEGURIDAD ALIMENTARIA EN LOS HOGARES, 2018 ((En porcentaje)).
  Fuente: Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas
  Municipales - Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c285-prevalencia-de-inseguridad-alimentaria-en-los-hogares/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c285-prevalencia-de-inseguridad-alimentaria-en-los-hogares/datapackage.yaml
  title: Contrato Frictionless Data Package de PREVALENCIA DE INSEGURIDAD ALIMENTARIA EN LOS HOGARES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=285&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=285
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c285-prevalencia-de-inseguridad-alimentaria-en-los-hogares/datapackage.yaml
    sha256: e07d5f7dd715371352e00ef3ed0906f368dd7db218a73aa34308e81554b036f8
  distributions:
  - path: /nodes/c285-prevalencia-de-inseguridad-alimentaria-en-los-hogares/data.csv
    sha256: b8c3b853bda6c7c734b32e08f8c1488e12db8fa421d3a4ecb1c006a2d0a5f2a7
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2023-12-31'
---

# PREVALENCIA DE INSEGURIDAD ALIMENTARIA EN LOS HOGARES

MUNICIPIO DE LA PAZ: PREVALENCIA DE INSEGURIDAD ALIMENTARIA EN LOS HOGARES, 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `285` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2025-04-11T18:36:10.054Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c285-prevalencia-de-inseguridad-alimentaria-en-los-hogares/datapackage.yaml) y [`data.csv`](../nodes/c285-prevalencia-de-inseguridad-alimentaria-en-los-hogares/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c285-prevalencia-de-inseguridad-alimentaria-en-los-hogares/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=285&o=c`, API `GET cuadro/285`).
