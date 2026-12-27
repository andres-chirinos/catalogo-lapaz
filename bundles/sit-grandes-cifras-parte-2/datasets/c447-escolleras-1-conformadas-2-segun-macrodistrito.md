---
type: Dataset
title: ESCOLLERAS (1) CONFORMADAS (2) SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESCOLLERAS (1) CONFORMADAS (2) SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades
  - Dirección de Reducción del Riesgo de Desastres.'
resource: /nodes/c447-escolleras-1-conformadas-2-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c447-escolleras-1-conformadas-2-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de ESCOLLERAS (1) CONFORMADAS (2) SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=447&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=447
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c447-escolleras-1-conformadas-2-segun-macrodistrito/datapackage.yaml
    sha256: 4efd893bb1065c0eb0899f7c76d7878a438b551e179b553aa23cbd45c49c8837
  distributions:
  - path: /nodes/c447-escolleras-1-conformadas-2-segun-macrodistrito/data.csv
    sha256: af1680fd768883072edb0b5c7ad1bd2f842e65d7e520096c3a053d060c2f84f6
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ESCOLLERAS (1) CONFORMADAS (2) SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESCOLLERAS (1) CONFORMADAS (2) SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `447` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Reducción del Riesgo de Desastres
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-04-23T19:15:21.475Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c447-escolleras-1-conformadas-2-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c447-escolleras-1-conformadas-2-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Escollerado: Medida de mitigación de erosión hídrica que consiste en la colocación de rocas de gran tamaño en forma ordenada para la protección de taludes y regulación de la pendiente de los ríos de forma transversal y/o longitudinal, cuyos vacíos en la estructura son rellenados con el material del sector de trabajo
- (2) Nuevas y reconformadas

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c447-escolleras-1-conformadas-2-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=447&o=c`, API `GET cuadro/447`).
