---
type: Dataset
title: INVERSIÓN EJECUTADA EN EL PROGRAMA DE REFORESTACIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EJECUTADA EN EL PROGRAMA DE REFORESTACIÓN,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Autoridad Ambiental Municipal - Unidad de Biodiversidad y
  Conservación.'
resource: /nodes/c497-inversion-ejecutada-en-el-programa-de-reforestacion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c497-inversion-ejecutada-en-el-programa-de-reforestacion/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN EJECUTADA EN EL PROGRAMA DE REFORESTACIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=497&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=497
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c497-inversion-ejecutada-en-el-programa-de-reforestacion/datapackage.yaml
    sha256: c9be884935a28806acb236aee30f8371586c368c267183ef993f2b0c29c7ebdf
  distributions:
  - path: /nodes/c497-inversion-ejecutada-en-el-programa-de-reforestacion/data.csv
    sha256: a011933d0cf18a31849709cd6e8e6633b93cad25a9bc92cc6299fbe20127b112
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN EJECUTADA EN EL PROGRAMA DE REFORESTACIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EJECUTADA EN EL PROGRAMA DE REFORESTACIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `497` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal - Unidad de Biodiversidad y Conservación
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-11T23:06:06.046Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c497-inversion-ejecutada-en-el-programa-de-reforestacion/datapackage.yaml) y [`data.csv`](../nodes/c497-inversion-ejecutada-en-el-programa-de-reforestacion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Se estimó la inversión para 2025, utilizando el total de los plantines forestados y el precio referencial establecido por EMAVERDE. El costo referencial por plantín en EMAVERDE es de 22 Bs por unidad si se adquieren más de 30 plantines; no obstante, si la cantidad adquirida es inferior a esa cifra, el costo es de 29 Bs.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c497-inversion-ejecutada-en-el-programa-de-reforestacion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=497&o=c`, API `GET cuadro/497`).
