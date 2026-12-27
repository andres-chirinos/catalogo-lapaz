---
type: Dataset
title: PROCESAMIENTO DE DENUNCIAS, QUEJAS Y/O RECLAMOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESAMIENTO DE DENUNCIAS, QUEJAS Y/O RECLAMOS,
  2010 - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Unidad de Transparencia y Lucha
  Contra la Corrupción.'
resource: /nodes/c16-procesamiento-de-denuncias-quejas-y-o-reclamos/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c16-procesamiento-de-denuncias-quejas-y-o-reclamos/datapackage.yaml
  title: Contrato Frictionless Data Package de PROCESAMIENTO DE DENUNCIAS, QUEJAS Y/O RECLAMOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=16&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=16
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c16-procesamiento-de-denuncias-quejas-y-o-reclamos/datapackage.yaml
    sha256: b11eacd109bc188696dd9d4dbebb570f1e23618091080da33fd6e67367083590
  distributions:
  - path: /nodes/c16-procesamiento-de-denuncias-quejas-y-o-reclamos/data.csv
    sha256: 539be7453f717daf43193e96086ed6e565f15496e1ce8e52eead3a1892ab763b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROCESAMIENTO DE DENUNCIAS, QUEJAS Y/O RECLAMOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESAMIENTO DE DENUNCIAS, QUEJAS Y/O RECLAMOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `16` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Unidad de Transparencia y Lucha Contra la Corrupción
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-03T20:53:06.722Z`
- **Registros extraídos:** 176 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c16-procesamiento-de-denuncias-quejas-y-o-reclamos/datapackage.yaml) y [`data.csv`](../nodes/c16-procesamiento-de-denuncias-quejas-y-o-reclamos/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: En las gestiones 2024 y 2025, no se llevó a cabo capacitaciones en procesos de sensibilización sobre Transparencia y Ética Pública

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c16-procesamiento-de-denuncias-quejas-y-o-reclamos/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=16&o=c`, API `GET cuadro/16`).
