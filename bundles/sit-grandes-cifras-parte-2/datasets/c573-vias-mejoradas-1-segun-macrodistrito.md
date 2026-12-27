---
type: Dataset
title: VÍAS MEJORADAS (1) SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VÍAS MEJORADAS (1) SEGÚN MACRODISTRITO, 2010 - 2021
  (p) ((En número)). Fuente: Subalcaldias.'
resource: /nodes/c573-vias-mejoradas-1-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c573-vias-mejoradas-1-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de VÍAS MEJORADAS (1) SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=573&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=573
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c573-vias-mejoradas-1-segun-macrodistrito/datapackage.yaml
    sha256: afb5d13c321767e8ed9c5107b18e7af564889b851d291732ce2e9e8357c31b94
  distributions:
  - path: /nodes/c573-vias-mejoradas-1-segun-macrodistrito/data.csv
    sha256: cb6095c449c5c2aff7034ebd3311fe0bbeaff6679b0f59dea3799ef6fab5ded6
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# VÍAS MEJORADAS (1) SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VÍAS MEJORADAS (1) SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `573` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Subalcaldias
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T23:00:06.832Z`
- **Registros extraídos:** 160 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c573-vias-mejoradas-1-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c573-vias-mejoradas-1-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) El número de vías mejoradas fue estimado con base al número de carpetas de este rubro; este criterio es aplicado toda vez que a nivel de operaciones existe la tendencia a utilizar registros genéricos que no precisan la ubicación y dimensión exacta
- Nota: Desde la gestión 2022 se consideran obras con "actas de recepción definitiva" por gestión

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c573-vias-mejoradas-1-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=573&o=c`, API `GET cuadro/573`).
