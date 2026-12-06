---
type: Dataset
title: NIVEL DE INSTRUCCIÓN MÁS ALTO ALCANZADO POR LA POBLACIÓN DE 19 AÑOS Y MÁS DE EDAD POR SEXO SEGÚN
  DISTRITO
description: 'MUNICIPIO DE LA PAZ: NIVEL DE INSTRUCCIÓN MÁS ALTO ALCANZADO POR LA POBLACIÓN DE 19 AÑOS
  Y MÁS DE EDAD POR SEXO SEGÚN DISTRITO, 1992, 2001 Y 2018 ((En porcentaje)). Fuente: Instituto Nacional
  de Estadística. Censo Nacional de Población y Vivienda 1992, 2001 - Secretaría Municipal de Planificación.
  Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c240-nivel-de-instruccion-mas-alto-alcanzado-por-la-poblacion-de-19-anos-y/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c240-nivel-de-instruccion-mas-alto-alcanzado-por-la-poblacion-de-19-anos-y/datapackage.yaml
  title: Contrato Frictionless Data Package de NIVEL DE INSTRUCCIÓN MÁS ALTO ALCANZADO POR LA POBLACIÓN
    DE 19 AÑOS Y MÁS DE EDAD POR SEXO SEGÚN DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=240&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=240
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c240-nivel-de-instruccion-mas-alto-alcanzado-por-la-poblacion-de-19-anos-y/datapackage.yaml
    sha256: 2201b278055af307a30a8cedb4893a621470b712bf08ed9b635cc23be0420cc2
  distributions:
  - path: /nodes/c240-nivel-de-instruccion-mas-alto-alcanzado-por-la-poblacion-de-19-anos-y/data.csv
    sha256: 1b20dd7727b1f88075c0fc3f49aa4aed4addafeaa562f9c668abe1781c3a611f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2023-12-31'
---

# NIVEL DE INSTRUCCIÓN MÁS ALTO ALCANZADO POR LA POBLACIÓN DE 19 AÑOS Y MÁS DE EDAD POR SEXO SEGÚN DISTRITO

MUNICIPIO DE LA PAZ: NIVEL DE INSTRUCCIÓN MÁS ALTO ALCANZADO POR LA POBLACIÓN DE 19 AÑOS Y MÁS DE EDAD POR SEXO SEGÚN DISTRITO, 1992, 2001 Y 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `240` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2025-12-08T18:26:04.524Z`
- **Registros extraídos:** 576 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c240-nivel-de-instruccion-mas-alto-alcanzado-por-la-poblacion-de-19-anos-y/datapackage.yaml) y [`data.csv`](../nodes/c240-nivel-de-instruccion-mas-alto-alcanzado-por-la-poblacion-de-19-anos-y/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c240-nivel-de-instruccion-mas-alto-alcanzado-por-la-poblacion-de-19-anos-y/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=240&o=c`, API `GET cuadro/240`).
