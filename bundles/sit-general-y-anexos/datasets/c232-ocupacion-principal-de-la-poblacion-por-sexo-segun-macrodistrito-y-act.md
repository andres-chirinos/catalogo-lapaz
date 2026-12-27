---
type: Dataset
title: OCUPACIÓN PRINCIPAL DE LA POBLACIÓN POR SEXO, SEGÚN MACRODISTRITO Y ACTIVIDAD ECONÓMICA
description: 'MUNICIPIO DE LA PAZ: OCUPACIÓN PRINCIPAL DE LA POBLACIÓN POR SEXO, SEGÚN MACRODISTRITO Y
  ACTIVIDAD ECONÓMICA, 1992, 2001 Y 2018 ((En porcentaje)). Fuente: Instituto Nacional de Estadística.
  Censo Nacional de Población y Vivienda 1992 y 2001 - Secretaría Municipal de Planificación. Encuesta
  Municipal de Hogares 2018 y 2023.'
resource: /nodes/c232-ocupacion-principal-de-la-poblacion-por-sexo-segun-macrodistrito-y-act/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c232-ocupacion-principal-de-la-poblacion-por-sexo-segun-macrodistrito-y-act/datapackage.yaml
  title: Contrato Frictionless Data Package de OCUPACIÓN PRINCIPAL DE LA POBLACIÓN POR SEXO, SEGÚN MACRODISTRITO
    Y ACTIVIDAD ECONÓMICA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=232&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=232
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c232-ocupacion-principal-de-la-poblacion-por-sexo-segun-macrodistrito-y-act/datapackage.yaml
    sha256: 3a34b7ffad49b57c6eccec7c43ebef114c403538ccdb5b22b0c2b94dcbb9f86a
  distributions:
  - path: /nodes/c232-ocupacion-principal-de-la-poblacion-por-sexo-segun-macrodistrito-y-act/data.csv
    sha256: 77402b934eb6fb4e1bb9b9b0be167d4ce12fa386beb369236810a1bf405bf200
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2023-12-31'
---

# OCUPACIÓN PRINCIPAL DE LA POBLACIÓN POR SEXO, SEGÚN MACRODISTRITO Y ACTIVIDAD ECONÓMICA

MUNICIPIO DE LA PAZ: OCUPACIÓN PRINCIPAL DE LA POBLACIÓN POR SEXO, SEGÚN MACRODISTRITO Y ACTIVIDAD ECONÓMICA, 1992, 2001 Y 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `232` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992 y 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-12T20:03:07.022Z`
- **Registros extraídos:** 680 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c232-ocupacion-principal-de-la-poblacion-por-sexo-segun-macrodistrito-y-act/datapackage.yaml) y [`data.csv`](../nodes/c232-ocupacion-principal-de-la-poblacion-por-sexo-segun-macrodistrito-y-act/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c232-ocupacion-principal-de-la-poblacion-por-sexo-segun-macrodistrito-y-act/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=232&o=c`, API `GET cuadro/232`).
