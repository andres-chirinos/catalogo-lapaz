---
type: Dataset
title: INVERSIÓN PÚBLICA EJECUTADA POR DEPARTAMENTO
description: 'BOLIVIA: INVERSIÓN PÚBLICA EJECUTADA POR DEPARTAMENTO, 2010 - 2020 ((En miles de dólares
  americanos)). Fuente: Ministerio de Planificación del Desarrollo - Viceministerio de Inversión Pública
  y Financiamiento Externo.'
resource: /nodes/c257-inversion-publica-ejecutada-por-departamento/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c257-inversion-publica-ejecutada-por-departamento/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PÚBLICA EJECUTADA POR DEPARTAMENTO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=257&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=257
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c257-inversion-publica-ejecutada-por-departamento/datapackage.yaml
    sha256: 66d6d43ae7624e6116aa7846cd1132def15f610d7b6cb6b76562703bf3f89917
  distributions:
  - path: /nodes/c257-inversion-publica-ejecutada-por-departamento/data.csv
    sha256: 3f04816fbc3af0e8c58bf5d7286a9916d135fdb143a5793ebf0be159a5833a21
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
---

# INVERSIÓN PÚBLICA EJECUTADA POR DEPARTAMENTO

BOLIVIA: INVERSIÓN PÚBLICA EJECUTADA POR DEPARTAMENTO, 2010 - 2020.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `257` (Capítulo 2: Información General)
- **Fuente institucional:** Ministerio de Planificación del Desarrollo - Viceministerio de Inversión Pública y Financiamiento Externo
- **Unidad de medida:** (En miles de dólares americanos)
- **Última actualización SIT:** `2025-08-14T15:45:58.283Z`
- **Registros extraídos:** 150 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c257-inversion-publica-ejecutada-por-departamento/datapackage.yaml) y [`data.csv`](../nodes/c257-inversion-publica-ejecutada-por-departamento/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir de 1992 se incluye la inversión del FIS, y desde 1995 incluye la estimación de Gobiernos Municipales
- Nota 2: El Año 2010 incluye la ejecución de Gobiernos Autónomos Municipales

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c257-inversion-publica-ejecutada-por-departamento/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=257&o=c`, API `GET cuadro/257`).
