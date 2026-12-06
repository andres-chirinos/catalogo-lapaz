---
type: Dataset
title: TRÁMITES ATENDIDOS Y CONTRATOS REQUERIDOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TRÁMITES ATENDIDOS Y CONTRATOS REQUERIDOS, 2010 -
  2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos.'
resource: /nodes/c17-tramites-atendidos-y-contratos-requeridos/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c17-tramites-atendidos-y-contratos-requeridos/datapackage.yaml
  title: Contrato Frictionless Data Package de TRÁMITES ATENDIDOS Y CONTRATOS REQUERIDOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=17&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=17
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c17-tramites-atendidos-y-contratos-requeridos/datapackage.yaml
    sha256: 4f4c2831306336b8f49e7680dd59eee4e3bc0e6e6f7326946d988acae91cbf5c
  distributions:
  - path: /nodes/c17-tramites-atendidos-y-contratos-requeridos/data.csv
    sha256: d6e84a0e5eba149634a2e82ecb6e76f734db550f801d383d744f5d6f632a14a6
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# TRÁMITES ATENDIDOS Y CONTRATOS REQUERIDOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TRÁMITES ATENDIDOS Y CONTRATOS REQUERIDOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `17` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-21T18:38:36.888Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c17-tramites-atendidos-y-contratos-requeridos/datapackage.yaml) y [`data.csv`](../nodes/c17-tramites-atendidos-y-contratos-requeridos/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La información de tramites atendidos hasta 2021 corresponde a las atendidas por la la Dirección de Análisis Legal y Normativo; en las gestiones posteriores se consideran los tramites atendidos por la Dirección General de Asuntos Jurídicos
- (1) Son las revisiones que se realizan a las diferentes hojas de ruta, tanto internas como externas
- (2) Son las revisiones que se realizan a los contratos proyectados por las diferentes unidades organizacionales

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c17-tramites-atendidos-y-contratos-requeridos/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=17&o=c`, API `GET cuadro/17`).
