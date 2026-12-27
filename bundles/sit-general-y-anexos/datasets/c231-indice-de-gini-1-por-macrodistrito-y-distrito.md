---
type: Dataset
title: ÍNDICE DE GINI(1) POR MACRODISTRITO Y DISTRITO
description: 'MUNICIPIO DE LA PAZ: ÍNDICE DE GINI(1) POR MACRODISTRITO Y DISTRITO, 2016. Fuente: Secretaría
  Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta
  Municipal de Hogares SISMA, 2016.'
resource: /nodes/c231-indice-de-gini-1-por-macrodistrito-y-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c231-indice-de-gini-1-por-macrodistrito-y-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de ÍNDICE DE GINI(1) POR MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=231&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=231
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c231-indice-de-gini-1-por-macrodistrito-y-distrito/datapackage.yaml
    sha256: 1a4df5dfa29b9779198ca74dbf9a7dd9c210c62960921127ae92b6e7f6eeccb2
  distributions:
  - path: /nodes/c231-indice-de-gini-1-por-macrodistrito-y-distrito/data.csv
    sha256: 6f25b8ae36ead7b1525c0085143db8ddafb3161b7e2f6cd187e00a8260336f43
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2016-01-01'
      end: '2016-12-31'
---

# ÍNDICE DE GINI(1) POR MACRODISTRITO Y DISTRITO

MUNICIPIO DE LA PAZ: ÍNDICE DE GINI(1) POR MACRODISTRITO Y DISTRITO, 2016.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `231` (Capítulo 2: Información General)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares SISMA, 2016
- **Unidad de medida:** No especificada
- **Última actualización SIT:** `2023-07-12T21:09:26.726Z`
- **Registros extraídos:** 33 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c231-indice-de-gini-1-por-macrodistrito-y-distrito/datapackage.yaml) y [`data.csv`](../nodes/c231-indice-de-gini-1-por-macrodistrito-y-distrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Éste coeficiente es una medida de concentración del ingreso entre los individuos de una región, en un determinado tiempo; el valor resultante está entre 0 y 1, cuanto más cercano sea el valor a 1, mas desigual será la distribución de la renta, cuanto más cercano sea el valor a 0, más igualdad tendrá la distribución de la renta

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c231-indice-de-gini-1-por-macrodistrito-y-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=231&o=c`, API `GET cuadro/231`).
