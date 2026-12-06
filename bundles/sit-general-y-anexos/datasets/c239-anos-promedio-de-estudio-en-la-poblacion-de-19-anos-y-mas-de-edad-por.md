---
type: Dataset
title: AÑOS PROMEDIO DE ESTUDIO EN LA POBLACIÓN DE 19 AÑOS Y MÁS DE EDAD POR SEXO SEGÚN MACRODISTRITO
  Y DISTRITO
description: 'MUNICIPIO DE LA PAZ: AÑOS PROMEDIO DE ESTUDIO EN LA POBLACIÓN DE 19 AÑOS Y MÁS DE EDAD POR
  SEXO SEGÚN MACRODISTRITO Y DISTRITO 2001 Y 2018 ((En años promedio de estudio)). Fuente: Instituto Nacional
  de Estadística. Censo Nacional de Población y Vivienda 2001 - Secretaría Municipal de Planificación.
  Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c239-anos-promedio-de-estudio-en-la-poblacion-de-19-anos-y-mas-de-edad-por/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c239-anos-promedio-de-estudio-en-la-poblacion-de-19-anos-y-mas-de-edad-por/datapackage.yaml
  title: Contrato Frictionless Data Package de AÑOS PROMEDIO DE ESTUDIO EN LA POBLACIÓN DE 19 AÑOS Y MÁS
    DE EDAD POR SEXO SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=239&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=239
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c239-anos-promedio-de-estudio-en-la-poblacion-de-19-anos-y-mas-de-edad-por/datapackage.yaml
    sha256: bab2032ea10c695d47c59548960ccd8ba5bf9ceadb131cf82c7de714ae52db06
  distributions:
  - path: /nodes/c239-anos-promedio-de-estudio-en-la-poblacion-de-19-anos-y-mas-de-edad-por/data.csv
    sha256: 315970bb83742e5350a530c470c7824f3682c8bbd9142325a4e60815b5d61078
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2001-01-01'
      end: '2023-12-31'
---

# AÑOS PROMEDIO DE ESTUDIO EN LA POBLACIÓN DE 19 AÑOS Y MÁS DE EDAD POR SEXO SEGÚN MACRODISTRITO Y DISTRITO

MUNICIPIO DE LA PAZ: AÑOS PROMEDIO DE ESTUDIO EN LA POBLACIÓN DE 19 AÑOS Y MÁS DE EDAD POR SEXO SEGÚN MACRODISTRITO Y DISTRITO 2001 Y 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `239` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En años promedio de estudio)
- **Última actualización SIT:** `2026-11-12T20:04:29.151Z`
- **Registros extraídos:** 297 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c239-anos-promedio-de-estudio-en-la-poblacion-de-19-anos-y-mas-de-edad-por/datapackage.yaml) y [`data.csv`](../nodes/c239-anos-promedio-de-estudio-en-la-poblacion-de-19-anos-y-mas-de-edad-por/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c239-anos-promedio-de-estudio-en-la-poblacion-de-19-anos-y-mas-de-edad-por/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=239&o=c`, API `GET cuadro/239`).
