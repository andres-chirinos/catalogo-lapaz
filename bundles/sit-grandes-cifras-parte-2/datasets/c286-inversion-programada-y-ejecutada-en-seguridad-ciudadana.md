---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN SEGURIDAD CIUDADANA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN SEGURIDAD CIUDADANA,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c286-inversion-programada-y-ejecutada-en-seguridad-ciudadana/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c286-inversion-programada-y-ejecutada-en-seguridad-ciudadana/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN SEGURIDAD CIUDADANA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=286&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=286
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c286-inversion-programada-y-ejecutada-en-seguridad-ciudadana/datapackage.yaml
    sha256: 59f860c48df3b26c5a658b07551a09c6c0cffab8498d4c4f371cb1d25ecc022b
  distributions:
  - path: /nodes/c286-inversion-programada-y-ejecutada-en-seguridad-ciudadana/data.csv
    sha256: 37ae5696e7de3030a5ce3e8c4d8006006165ee16d9967b04062cfef27e05ce2b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN SEGURIDAD CIUDADANA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN SEGURIDAD CIUDADANA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `286` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2025-07-21T15:51:57.326Z`
- **Registros extraídos:** 30 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c286-inversion-programada-y-ejecutada-en-seguridad-ciudadana/datapackage.yaml) y [`data.csv`](../nodes/c286-inversion-programada-y-ejecutada-en-seguridad-ciudadana/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c286-inversion-programada-y-ejecutada-en-seguridad-ciudadana/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=286&o=c`, API `GET cuadro/286`).
