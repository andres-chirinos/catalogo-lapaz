---
type: Dataset
title: DISTURBIOS CIVILES REGISTRADOS
description: 'DEPARTAMENTO DE LA PAZ: DISTURBIOS CIVILES REGISTRADOS ((En número)). Fuente: Instituto
  Nacional de Estadística - Policía Boliviana.'
resource: /nodes/c263-disturbios-civiles-registrados/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c263-disturbios-civiles-registrados/datapackage.yaml
  title: Contrato Frictionless Data Package de DISTURBIOS CIVILES REGISTRADOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=263&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=263
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c263-disturbios-civiles-registrados/datapackage.yaml
    sha256: 2fde2e643108891157d7face56e9a7f52afd1d4f4c7e39998fabb796a8de65c6
  distributions:
  - path: /nodes/c263-disturbios-civiles-registrados/data.csv
    sha256: baa6c3cbc4ef6ca46387d49606d9aab1c1c2abb3849798d5efb9a7364a145c66
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2022-12-31'
---

# DISTURBIOS CIVILES REGISTRADOS

DEPARTAMENTO DE LA PAZ: DISTURBIOS CIVILES REGISTRADOS.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `263` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística - Policía Boliviana
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2025-07-11T12:37:31.915Z`
- **Registros extraídos:** 52 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c263-disturbios-civiles-registrados/datapackage.yaml) y [`data.csv`](../nodes/c263-disturbios-civiles-registrados/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c263-disturbios-civiles-registrados/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=263&o=c`, API `GET cuadro/263`).
