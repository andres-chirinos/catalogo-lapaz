---
type: Dataset
title: PERSONAS MAYORES DE 18 AÑOS QUE FUERON O SE SINTIERON DISCRIMINADOS, DURANTE LOS ÚLTIMOS 12 MESES
  POR MACRODISTRITO SEGÚN SEXO
description: 'MUNICIPIO DE LA PAZ: PERSONAS MAYORES DE 18 AÑOS QUE FUERON O SE SINTIERON DISCRIMINADOS,
  DURANTE LOS ÚLTIMOS 12 MESES POR MACRODISTRITO SEGÚN SEXO, 2018 ((En porcentaje)). Fuente: Secretaría
  Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta
  Municipal de Hogares 2018 y 2023.'
resource: /nodes/c290-personas-mayores-de-18-anos-que-fueron-o-se-sintieron-discriminados-du/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c290-personas-mayores-de-18-anos-que-fueron-o-se-sintieron-discriminados-du/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS MAYORES DE 18 AÑOS QUE FUERON O SE SINTIERON DISCRIMINADOS,
    DURANTE LOS ÚLTIMOS 12 MESES POR MACRODISTRITO SEGÚN SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=290&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=290
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c290-personas-mayores-de-18-anos-que-fueron-o-se-sintieron-discriminados-du/datapackage.yaml
    sha256: 7f73a5b8eb3975c9ecf7c32f5edd311212b0ae6acbc9861104a6e15986c981c8
  distributions:
  - path: /nodes/c290-personas-mayores-de-18-anos-que-fueron-o-se-sintieron-discriminados-du/data.csv
    sha256: 70d881d9db4e6b710fad0e7758efc08cbde4eb92a2f81aa8a3d69fd77352fbfb
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2023-12-31'
---

# PERSONAS MAYORES DE 18 AÑOS QUE FUERON O SE SINTIERON DISCRIMINADOS, DURANTE LOS ÚLTIMOS 12 MESES POR MACRODISTRITO SEGÚN SEXO

MUNICIPIO DE LA PAZ: PERSONAS MAYORES DE 18 AÑOS QUE FUERON O SE SINTIERON DISCRIMINADOS, DURANTE LOS ÚLTIMOS 12 MESES POR MACRODISTRITO SEGÚN SEXO, 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `290` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-11T23:54:46.551Z`
- **Registros extraídos:** 20 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c290-personas-mayores-de-18-anos-que-fueron-o-se-sintieron-discriminados-du/datapackage.yaml) y [`data.csv`](../nodes/c290-personas-mayores-de-18-anos-que-fueron-o-se-sintieron-discriminados-du/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c290-personas-mayores-de-18-anos-que-fueron-o-se-sintieron-discriminados-du/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=290&o=c`, API `GET cuadro/290`).
