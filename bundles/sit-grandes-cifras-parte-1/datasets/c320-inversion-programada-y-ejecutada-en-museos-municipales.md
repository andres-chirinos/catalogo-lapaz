---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN MUSEOS MUNICIPALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN MUSEOS MUNICIPALES
  , 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c320-inversion-programada-y-ejecutada-en-museos-municipales/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c320-inversion-programada-y-ejecutada-en-museos-municipales/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN MUSEOS MUNICIPALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=320&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=320
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c320-inversion-programada-y-ejecutada-en-museos-municipales/datapackage.yaml
    sha256: 603c1d715f630ab56acfcbe46ddf836ddbd497e5c6d39d53534f0e151178fb3a
  distributions:
  - path: /nodes/c320-inversion-programada-y-ejecutada-en-museos-municipales/data.csv
    sha256: dc62c26fa33c4ca24f92e67b88c9b78e1770dfe262185628fc4b65ccc070d9b7
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN MUSEOS MUNICIPALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN MUSEOS MUNICIPALES , 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `320` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T21:47:33.859Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c320-inversion-programada-y-ejecutada-en-museos-municipales/datapackage.yaml) y [`data.csv`](../nodes/c320-inversion-programada-y-ejecutada-en-museos-municipales/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Las inversiones corresponden al fortalecimiento, mejoramiento y equipamiento en museos municipales

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c320-inversion-programada-y-ejecutada-en-museos-municipales/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=320&o=c`, API `GET cuadro/320`).
