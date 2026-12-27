---
type: Dataset
title: TRÁMITES CONCLUIDOS RELACIONADOS A ADJUDICACIONES, REVERSIONES, DESGRAVÁMENES Y OTROS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TRÁMITES CONCLUIDOS RELACIONADOS A ADJUDICACIONES,
  REVERSIONES, DESGRAVÁMENES Y OTROS, 2010 - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal
  - Dirección General de Asuntos Jurídicos.'
resource: /nodes/c12-tramites-concluidos-relacionados-a-adjudicaciones-reversiones-desgravam/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c12-tramites-concluidos-relacionados-a-adjudicaciones-reversiones-desgravam/datapackage.yaml
  title: Contrato Frictionless Data Package de TRÁMITES CONCLUIDOS RELACIONADOS A ADJUDICACIONES, REVERSIONES,
    DESGRAVÁMENES Y OTROS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=12&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=12
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c12-tramites-concluidos-relacionados-a-adjudicaciones-reversiones-desgravam/datapackage.yaml
    sha256: 8ba2491862dacae61aafd6763d0dc03d33f1df95e050ee851d1a2a7bd1822cbb
  distributions:
  - path: /nodes/c12-tramites-concluidos-relacionados-a-adjudicaciones-reversiones-desgravam/data.csv
    sha256: 78fad865eb7d6087603da233408871fe7722e0a768e8b90b1d3dd2a2bd9c2ca3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# TRÁMITES CONCLUIDOS RELACIONADOS A ADJUDICACIONES, REVERSIONES, DESGRAVÁMENES Y OTROS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TRÁMITES CONCLUIDOS RELACIONADOS A ADJUDICACIONES, REVERSIONES, DESGRAVÁMENES Y OTROS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `12` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-21T18:41:57.563Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c12-tramites-concluidos-relacionados-a-adjudicaciones-reversiones-desgravam/datapackage.yaml) y [`data.csv`](../nodes/c12-tramites-concluidos-relacionados-a-adjudicaciones-reversiones-desgravam/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) La información registrada inherente a la gestión 2023 tiene como fuente ARCHIVOS que cursan en la Dirección de Análisis Legal y Normativo (DALN)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c12-tramites-concluidos-relacionados-a-adjudicaciones-reversiones-desgravam/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=12&o=c`, API `GET cuadro/12`).
