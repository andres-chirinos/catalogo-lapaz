---
type: Dataset
title: POBLACIÓN POR SEXO SEGÚN GRUPOS DE EDAD
description: 'MUNICIPIO DE LA PAZ: POBLACIÓN POR SEXO SEGÚN GRUPOS DE EDAD, 1992,2001,2012,2023 ((En número
  de habitantes)). Fuente: Secretaría Municipal de Planificación - Instituto Nacional de Estadística.
  Censo Nacional de Población y Vivienda 1992, 2001.'
resource: /nodes/c220-poblacion-por-sexo-segun-grupos-de-edad/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c220-poblacion-por-sexo-segun-grupos-de-edad/datapackage.yaml
  title: Contrato Frictionless Data Package de POBLACIÓN POR SEXO SEGÚN GRUPOS DE EDAD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=220&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=220
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c220-poblacion-por-sexo-segun-grupos-de-edad/datapackage.yaml
    sha256: 4e11b8a7cd1334bb91502909938560fb11048f164ca3444c0efcd5d3f3651101
  distributions:
  - path: /nodes/c220-poblacion-por-sexo-segun-grupos-de-edad/data.csv
    sha256: 8f911c4897254088c190228396e4acba8cb257b0ffc9e9c9126b467a4c71a254
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2025-12-31'
---

# POBLACIÓN POR SEXO SEGÚN GRUPOS DE EDAD

MUNICIPIO DE LA PAZ: POBLACIÓN POR SEXO SEGÚN GRUPOS DE EDAD, 1992,2001,2012,2023.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `220` (Capítulo 2: Información General)
- **Fuente institucional:** Secretaría Municipal de Planificación - Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001
- **Unidad de medida:** (En número de habitantes)
- **Última actualización SIT:** `2026-09-23T22:24:02.778Z`
- **Registros extraídos:** 216 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c220-poblacion-por-sexo-segun-grupos-de-edad/datapackage.yaml) y [`data.csv`](../nodes/c220-poblacion-por-sexo-segun-grupos-de-edad/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La información de las gestiones 1992 y 2001 corresponden a información censal. Para la gestión 2025 se proyectó la población en base a la tasa de crecimiento intercensal 1992 - 2001
- pry: Proyectado

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c220-poblacion-por-sexo-segun-grupos-de-edad/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=220&o=c`, API `GET cuadro/220`).
