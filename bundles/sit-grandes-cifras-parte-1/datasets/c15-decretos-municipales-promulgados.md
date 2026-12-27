---
type: Dataset
title: DECRETOS MUNICIPALES PROMULGADOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DECRETOS MUNICIPALES PROMULGADOS, 2013 - 2023 (p)
  ((En número)). Fuente: Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos.'
resource: /nodes/c15-decretos-municipales-promulgados/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c15-decretos-municipales-promulgados/datapackage.yaml
  title: Contrato Frictionless Data Package de DECRETOS MUNICIPALES PROMULGADOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=15&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=15
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c15-decretos-municipales-promulgados/datapackage.yaml
    sha256: 650f1205ec451a09d6089dd65618a4f4b1ddbc1165f0380b6a2ebf1413154119
  distributions:
  - path: /nodes/c15-decretos-municipales-promulgados/data.csv
    sha256: 6fd92ab0e6bfdae6b0ea6e52b14e7eff3e6ad5038a5b2b929f250dcfe3f2af7d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2013-01-01'
      end: '2023-12-31'
---

# DECRETOS MUNICIPALES PROMULGADOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DECRETOS MUNICIPALES PROMULGADOS, 2013 - 2023 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `15` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-24T20:34:08.779Z`
- **Registros extraídos:** 453 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c15-decretos-municipales-promulgados/datapackage.yaml) y [`data.csv`](../nodes/c15-decretos-municipales-promulgados/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c15-decretos-municipales-promulgados/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=15&o=c`, API `GET cuadro/15`).
