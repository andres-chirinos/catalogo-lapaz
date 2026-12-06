---
type: Dataset
title: CANALES MENORES CONSTRUIDOS Y REPARADOS (1) SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANALES MENORES CONSTRUIDOS Y REPARADOS (1) SEGÚN
  MACRODISTRITO, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Planificación - Línea
  Base de Inversión Histórica.'
resource: /nodes/c443-canales-menores-construidos-y-reparados-1-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c443-canales-menores-construidos-y-reparados-1-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de CANALES MENORES CONSTRUIDOS Y REPARADOS (1) SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=443&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=443
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c443-canales-menores-construidos-y-reparados-1-segun-macrodistrito/datapackage.yaml
    sha256: 025f77e70323d8e7d42703b5364323d0a7345db9801e7d80abea96deb141dedb
  distributions:
  - path: /nodes/c443-canales-menores-construidos-y-reparados-1-segun-macrodistrito/data.csv
    sha256: 710eacd4fc33e8520cbcdc549bb22715e7f32260d6a098c40d048c00bd4f2729
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANALES MENORES CONSTRUIDOS Y REPARADOS (1) SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANALES MENORES CONSTRUIDOS Y REPARADOS (1) SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `443` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Línea Base de Inversión Histórica
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-11T23:40:30.897Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c443-canales-menores-construidos-y-reparados-1-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c443-canales-menores-construidos-y-reparados-1-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) El criterio de cálculo es el número de obras y actividades de drenaje construidas y reparadas

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c443-canales-menores-construidos-y-reparados-1-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=443&o=c`, API `GET cuadro/443`).
