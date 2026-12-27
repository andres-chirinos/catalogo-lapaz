---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN ALUMBRADO PÚBLICO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN ALUMBRADO PÚBLICO,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c293-inversion-programada-y-ejecutada-en-alumbrado-publico/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c293-inversion-programada-y-ejecutada-en-alumbrado-publico/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN ALUMBRADO PÚBLICO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=293&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=293
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c293-inversion-programada-y-ejecutada-en-alumbrado-publico/datapackage.yaml
    sha256: ccfe8a4d1e1fb363c9c2bcf157d2edfd18fd1d39145f5d814d471b6aea686dc1
  distributions:
  - path: /nodes/c293-inversion-programada-y-ejecutada-en-alumbrado-publico/data.csv
    sha256: b0375c9ca8a681e114aad1e0f8b518441473ac640517c25b4b48118585d8d29a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN ALUMBRADO PÚBLICO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN ALUMBRADO PÚBLICO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `293` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-11T23:58:42.523Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c293-inversion-programada-y-ejecutada-en-alumbrado-publico/datapackage.yaml) y [`data.csv`](../nodes/c293-inversion-programada-y-ejecutada-en-alumbrado-publico/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c293-inversion-programada-y-ejecutada-en-alumbrado-publico/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=293&o=c`, API `GET cuadro/293`).
