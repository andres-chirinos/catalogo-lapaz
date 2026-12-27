---
type: Dataset
title: REPORTE DE CÉDULAS DE IDENTIDAD EMITIDAS SEGÚN SEXO
description: 'DEPARTAMENTO DE LA PAZ: REPORTE DE CÉDULAS DE IDENTIDAD EMITIDAS SEGÚN SEXO, 2015 – 2022
  (p) ((En número de personas)). Fuente: Servicio General de Identificación Personal.'
resource: /nodes/c273-reporte-de-cedulas-de-identidad-emitidas-segun-sexo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c273-reporte-de-cedulas-de-identidad-emitidas-segun-sexo/datapackage.yaml
  title: Contrato Frictionless Data Package de REPORTE DE CÉDULAS DE IDENTIDAD EMITIDAS SEGÚN SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=273&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=273
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c273-reporte-de-cedulas-de-identidad-emitidas-segun-sexo/datapackage.yaml
    sha256: df300ae725586a8ebd7f201f03d958e0d8f02fa1e579aed7a70494c28b1a5b33
  distributions:
  - path: /nodes/c273-reporte-de-cedulas-de-identidad-emitidas-segun-sexo/data.csv
    sha256: d9b86ec56c54c90b43ed60d1f0feae384c405594935894442167e0ae2925d9fb
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# REPORTE DE CÉDULAS DE IDENTIDAD EMITIDAS SEGÚN SEXO

DEPARTAMENTO DE LA PAZ: REPORTE DE CÉDULAS DE IDENTIDAD EMITIDAS SEGÚN SEXO, 2015 – 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `273` (Capítulo 2: Información General)
- **Fuente institucional:** Servicio General de Identificación Personal
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-10-05T21:44:15.494Z`
- **Registros extraídos:** 30 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c273-reporte-de-cedulas-de-identidad-emitidas-segun-sexo/datapackage.yaml) y [`data.csv`](../nodes/c273-reporte-de-cedulas-de-identidad-emitidas-segun-sexo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Se consideran cédulas nuevas, renovadas y reposiciones

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c273-reporte-de-cedulas-de-identidad-emitidas-segun-sexo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=273&o=c`, API `GET cuadro/273`).
