---
type: Dataset
title: VISITAS PROTOCOLARES AL MUNICIPIO DE LA PAZ
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VISITAS PROTOCOLARES AL MUNICIPIO DE LA PAZ, 2010
  - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Unidad de Gabinete.'
resource: /nodes/c1-visitas-protocolares-al-municipio-de-la-paz/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c1-visitas-protocolares-al-municipio-de-la-paz/datapackage.yaml
  title: Contrato Frictionless Data Package de VISITAS PROTOCOLARES AL MUNICIPIO DE LA PAZ
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=1&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=1
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c1-visitas-protocolares-al-municipio-de-la-paz/datapackage.yaml
    sha256: e04161d0353d21b3a8b9f331fdb75c0a3218277d82f0e145b4e5269dd41fdd42
  distributions:
  - path: /nodes/c1-visitas-protocolares-al-municipio-de-la-paz/data.csv
    sha256: bb1a763a1282496b2953dfb342428ade8cdf565efdc62467c96355c1267fedd9
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# VISITAS PROTOCOLARES AL MUNICIPIO DE LA PAZ

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VISITAS PROTOCOLARES AL MUNICIPIO DE LA PAZ, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `1` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Unidad de Gabinete
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-26T21:53:29.560Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c1-visitas-protocolares-al-municipio-de-la-paz/datapackage.yaml) y [`data.csv`](../nodes/c1-visitas-protocolares-al-municipio-de-la-paz/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- S.d. Sin dato

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c1-visitas-protocolares-al-municipio-de-la-paz/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=1&o=c`, API `GET cuadro/1`).
