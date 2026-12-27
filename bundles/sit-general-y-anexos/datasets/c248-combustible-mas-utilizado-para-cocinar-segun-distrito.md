---
type: Dataset
title: COMBUSTIBLE MÁS UTILIZADO PARA COCINAR SEGÚN DISTRITO
description: 'MUNICIPIO DE LA PAZ: COMBUSTIBLE MÁS UTILIZADO PARA COCINAR SEGÚN DISTRITO, 1992, 2001 y
  2018 ((En porcentaje)). Fuente: Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda
  1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c248-combustible-mas-utilizado-para-cocinar-segun-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c248-combustible-mas-utilizado-para-cocinar-segun-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de COMBUSTIBLE MÁS UTILIZADO PARA COCINAR SEGÚN DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=248&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=248
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c248-combustible-mas-utilizado-para-cocinar-segun-distrito/datapackage.yaml
    sha256: 0094c1a4fc75e154dd03753ee09b76a82bc6443d81b435df0fb1271d26fd8ce9
  distributions:
  - path: /nodes/c248-combustible-mas-utilizado-para-cocinar-segun-distrito/data.csv
    sha256: ebdfe3c3bf6665de96e13f2737272ab723134a3dd4c8c5b2fa3b840fa0814ec6
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2023-12-31'
---

# COMBUSTIBLE MÁS UTILIZADO PARA COCINAR SEGÚN DISTRITO

MUNICIPIO DE LA PAZ: COMBUSTIBLE MÁS UTILIZADO PARA COCINAR SEGÚN DISTRITO, 1992, 2001 y 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `248` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-12T20:18:58.554Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c248-combustible-mas-utilizado-para-cocinar-segun-distrito/datapackage.yaml) y [`data.csv`](../nodes/c248-combustible-mas-utilizado-para-cocinar-segun-distrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c248-combustible-mas-utilizado-para-cocinar-segun-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=248&o=c`, API `GET cuadro/248`).
