---
type: Dataset
title: POBLACIÓN EN CONDICIÓN DE POBREZA POR INGRESO SEGÚN MACRODISTRITO Y DISTRITO
description: 'MUNICIPIO DE LA PAZ: POBLACIÓN EN CONDICIÓN DE POBREZA POR INGRESO SEGÚN MACRODISTRITO Y
  DISTRITO, 2016 ((En porcentaje)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Encuesta Municipal de Hogares, 2023.'
resource: /nodes/c228-poblacion-en-condicion-de-pobreza-por-ingreso-segun-macrodistrito-y-di/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c228-poblacion-en-condicion-de-pobreza-por-ingreso-segun-macrodistrito-y-di/datapackage.yaml
  title: Contrato Frictionless Data Package de POBLACIÓN EN CONDICIÓN DE POBREZA POR INGRESO SEGÚN MACRODISTRITO
    Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=228&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=228
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c228-poblacion-en-condicion-de-pobreza-por-ingreso-segun-macrodistrito-y-di/datapackage.yaml
    sha256: 00ae886ced42ea141998de57ba66a26fd8233f07f55f32ef195a15abf4ef61e1
  distributions:
  - path: /nodes/c228-poblacion-en-condicion-de-pobreza-por-ingreso-segun-macrodistrito-y-di/data.csv
    sha256: d2482e26d541304e087ee470699c9a882ff2da7e942f0d14922703ef3744ea55
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2016-01-01'
      end: '2023-12-31'
---

# POBLACIÓN EN CONDICIÓN DE POBREZA POR INGRESO SEGÚN MACRODISTRITO Y DISTRITO

MUNICIPIO DE LA PAZ: POBLACIÓN EN CONDICIÓN DE POBREZA POR INGRESO SEGÚN MACRODISTRITO Y DISTRITO, 2016.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `228` (Capítulo 2: Información General)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares, 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-12T20:03:47.013Z`
- **Registros extraídos:** 264 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c228-poblacion-en-condicion-de-pobreza-por-ingreso-segun-macrodistrito-y-di/datapackage.yaml) y [`data.csv`](../nodes/c228-poblacion-en-condicion-de-pobreza-por-ingreso-segun-macrodistrito-y-di/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c228-poblacion-en-condicion-de-pobreza-por-ingreso-segun-macrodistrito-y-di/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=228&o=c`, API `GET cuadro/228`).
