---
type: Dataset
title: SERVICIOS DE SEGURIDAD CIUDADANA, SEGÚN TIPO DE AUXILIO PRESTADO
description: 'DEPARTAMENTO DE LA PAZ: SERVICIOS DE SEGURIDAD CIUDADANA, SEGÚN TIPO DE AUXILIO PRESTADO,
  2010 - 2020 ((En número de casos)). Fuente: Instituto Nacional de Estadística - Policía Nacional.'
resource: /nodes/c264-servicios-de-seguridad-ciudadana-segun-tipo-de-auxilio-prestado/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c264-servicios-de-seguridad-ciudadana-segun-tipo-de-auxilio-prestado/datapackage.yaml
  title: Contrato Frictionless Data Package de SERVICIOS DE SEGURIDAD CIUDADANA, SEGÚN TIPO DE AUXILIO
    PRESTADO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=264&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=264
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c264-servicios-de-seguridad-ciudadana-segun-tipo-de-auxilio-prestado/datapackage.yaml
    sha256: 1ade44e7449c96077c6919f843ea8ea7d5a6b292f403721334feb8ff7e8c438b
  distributions:
  - path: /nodes/c264-servicios-de-seguridad-ciudadana-segun-tipo-de-auxilio-prestado/data.csv
    sha256: 686922f26706c4558e97efc56d09f7353c3050bbff5f474afab019410db3d06a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2022-12-31'
---

# SERVICIOS DE SEGURIDAD CIUDADANA, SEGÚN TIPO DE AUXILIO PRESTADO

DEPARTAMENTO DE LA PAZ: SERVICIOS DE SEGURIDAD CIUDADANA, SEGÚN TIPO DE AUXILIO PRESTADO, 2010 - 2020.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `264` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística - Policía Nacional
- **Unidad de medida:** (En número de casos)
- **Última actualización SIT:** `2025-07-11T12:47:49.815Z`
- **Registros extraídos:** 130 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c264-servicios-de-seguridad-ciudadana-segun-tipo-de-auxilio-prestado/datapackage.yaml) y [`data.csv`](../nodes/c264-servicios-de-seguridad-ciudadana-segun-tipo-de-auxilio-prestado/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c264-servicios-de-seguridad-ciudadana-segun-tipo-de-auxilio-prestado/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=264&o=c`, API `GET cuadro/264`).
