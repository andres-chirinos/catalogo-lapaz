---
type: Dataset
title: PERSONAS QUE CONSULTARON BIBLIOGRAFÍA EN LAS BIBLIOTECAS MUNICIPALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS QUE CONSULTARON BIBLIOGRAFÍA EN LAS BIBLIOTECAS
  MUNICIPALES, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Culturas - Dirección de
  Espacios Culturales y Formación Cultural.'
resource: /nodes/c419-personas-que-consultaron-bibliografia-en-las-bibliotecas-municipales/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c419-personas-que-consultaron-bibliografia-en-las-bibliotecas-municipales/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS QUE CONSULTARON BIBLIOGRAFÍA EN LAS BIBLIOTECAS
    MUNICIPALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=419&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=419
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c419-personas-que-consultaron-bibliografia-en-las-bibliotecas-municipales/datapackage.yaml
    sha256: 1202a339cdd9e4c01d83de68587635cd79a6cd225c3431604cc881e9c250dbb4
  distributions:
  - path: /nodes/c419-personas-que-consultaron-bibliografia-en-las-bibliotecas-municipales/data.csv
    sha256: 6fad85f6ba35118aab3d9841e6dd45c5b44c42ce36bbaf5967de36dba1a53c5c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PERSONAS QUE CONSULTARON BIBLIOGRAFÍA EN LAS BIBLIOTECAS MUNICIPALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS QUE CONSULTARON BIBLIOGRAFÍA EN LAS BIBLIOTECAS MUNICIPALES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `419` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Espacios Culturales y Formación Cultural
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T20:26:12.084Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c419-personas-que-consultaron-bibliografia-en-las-bibliotecas-municipales/datapackage.yaml) y [`data.csv`](../nodes/c419-personas-que-consultaron-bibliografia-en-las-bibliotecas-municipales/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c419-personas-que-consultaron-bibliografia-en-las-bibliotecas-municipales/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=419&o=c`, API `GET cuadro/419`).
