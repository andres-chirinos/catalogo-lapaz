---
type: Dataset
title: VÍAS EMPEDRADAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VÍAS EMPEDRADAS, 2010 - 2021 (p) ((En metros cuadrados)).
  Fuente: Subalcaldías.'
resource: /nodes/c569-vias-empedradas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c569-vias-empedradas/datapackage.yaml
  title: Contrato Frictionless Data Package de VÍAS EMPEDRADAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=569&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=569
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c569-vias-empedradas/datapackage.yaml
    sha256: 99d0503a40890367c3229547010d8a586a142b92e9f0d4e884c42b91136936f8
  distributions:
  - path: /nodes/c569-vias-empedradas/data.csv
    sha256: 2fdfbbcf2590e2358a7f40d85ac3a5ec8fcf002d02d2c909d8edacdae946f9e2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# VÍAS EMPEDRADAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VÍAS EMPEDRADAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `569` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Subalcaldías
- **Unidad de medida:** (En metros cuadrados)
- **Última actualización SIT:** `2026-11-10T16:12:58.424Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c569-vias-empedradas/datapackage.yaml) y [`data.csv`](../nodes/c569-vias-empedradas/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c569-vias-empedradas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=569&o=c`, API `GET cuadro/569`).
