---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN ÁREAS VERDES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN ÁREAS VERDES,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Empresa Municipal de Áreas Verdes, Parques y Forestación.'
resource: /nodes/c277-inversion-programada-y-ejecutada-en-areas-verdes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c277-inversion-programada-y-ejecutada-en-areas-verdes/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN ÁREAS VERDES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=277&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=277
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c277-inversion-programada-y-ejecutada-en-areas-verdes/datapackage.yaml
    sha256: 4b278bd4bed7dd4d3aea04ede010e1479a7c682f91cec6836059e7e0d618dac2
  distributions:
  - path: /nodes/c277-inversion-programada-y-ejecutada-en-areas-verdes/data.csv
    sha256: fd8b41cd4e5415c51a91ef6da25f7e790fe619d2a2c4a874ef5d67280e18e68c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN ÁREAS VERDES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN ÁREAS VERDES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `277` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Municipal de Áreas Verdes, Parques y Forestación
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-21T20:49:02.661Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c277-inversion-programada-y-ejecutada-en-areas-verdes/datapackage.yaml) y [`data.csv`](../nodes/c277-inversion-programada-y-ejecutada-en-areas-verdes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La inversión contempla las intervenciones en áreas verdes, cultivo de plantines e infraestructura, ejecutado a través de EMAVERDE
- EMAVERDE: Empresa Municipal de Áreas Verdes, Parques y Forestación

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c277-inversion-programada-y-ejecutada-en-areas-verdes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=277&o=c`, API `GET cuadro/277`).
