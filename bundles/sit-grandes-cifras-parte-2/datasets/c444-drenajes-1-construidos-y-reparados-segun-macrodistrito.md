---
type: Dataset
title: DRENAJES (1) CONSTRUIDOS Y REPARADOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DRENAJES (1) CONSTRUIDOS Y REPARADOS SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades
  - Dirección de Reducción del Riesgo de Desastres.'
resource: /nodes/c444-drenajes-1-construidos-y-reparados-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c444-drenajes-1-construidos-y-reparados-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de DRENAJES (1) CONSTRUIDOS Y REPARADOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=444&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=444
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c444-drenajes-1-construidos-y-reparados-segun-macrodistrito/datapackage.yaml
    sha256: aee0d383308a356e127b6ec300d02ff99704f2eda15a196c19494020c3ecc8e8
  distributions:
  - path: /nodes/c444-drenajes-1-construidos-y-reparados-segun-macrodistrito/data.csv
    sha256: 1b1b6b0283faa21f4f0a0e0caad2203a79355ebbd7584a12dbc44fe9c18e4e4b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# DRENAJES (1) CONSTRUIDOS Y REPARADOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DRENAJES (1) CONSTRUIDOS Y REPARADOS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `444` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Reducción del Riesgo de Desastres
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T19:18:49.498Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c444-drenajes-1-construidos-y-reparados-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c444-drenajes-1-construidos-y-reparados-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Para el cálculo se consideran Bóvedas, Canales, Sumideros y Alcantarillados

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c444-drenajes-1-construidos-y-reparados-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=444&o=c`, API `GET cuadro/444`).
