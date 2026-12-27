---
type: Dataset
title: UNIVERSO TRIBUTARIO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: UNIVERSO TRIBUTARIO, 2010 - 2021 (p) ((En número)).
  Fuente: Administración Tributaria Municipal.'
resource: /nodes/c500-universo-tributario/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c500-universo-tributario/datapackage.yaml
  title: Contrato Frictionless Data Package de UNIVERSO TRIBUTARIO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=500&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=500
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c500-universo-tributario/datapackage.yaml
    sha256: dc798a825539b2684fc34e323f2a39baa09c496604f70f7f2d9c1c56782f5f14
  distributions:
  - path: /nodes/c500-universo-tributario/data.csv
    sha256: 55bbc50ca58af22f098a290ff143443869657ae654c6dbddbc487f7af7a93f8c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# UNIVERSO TRIBUTARIO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: UNIVERSO TRIBUTARIO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `500` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Administración Tributaria Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-21T15:57:11.320Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c500-universo-tributario/datapackage.yaml) y [`data.csv`](../nodes/c500-universo-tributario/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir del Anuario 2020 se realizó ajustes en los datos en base a una revisión entre la Administración Tributaria Municipal y la Secretaría Municipal de Finanzas
- Nota 2: La información fue extraída del Registro Único para la Administración Tributaria Municipal

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c500-universo-tributario/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=500&o=c`, API `GET cuadro/500`).
