---
type: Dataset
title: TIPO DE TRANSPORTE QUE UTILIZAN LAS PERSONAS SEGÚN MACRODISTRITO
description: 'MUNICIPIO DE LA PAZ: TIPO DE TRANSPORTE QUE UTILIZAN LAS PERSONAS SEGÚN MACRODISTRITO, 2018
  ((En porcentaje)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación, Información
  y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c305-tipo-de-transporte-que-utilizan-las-personas-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c305-tipo-de-transporte-que-utilizan-las-personas-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de TIPO DE TRANSPORTE QUE UTILIZAN LAS PERSONAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=305&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=305
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c305-tipo-de-transporte-que-utilizan-las-personas-segun-macrodistrito/datapackage.yaml
    sha256: 3eb0c583279e9c4db8f9fe5f9dbaeec104a6054598f577f49182a1721ffac347
  distributions:
  - path: /nodes/c305-tipo-de-transporte-que-utilizan-las-personas-segun-macrodistrito/data.csv
    sha256: 3e10598b3157bc4c60a1a4a827cd32939a92e080d1c3afd6d772a19263f8d569
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2023-12-31'
---

# TIPO DE TRANSPORTE QUE UTILIZAN LAS PERSONAS SEGÚN MACRODISTRITO

MUNICIPIO DE LA PAZ: TIPO DE TRANSPORTE QUE UTILIZAN LAS PERSONAS SEGÚN MACRODISTRITO, 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `305` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-12T19:38:13.381Z`
- **Registros extraídos:** 260 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c305-tipo-de-transporte-que-utilizan-las-personas-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c305-tipo-de-transporte-que-utilizan-las-personas-segun-macrodistrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c305-tipo-de-transporte-que-utilizan-las-personas-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=305&o=c`, API `GET cuadro/305`).
