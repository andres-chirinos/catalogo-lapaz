---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA POR EL SIREMU
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA POR EL SIREMU, 2010
  - 2021 (p) ((En bolivianos)). Fuente: Sistema de Regulación y Supervisión Municipal.'
resource: /nodes/c520-inversion-programada-y-ejecutada-por-el-siremu/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c520-inversion-programada-y-ejecutada-por-el-siremu/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA POR EL SIREMU
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=520&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=520
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c520-inversion-programada-y-ejecutada-por-el-siremu/datapackage.yaml
    sha256: b948389c7ada9ac60acf7cb87df255e83ebe08bb7552f399e538d29ca001cd75
  distributions:
  - path: /nodes/c520-inversion-programada-y-ejecutada-por-el-siremu/data.csv
    sha256: 716ce36fe27d09dcd763bac2faf714e536c0f0b2c2d23083652c1f77d928854d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA POR EL SIREMU

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA POR EL SIREMU, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `520` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-10-14T21:15:42.957Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c520-inversion-programada-y-ejecutada-por-el-siremu/datapackage.yaml) y [`data.csv`](../nodes/c520-inversion-programada-y-ejecutada-por-el-siremu/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Para el caso de SIREMU, se considera inversión a la adquisición de bienes y el pago para el funcionamiento del mismo
- Nota 2: Dentro de la categoría de inversión se considera el pago de personal eventual, bienes y servicios para el SIREMU

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c520-inversion-programada-y-ejecutada-por-el-siremu/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=520&o=c`, API `GET cuadro/520`).
