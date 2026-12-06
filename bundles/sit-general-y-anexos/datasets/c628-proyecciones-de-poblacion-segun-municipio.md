---
type: Dataset
title: PROYECCIONES DE POBLACIÓN SEGÚN MUNICIPIO
description: 'BOLIVIA: PROYECCIONES DE POBLACIÓN SEGÚN MUNICIPIO, 2012 - 2022 (pry) ((En número de personas)).
  Fuente: Instituto Nacional de Estadística. Estimaciones y Proyecciones de Población, Revisión 2020.
  Ministerio de Salud y Deportes - Ministerio de Educación.'
resource: /nodes/c628-proyecciones-de-poblacion-segun-municipio/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c628-proyecciones-de-poblacion-segun-municipio/datapackage.yaml
  title: Contrato Frictionless Data Package de PROYECCIONES DE POBLACIÓN SEGÚN MUNICIPIO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=628&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=628
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c628-proyecciones-de-poblacion-segun-municipio/datapackage.yaml
    sha256: 1dcb40e39d0e0d71521f7a14e8c06adf4c82720195dd9e2c610f8c2899d3b593
  distributions:
  - path: /nodes/c628-proyecciones-de-poblacion-segun-municipio/data.csv
    sha256: 643f3cbc035fb3d8704f3fa3825b95f82c28234970c58ac2826d5fc416d20e73
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2024-01-01'
      end: '2034-12-31'
---

# PROYECCIONES DE POBLACIÓN SEGÚN MUNICIPIO

BOLIVIA: PROYECCIONES DE POBLACIÓN SEGÚN MUNICIPIO, 2012 - 2022 (pry).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `628` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística. Estimaciones y Proyecciones de Población, Revisión 2020. Ministerio de Salud y Deportes - Ministerio de Educación
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-11-10T22:26:06.284Z`
- **Registros extraídos:** 121 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c628-proyecciones-de-poblacion-segun-municipio/datapackage.yaml) y [`data.csv`](../nodes/c628-proyecciones-de-poblacion-segun-municipio/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Los datos de este cuadro corresponden a una selección de los municipios del área metropolitana en base a la ultima revisión 2024 publicada por el Instituto Nacional de Estadística

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c628-proyecciones-de-poblacion-segun-municipio/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=628&o=c`, API `GET cuadro/628`).
