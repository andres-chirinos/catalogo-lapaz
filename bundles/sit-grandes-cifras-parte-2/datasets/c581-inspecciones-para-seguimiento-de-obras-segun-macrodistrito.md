---
type: Dataset
title: INSPECCIONES PARA SEGUIMIENTO DE OBRAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSPECCIONES PARA SEGUIMIENTO DE OBRAS SEGÚN MACRODISTRITOS,
  2010 - 2021 (p) ((En número)). Fuente: Subalcaldías.'
resource: /nodes/c581-inspecciones-para-seguimiento-de-obras-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c581-inspecciones-para-seguimiento-de-obras-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de INSPECCIONES PARA SEGUIMIENTO DE OBRAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=581&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=581
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c581-inspecciones-para-seguimiento-de-obras-segun-macrodistrito/datapackage.yaml
    sha256: d5c94c1141092b51cbce3fbca35d7a971389e4fd2a8cdfcc7268c81f78c2bede
  distributions:
  - path: /nodes/c581-inspecciones-para-seguimiento-de-obras-segun-macrodistrito/data.csv
    sha256: bdfdc36a1fc7b102092d808d5c2714a7620d1fe7d8896bd7f15386dd678ad15d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INSPECCIONES PARA SEGUIMIENTO DE OBRAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSPECCIONES PARA SEGUIMIENTO DE OBRAS SEGÚN MACRODISTRITOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `581` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Subalcaldías
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T21:09:16.458Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c581-inspecciones-para-seguimiento-de-obras-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c581-inspecciones-para-seguimiento-de-obras-segun-macrodistrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c581-inspecciones-para-seguimiento-de-obras-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=581&o=c`, API `GET cuadro/581`).
