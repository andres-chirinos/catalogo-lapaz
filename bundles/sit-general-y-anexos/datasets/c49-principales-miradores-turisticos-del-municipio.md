---
type: Dataset
title: PRINCIPALES MIRADORES TURÍSTICOS DEL MUNICIPIO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRINCIPALES MIRADORES TURÍSTICOS DEL MUNICIPIO, 2021
  (p) ((Miradores turísticos)). Fuente: Dirección de Turismo de Altura de la Secretaría Municipal de Ciudad
  Cultural, Turismo de Altura y Economía Naranja..'
resource: /nodes/c49-principales-miradores-turisticos-del-municipio/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c49-principales-miradores-turisticos-del-municipio/datapackage.yaml
  title: Contrato Frictionless Data Package de PRINCIPALES MIRADORES TURÍSTICOS DEL MUNICIPIO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=49&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=49
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c49-principales-miradores-turisticos-del-municipio/datapackage.yaml
    sha256: eab96981c0788c42510338c95b5dcb20e4e631c09ae2691590535e88507dc176
  distributions:
  - path: /nodes/c49-principales-miradores-turisticos-del-municipio/data.csv
    sha256: d47c7ca67579b1ea68d5c6c235284fa678fc60e02e5405f76e5dc75e8c5a5fbf
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# PRINCIPALES MIRADORES TURÍSTICOS DEL MUNICIPIO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRINCIPALES MIRADORES TURÍSTICOS DEL MUNICIPIO, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `49` (Capítulo 4: Anexos)
- **Fuente institucional:** Dirección de Turismo de Altura de la Secretaría Municipal de Ciudad Cultural, Turismo de Altura y Economía Naranja.
- **Unidad de medida:** (Miradores turísticos)
- **Última actualización SIT:** `2026-09-11T18:47:58.347Z`
- **Registros extraídos:** 83 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c49-principales-miradores-turisticos-del-municipio/datapackage.yaml) y [`data.csv`](../nodes/c49-principales-miradores-turisticos-del-municipio/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Solamente se consideran aquellos miradores ubicados en el área urbana de acuerdo al Inventario del Patrimonio Turístico del Municipio de La Paz 2025

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c49-principales-miradores-turisticos-del-municipio/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=49&o=c`, API `GET cuadro/49`).
