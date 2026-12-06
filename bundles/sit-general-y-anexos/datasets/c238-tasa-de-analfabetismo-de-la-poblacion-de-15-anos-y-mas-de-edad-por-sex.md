---
type: Dataset
title: TASA DE ANALFABETISMO DE LA POBLACIÓN DE 15 AÑOS Y MÁS DE EDAD POR SEXO SEGÚN MACRODISTRITO (p)
description: 'MUNICIPIO DE LA PAZ: TASA DE ANALFABETISMO DE LA POBLACIÓN DE 15 AÑOS Y MÁS DE EDAD POR
  SEXO SEGÚN MACRODISTRITO, 1992, 2001 Y 2018 ((En porcentaje)). Fuente: Instituto Nacional de Estadística.
  Censo Nacional de Población y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta
  Municipal de Hogares 2018 y 2023.'
resource: /nodes/c238-tasa-de-analfabetismo-de-la-poblacion-de-15-anos-y-mas-de-edad-por-sex/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c238-tasa-de-analfabetismo-de-la-poblacion-de-15-anos-y-mas-de-edad-por-sex/datapackage.yaml
  title: Contrato Frictionless Data Package de TASA DE ANALFABETISMO DE LA POBLACIÓN DE 15 AÑOS Y MÁS
    DE EDAD POR SEXO SEGÚN MACRODISTRITO (p)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=238&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=238
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c238-tasa-de-analfabetismo-de-la-poblacion-de-15-anos-y-mas-de-edad-por-sex/datapackage.yaml
    sha256: abbf6a8697ba8d8aacd7bc83b85ab8dff07fb5a354da1611ac68a3bbaa9a4e24
  distributions:
  - path: /nodes/c238-tasa-de-analfabetismo-de-la-poblacion-de-15-anos-y-mas-de-edad-por-sex/data.csv
    sha256: aa14bb0f8fc6ac6245a2929cfdcac09a90f604a091763b7bfb1a035a4af60636
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2023-12-31'
---

# TASA DE ANALFABETISMO DE LA POBLACIÓN DE 15 AÑOS Y MÁS DE EDAD POR SEXO SEGÚN MACRODISTRITO (p)

MUNICIPIO DE LA PAZ: TASA DE ANALFABETISMO DE LA POBLACIÓN DE 15 AÑOS Y MÁS DE EDAD POR SEXO SEGÚN MACRODISTRITO, 1992, 2001 Y 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `238` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-12T19:58:15.331Z`
- **Registros extraídos:** 120 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c238-tasa-de-analfabetismo-de-la-poblacion-de-15-anos-y-mas-de-edad-por-sex/datapackage.yaml) y [`data.csv`](../nodes/c238-tasa-de-analfabetismo-de-la-poblacion-de-15-anos-y-mas-de-edad-por-sex/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c238-tasa-de-analfabetismo-de-la-poblacion-de-15-anos-y-mas-de-edad-por-sex/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=238&o=c`, API `GET cuadro/238`).
