---
type: Dataset
title: ASOCIACIONES DE COMERCIANTES EN VÍA PÚBLICA REGISTRADAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASOCIACIONES DE COMERCIANTES EN VÍA PÚBLICA REGISTRADAS,
  2010 - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección Municipal de Gobernabilidad.'
resource: /nodes/c387-asociaciones-de-comerciantes-en-via-publica-registradas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c387-asociaciones-de-comerciantes-en-via-publica-registradas/datapackage.yaml
  title: Contrato Frictionless Data Package de ASOCIACIONES DE COMERCIANTES EN VÍA PÚBLICA REGISTRADAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=387&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=387
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c387-asociaciones-de-comerciantes-en-via-publica-registradas/datapackage.yaml
    sha256: e1aa8d8a1af1176033f524a48a09917462a7e4e456c6d8f9084cd3d3cbeed048
  distributions:
  - path: /nodes/c387-asociaciones-de-comerciantes-en-via-publica-registradas/data.csv
    sha256: ed16a9a8845d1223fbc7b65602749b5d2f49bf478511e98d171684cd99e48cc8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ASOCIACIONES DE COMERCIANTES EN VÍA PÚBLICA REGISTRADAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASOCIACIONES DE COMERCIANTES EN VÍA PÚBLICA REGISTRADAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `387` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección Municipal de Gobernabilidad
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-07T21:53:26.546Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c387-asociaciones-de-comerciantes-en-via-publica-registradas/datapackage.yaml) y [`data.csv`](../nodes/c387-asociaciones-de-comerciantes-en-via-publica-registradas/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c387-asociaciones-de-comerciantes-en-via-publica-registradas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=387&o=c`, API `GET cuadro/387`).
