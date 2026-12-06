---
type: Dataset
title: ACCIDENTES DE TRÁNSITO REGISTRADOS SEGÚN TIPOLOGÍA
description: 'ACCIDENTES DE TRÁNSITO REGISTRADOS SEGÚN TIPOLOGÍA ((En número)). Fuente: Instituto Nacional
  de Estadística - Policía Boliviana.'
resource: /nodes/c267-accidentes-de-transito-registrados-segun-tipologia/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c267-accidentes-de-transito-registrados-segun-tipologia/datapackage.yaml
  title: Contrato Frictionless Data Package de ACCIDENTES DE TRÁNSITO REGISTRADOS SEGÚN TIPOLOGÍA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=267&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=267
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c267-accidentes-de-transito-registrados-segun-tipologia/datapackage.yaml
    sha256: 0d7f01bba756a944c14b28cde82a2a95d73a682d12d9f96b4f05e301b81fd3da
  distributions:
  - path: /nodes/c267-accidentes-de-transito-registrados-segun-tipologia/data.csv
    sha256: a468f3c97f823a3883fc912be24e738ad8f297cdc3a31c7584a90940a16e1650
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ACCIDENTES DE TRÁNSITO REGISTRADOS SEGÚN TIPOLOGÍA

ACCIDENTES DE TRÁNSITO REGISTRADOS SEGÚN TIPOLOGÍA.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `267` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística - Policía Boliviana
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-10T22:02:01.643Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c267-accidentes-de-transito-registrados-segun-tipologia/datapackage.yaml) y [`data.csv`](../nodes/c267-accidentes-de-transito-registrados-segun-tipologia/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c267-accidentes-de-transito-registrados-segun-tipologia/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=267&o=c`, API `GET cuadro/267`).
