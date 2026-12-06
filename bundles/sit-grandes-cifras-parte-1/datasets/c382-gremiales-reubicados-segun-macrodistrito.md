---
type: Dataset
title: GREMIALES REUBICADOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GREMIALES REUBICADOS SEGÚN MACRODISTRITO, 2010 -
  2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección Municipal de Gobernabilidad.'
resource: /nodes/c382-gremiales-reubicados-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c382-gremiales-reubicados-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de GREMIALES REUBICADOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=382&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=382
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c382-gremiales-reubicados-segun-macrodistrito/datapackage.yaml
    sha256: 9a29b990e6f184a8f05b4822cf9a7a39b73c352a7d42488ff2ec8ffa14605e38
  distributions:
  - path: /nodes/c382-gremiales-reubicados-segun-macrodistrito/data.csv
    sha256: 636b2bea521630fcdb203b4bd49d0632ed2c204a4896edb350625185255e9cb9
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# GREMIALES REUBICADOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GREMIALES REUBICADOS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `382` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección Municipal de Gobernabilidad
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-07T21:44:42.252Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c382-gremiales-reubicados-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c382-gremiales-reubicados-segun-macrodistrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c382-gremiales-reubicados-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=382&o=c`, API `GET cuadro/382`).
