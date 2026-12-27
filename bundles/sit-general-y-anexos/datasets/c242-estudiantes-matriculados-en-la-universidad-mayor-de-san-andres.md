---
type: Dataset
title: ESTUDIANTES MATRICULADOS EN LA UNIVERSIDAD MAYOR DE SAN ANDRÉS
description: 'MUNICIPIO DE LA PAZ: NÚMERO DE ESTUDIANTES MATRICULADOS EN LA UNIVERSIDAD MAYOR DE SAN ANDRÉS,
  2010 - 2021 (p) ((En número)). Fuente: Universidad Mayor de San Andrés - División de Sistemas de información
  y Estadística.'
resource: /nodes/c242-estudiantes-matriculados-en-la-universidad-mayor-de-san-andres/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c242-estudiantes-matriculados-en-la-universidad-mayor-de-san-andres/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTUDIANTES MATRICULADOS EN LA UNIVERSIDAD MAYOR DE SAN
    ANDRÉS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=242&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=242
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c242-estudiantes-matriculados-en-la-universidad-mayor-de-san-andres/datapackage.yaml
    sha256: 7345106af8418392e8ea1db95c5e3406d21d861deebc3bcbdd761e90bea114a7
  distributions:
  - path: /nodes/c242-estudiantes-matriculados-en-la-universidad-mayor-de-san-andres/data.csv
    sha256: efd207a9915abd2266afbd5082853a3bc8cad860ed9ac5baa0ed28e66a972efc
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ESTUDIANTES MATRICULADOS EN LA UNIVERSIDAD MAYOR DE SAN ANDRÉS

MUNICIPIO DE LA PAZ: NÚMERO DE ESTUDIANTES MATRICULADOS EN LA UNIVERSIDAD MAYOR DE SAN ANDRÉS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `242` (Capítulo 2: Información General)
- **Fuente institucional:** Universidad Mayor de San Andrés - División de Sistemas de información y Estadística
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-12T20:17:31.946Z`
- **Registros extraídos:** 208 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c242-estudiantes-matriculados-en-la-universidad-mayor-de-san-andres/datapackage.yaml) y [`data.csv`](../nodes/c242-estudiantes-matriculados-en-la-universidad-mayor-de-san-andres/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c242-estudiantes-matriculados-en-la-universidad-mayor-de-san-andres/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=242&o=c`, API `GET cuadro/242`).
