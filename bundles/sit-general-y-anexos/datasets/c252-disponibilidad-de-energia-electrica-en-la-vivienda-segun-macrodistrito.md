---
type: Dataset
title: DISPONIBILIDAD DE ENERGÍA ELÉCTRICA EN LA VIVIENDA SEGÚN MACRODISTRITO Y DISTRITO
description: 'MUNICIPIO DE LA PAZ: DISPONIBILIDAD DE ENERGÍA ELÉCTRICA EN LA VIVIENDA SEGÚN MACRODISTRITO
  Y DISTRITO, 1992, 2001 Y 2018 ((En porcentaje)). Fuente: Instituto Nacional de Estadística. Censo Nacional
  de Población y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares
  2018 y 2023.'
resource: /nodes/c252-disponibilidad-de-energia-electrica-en-la-vivienda-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c252-disponibilidad-de-energia-electrica-en-la-vivienda-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de DISPONIBILIDAD DE ENERGÍA ELÉCTRICA EN LA VIVIENDA SEGÚN
    MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=252&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=252
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c252-disponibilidad-de-energia-electrica-en-la-vivienda-segun-macrodistrito/datapackage.yaml
    sha256: 15af7717ccab8736bdb045ae84c9940a3718d22b3b72a9dd62e056dda575582a
  distributions:
  - path: /nodes/c252-disponibilidad-de-energia-electrica-en-la-vivienda-segun-macrodistrito/data.csv
    sha256: 78f7040e028247efe775dbce747ca03a9c1236b3a8a2697ce267b836101d1767
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2023-12-31'
---

# DISPONIBILIDAD DE ENERGÍA ELÉCTRICA EN LA VIVIENDA SEGÚN MACRODISTRITO Y DISTRITO

MUNICIPIO DE LA PAZ: DISPONIBILIDAD DE ENERGÍA ELÉCTRICA EN LA VIVIENDA SEGÚN MACRODISTRITO Y DISTRITO, 1992, 2001 Y 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `252` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-12T20:19:38.343Z`
- **Registros extraídos:** 132 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c252-disponibilidad-de-energia-electrica-en-la-vivienda-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c252-disponibilidad-de-energia-electrica-en-la-vivienda-segun-macrodistrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c252-disponibilidad-de-energia-electrica-en-la-vivienda-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=252&o=c`, API `GET cuadro/252`).
