---
type: Dataset
title: ASOCIACIONES ESTRATÉGICAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASOCIACIONES ESTRATÉGICAS, 2010 - 2021 (p) ((En número)).
  Fuente: Secretaría Municipal de Administración y Finanzas - Agencia Municipal de Cooperación.'
resource: /nodes/c43-asociaciones-estrategicas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c43-asociaciones-estrategicas/datapackage.yaml
  title: Contrato Frictionless Data Package de ASOCIACIONES ESTRATÉGICAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=43&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=43
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c43-asociaciones-estrategicas/datapackage.yaml
    sha256: add93fdc7291673728f2037fa6400245c7768e0797699bfe59a8ec18d5eb59c8
  distributions:
  - path: /nodes/c43-asociaciones-estrategicas/data.csv
    sha256: 1da875179b640c102e885349586a679541e5a085b7dd5af36f824d568aec293a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ASOCIACIONES ESTRATÉGICAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASOCIACIONES ESTRATÉGICAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `43` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y Finanzas - Agencia Municipal de Cooperación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-20T19:16:43.601Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c43-asociaciones-estrategicas/datapackage.yaml) y [`data.csv`](../nodes/c43-asociaciones-estrategicas/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c43-asociaciones-estrategicas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=43&o=c`, API `GET cuadro/43`).
