---
type: Dataset
title: OPERATIVOS DE CONTROL DE CONTAMINACIÓN ACÚSTICA SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: OPERATIVOS DE CONTROL DE CONTAMINACIÓN ACÚSTICA SEGÚN
  MACRODISTRITO, 2010 - 2021 (p) ((En número de operativos)). Fuente: Autoridad Ambiental Municipal.'
resource: /nodes/c488-operativos-de-control-de-contaminacion-acustica-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c488-operativos-de-control-de-contaminacion-acustica-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de OPERATIVOS DE CONTROL DE CONTAMINACIÓN ACÚSTICA SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=488&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=488
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c488-operativos-de-control-de-contaminacion-acustica-segun-macrodistrito/datapackage.yaml
    sha256: 50d1c015f93bf1d624d91cc16ff3fa1605a02cc9a72e663b5ab97e7784c67376
  distributions:
  - path: /nodes/c488-operativos-de-control-de-contaminacion-acustica-segun-macrodistrito/data.csv
    sha256: 3bd50c4714ab7731f1e824b31f53bbedf4b77d621a415dffc93ed20b65e373ee
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# OPERATIVOS DE CONTROL DE CONTAMINACIÓN ACÚSTICA SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: OPERATIVOS DE CONTROL DE CONTAMINACIÓN ACÚSTICA SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `488` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal
- **Unidad de medida:** (En número de operativos)
- **Última actualización SIT:** `2026-04-14T20:07:20.630Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c488-operativos-de-control-de-contaminacion-acustica-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c488-operativos-de-control-de-contaminacion-acustica-segun-macrodistrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c488-operativos-de-control-de-contaminacion-acustica-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=488&o=c`, API `GET cuadro/488`).
