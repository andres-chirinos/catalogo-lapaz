---
type: Dataset
title: LISTADO DE UNIDADES EDUCATIVAS EXISTENTES POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE UNIDADES EDUCATIVAS EXISTENTES POR MACRODISTRITO,
  2021 (p) (Unidades educativas). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección de Educación.'
resource: /nodes/c91-listado-de-unidades-educativas-existentes-por-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c91-listado-de-unidades-educativas-existentes-por-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de LISTADO DE UNIDADES EDUCATIVAS EXISTENTES POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=91&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=91
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c91-listado-de-unidades-educativas-existentes-por-macrodistrito/datapackage.yaml
    sha256: 4c25930d6448c81e14e463449f3e02f7d3f335d9d7bdf8e6063e4a8dde3ad8bb
  distributions:
  - path: /nodes/c91-listado-de-unidades-educativas-existentes-por-macrodistrito/data.csv
    sha256: d7755a45481beed9673e9382d4f4f5067aaeb0a4f551e2eee4efe38403b14a70
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# LISTADO DE UNIDADES EDUCATIVAS EXISTENTES POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE UNIDADES EDUCATIVAS EXISTENTES POR MACRODISTRITO, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `91` (Capítulo 4: Anexos)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Educación
- **Unidad de medida:** Unidades educativas
- **Última actualización SIT:** `2026-11-10T20:42:52.673Z`
- **Registros extraídos:** 1828 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c91-listado-de-unidades-educativas-existentes-por-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c91-listado-de-unidades-educativas-existentes-por-macrodistrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c91-listado-de-unidades-educativas-existentes-por-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=91&o=c`, API `GET cuadro/91`).
