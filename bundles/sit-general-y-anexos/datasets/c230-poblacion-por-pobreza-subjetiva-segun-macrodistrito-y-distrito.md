---
type: Dataset
title: POBLACIÓN POR POBREZA SUBJETIVA SEGÚN MACRODISTRITO Y DISTRITO
description: 'MUNICIPIO DE LA PAZ: POBLACIÓN POR POBREZA SUBJETIVA SEGÚN MACRODISTRITO Y DISTRITO, 2018
  ((En porcentaje)). Fuente: Secretaría Municipal de Planificación - Dirección Investigación Información
  y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c230-poblacion-por-pobreza-subjetiva-segun-macrodistrito-y-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c230-poblacion-por-pobreza-subjetiva-segun-macrodistrito-y-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de POBLACIÓN POR POBREZA SUBJETIVA SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=230&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=230
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c230-poblacion-por-pobreza-subjetiva-segun-macrodistrito-y-distrito/datapackage.yaml
    sha256: 2ecb038917686291cc3abb4b12234a03a6e91974f77a38221ba43da3d7ade7e3
  distributions:
  - path: /nodes/c230-poblacion-por-pobreza-subjetiva-segun-macrodistrito-y-distrito/data.csv
    sha256: 4ea6f91a7ea3b5c2a16d7d3d56a9df4172a75d7c7d35957669dc6ce754b7ba59
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2023-12-31'
---

# POBLACIÓN POR POBREZA SUBJETIVA SEGÚN MACRODISTRITO Y DISTRITO

MUNICIPIO DE LA PAZ: POBLACIÓN POR POBREZA SUBJETIVA SEGÚN MACRODISTRITO Y DISTRITO, 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `230` (Capítulo 2: Información General)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección Investigación Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-12T20:03:25.471Z`
- **Registros extraídos:** 264 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c230-poblacion-por-pobreza-subjetiva-segun-macrodistrito-y-distrito/datapackage.yaml) y [`data.csv`](../nodes/c230-poblacion-por-pobreza-subjetiva-segun-macrodistrito-y-distrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c230-poblacion-por-pobreza-subjetiva-segun-macrodistrito-y-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=230&o=c`, API `GET cuadro/230`).
