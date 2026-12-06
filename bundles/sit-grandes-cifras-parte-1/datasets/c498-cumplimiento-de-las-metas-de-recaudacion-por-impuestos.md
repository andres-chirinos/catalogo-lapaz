---
type: Dataset
title: CUMPLIMIENTO DE LAS METAS DE RECAUDACIÓN POR IMPUESTOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CUMPLIMIENTO DE LAS METAS DE RECAUDACIÓN POR IMPUESTOS,
  2010 - 2021 (p) ((En bolivianos y porcentaje)). Fuente: Administración Tributaria Municipal.'
resource: /nodes/c498-cumplimiento-de-las-metas-de-recaudacion-por-impuestos/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c498-cumplimiento-de-las-metas-de-recaudacion-por-impuestos/datapackage.yaml
  title: Contrato Frictionless Data Package de CUMPLIMIENTO DE LAS METAS DE RECAUDACIÓN POR IMPUESTOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=498&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=498
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c498-cumplimiento-de-las-metas-de-recaudacion-por-impuestos/datapackage.yaml
    sha256: 4113aa6ea8ca37d1995b5a622162ec5cf6aa639a8382b6cae4b1a86667d27028
  distributions:
  - path: /nodes/c498-cumplimiento-de-las-metas-de-recaudacion-por-impuestos/data.csv
    sha256: a4afc8b9b99b3e0a19a8fcff32fc7c1c2a5c33fb3d9b74fc7c22d4a4e36f8ad2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CUMPLIMIENTO DE LAS METAS DE RECAUDACIÓN POR IMPUESTOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CUMPLIMIENTO DE LAS METAS DE RECAUDACIÓN POR IMPUESTOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `498` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Administración Tributaria Municipal
- **Unidad de medida:** (En bolivianos y porcentaje)
- **Última actualización SIT:** `2026-09-21T15:55:54.578Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c498-cumplimiento-de-las-metas-de-recaudacion-por-impuestos/datapackage.yaml) y [`data.csv`](../nodes/c498-cumplimiento-de-las-metas-de-recaudacion-por-impuestos/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Cuadro de comportamiento de ingresos corrientes al 31 de Diciembre de la gestión correspondiente.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c498-cumplimiento-de-las-metas-de-recaudacion-por-impuestos/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=498&o=c`, API `GET cuadro/498`).
