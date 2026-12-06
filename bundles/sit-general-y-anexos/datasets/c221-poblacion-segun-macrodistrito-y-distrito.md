---
type: Dataset
title: POBLACIÓN SEGÚN MACRODISTRITO Y DISTRITO
description: 'MUNICIPIO DE LA PAZ: POBLACIÓN SEGÚN MACRODISTRITO Y DISTRITO, 1992, 2001 y 2022(1) ((En
  número de habitantes)). Fuente: Secretaría Municipal de Planificación - Instituto Nacional de Estadística.
  Censo Nacional de Población y Vivienda 1992, 2001.'
resource: /nodes/c221-poblacion-segun-macrodistrito-y-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c221-poblacion-segun-macrodistrito-y-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de POBLACIÓN SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=221&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=221
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c221-poblacion-segun-macrodistrito-y-distrito/datapackage.yaml
    sha256: 76f4f820a239ed801f0d9b6623e0b34e24a415495bc8e441ff7c127c5d90b252
  distributions:
  - path: /nodes/c221-poblacion-segun-macrodistrito-y-distrito/data.csv
    sha256: f27ca242c8f510d6cb3ef3bb2103a48ef5cac9f60d217fb644cb48a97943564f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2025-12-31'
---

# POBLACIÓN SEGÚN MACRODISTRITO Y DISTRITO

MUNICIPIO DE LA PAZ: POBLACIÓN SEGÚN MACRODISTRITO Y DISTRITO, 1992, 2001 y 2022(1).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `221` (Capítulo 2: Información General)
- **Fuente institucional:** Secretaría Municipal de Planificación - Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001
- **Unidad de medida:** (En número de habitantes)
- **Última actualización SIT:** `2026-09-23T15:32:59.838Z`
- **Registros extraídos:** 27 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c221-poblacion-segun-macrodistrito-y-distrito/datapackage.yaml) y [`data.csv`](../nodes/c221-poblacion-segun-macrodistrito-y-distrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Proyecciones de población realizadas en base a la tasa de crecimiento intercensal 1992 - 2001 en el Municipio de La Paz (1,11%)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c221-poblacion-segun-macrodistrito-y-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=221&o=c`, API `GET cuadro/221`).
