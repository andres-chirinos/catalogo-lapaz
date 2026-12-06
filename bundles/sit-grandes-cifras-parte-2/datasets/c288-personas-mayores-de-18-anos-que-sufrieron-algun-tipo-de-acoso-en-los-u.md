---
type: Dataset
title: PERSONAS MAYORES DE 18 AÑOS QUE SUFRIERON ALGÚN TIPO DE ACOSO EN LOS ÚLTIMOS 12 MESES POR MACRODISTRITO
  SEGÚN SEXO
description: 'MUNICIPIO DE LA PAZ: PERSONAS MAYORES DE 18 AÑOS QUE SUFRIERON ALGÚN TIPO DE ACOSO EN LOS
  ÚLTIMOS 12 MESES POR MACRODISTRITO SEGÚN SEXO, 2018 ((En porcentaje)). Fuente: Secretaría Municipal
  de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal
  de Hogares 2018 y 2023.'
resource: /nodes/c288-personas-mayores-de-18-anos-que-sufrieron-algun-tipo-de-acoso-en-los-u/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c288-personas-mayores-de-18-anos-que-sufrieron-algun-tipo-de-acoso-en-los-u/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS MAYORES DE 18 AÑOS QUE SUFRIERON ALGÚN TIPO DE
    ACOSO EN LOS ÚLTIMOS 12 MESES POR MACRODISTRITO SEGÚN SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=288&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=288
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c288-personas-mayores-de-18-anos-que-sufrieron-algun-tipo-de-acoso-en-los-u/datapackage.yaml
    sha256: 6433682971fed9e83906d63e81ae37fd3bc447a0242145bd77ff209e97012d8e
  distributions:
  - path: /nodes/c288-personas-mayores-de-18-anos-que-sufrieron-algun-tipo-de-acoso-en-los-u/data.csv
    sha256: f0b53c97c0498a36aa610416427e617e32077c12f2dedf0632ceb181278556cb
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2023-12-31'
---

# PERSONAS MAYORES DE 18 AÑOS QUE SUFRIERON ALGÚN TIPO DE ACOSO EN LOS ÚLTIMOS 12 MESES POR MACRODISTRITO SEGÚN SEXO

MUNICIPIO DE LA PAZ: PERSONAS MAYORES DE 18 AÑOS QUE SUFRIERON ALGÚN TIPO DE ACOSO EN LOS ÚLTIMOS 12 MESES POR MACRODISTRITO SEGÚN SEXO, 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `288` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-11T23:54:12.092Z`
- **Registros extraídos:** 20 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c288-personas-mayores-de-18-anos-que-sufrieron-algun-tipo-de-acoso-en-los-u/datapackage.yaml) y [`data.csv`](../nodes/c288-personas-mayores-de-18-anos-que-sufrieron-algun-tipo-de-acoso-en-los-u/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c288-personas-mayores-de-18-anos-que-sufrieron-algun-tipo-de-acoso-en-los-u/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=288&o=c`, API `GET cuadro/288`).
