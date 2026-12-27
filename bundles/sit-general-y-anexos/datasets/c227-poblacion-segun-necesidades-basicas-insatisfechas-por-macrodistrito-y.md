---
type: Dataset
title: POBLACIÓN SEGÚN NECESIDADES BÁSICAS INSATISFECHAS POR MACRODISTRITO Y DISTRITO
description: 'MUNICIPIO DE LA PAZ: POBLACIÓN SEGÚN NECESIDADES BÁSICAS INSATISFECHAS POR MACRODISTRITO
  Y DISTRITO, 2018 ((En porcentaje)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Encuesta Municipal ODS 2018.'
resource: /nodes/c227-poblacion-segun-necesidades-basicas-insatisfechas-por-macrodistrito-y/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c227-poblacion-segun-necesidades-basicas-insatisfechas-por-macrodistrito-y/datapackage.yaml
  title: Contrato Frictionless Data Package de POBLACIÓN SEGÚN NECESIDADES BÁSICAS INSATISFECHAS POR MACRODISTRITO
    Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=227&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=227
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c227-poblacion-segun-necesidades-basicas-insatisfechas-por-macrodistrito-y/datapackage.yaml
    sha256: 3e10ad29c7b424ad32f1aa39d688ed906a28e9b5486eaa18d420c6cde6c162c1
  distributions:
  - path: /nodes/c227-poblacion-segun-necesidades-basicas-insatisfechas-por-macrodistrito-y/data.csv
    sha256: f0f64c9e7fe0889313717f71a73a1614468bb37c6c7c78ea82a26f244d2228f6
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2018-12-31'
---

# POBLACIÓN SEGÚN NECESIDADES BÁSICAS INSATISFECHAS POR MACRODISTRITO Y DISTRITO

MUNICIPIO DE LA PAZ: POBLACIÓN SEGÚN NECESIDADES BÁSICAS INSATISFECHAS POR MACRODISTRITO Y DISTRITO, 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `227` (Capítulo 2: Información General)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal ODS 2018
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-09-30T21:32:51.067Z`
- **Registros extraídos:** 33 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c227-poblacion-segun-necesidades-basicas-insatisfechas-por-macrodistrito-y/datapackage.yaml) y [`data.csv`](../nodes/c227-poblacion-segun-necesidades-basicas-insatisfechas-por-macrodistrito-y/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- NBS: Necesidades Básicas Satisfechas

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c227-poblacion-segun-necesidades-basicas-insatisfechas-por-macrodistrito-y/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=227&o=c`, API `GET cuadro/227`).
