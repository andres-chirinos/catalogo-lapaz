---
type: Dataset
title: CALENDARIO FESTIVO, FOLKLÓRICO, RITUAL Y CÍVICO DEL MUNICIPIO
description: 'MUNICIPIO DE LA PAZ: CALENDARIO FESTIVO, FOLKLÓRICO, RITUAL Y CÍVICO DEL MUNICIPIO, 2021
  (p) ((Calendario festivo, folklórico, ritual y cívico)). Fuente: Secretaría Municipal de Culturas -
  Dirección de Promoción de la Diversidad Cultural y Patrimonio Inmaterial.'
resource: /nodes/c408-calendario-festivo-folklorico-ritual-y-civico-del-municipio/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c408-calendario-festivo-folklorico-ritual-y-civico-del-municipio/datapackage.yaml
  title: Contrato Frictionless Data Package de CALENDARIO FESTIVO, FOLKLÓRICO, RITUAL Y CÍVICO DEL MUNICIPIO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=408&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=408
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c408-calendario-festivo-folklorico-ritual-y-civico-del-municipio/datapackage.yaml
    sha256: 663af2ae5ec8dd05601a499be5de272d2549591a1d9caed820c6e30db68babd3
  distributions:
  - path: /nodes/c408-calendario-festivo-folklorico-ritual-y-civico-del-municipio/data.csv
    sha256: 5ec58e302e24befab0b97844b49c2f884cf95ef5dee3f43b8aeb5c32e6b1c01a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# CALENDARIO FESTIVO, FOLKLÓRICO, RITUAL Y CÍVICO DEL MUNICIPIO

MUNICIPIO DE LA PAZ: CALENDARIO FESTIVO, FOLKLÓRICO, RITUAL Y CÍVICO DEL MUNICIPIO, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `408` (Capítulo 4: Anexos)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Promoción de la Diversidad Cultural y Patrimonio Inmaterial
- **Unidad de medida:** (Calendario festivo, folklórico, ritual y cívico)
- **Última actualización SIT:** `2026-10-06T19:22:13.915Z`
- **Registros extraídos:** 750 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c408-calendario-festivo-folklorico-ritual-y-civico-del-municipio/datapackage.yaml) y [`data.csv`](../nodes/c408-calendario-festivo-folklorico-ritual-y-civico-del-municipio/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c408-calendario-festivo-folklorico-ritual-y-civico-del-municipio/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=408&o=c`, API `GET cuadro/408`).
