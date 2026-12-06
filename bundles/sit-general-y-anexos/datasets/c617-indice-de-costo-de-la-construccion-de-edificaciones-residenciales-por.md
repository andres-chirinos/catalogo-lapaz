---
type: Dataset
title: ÍNDICE DE COSTO DE LA CONSTRUCCIÓN DE EDIFICACIONES RESIDENCIALES POR MES
description: 'ÍNDICE DE COSTO DE LA CONSTRUCCIÓN DE EDIFICACIONES RESIDENCIALES POR MES ((Índice Base
  Dic-2020)). Fuente: Instituto Nacional de Estadística.'
resource: /nodes/c617-indice-de-costo-de-la-construccion-de-edificaciones-residenciales-por/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c617-indice-de-costo-de-la-construccion-de-edificaciones-residenciales-por/datapackage.yaml
  title: Contrato Frictionless Data Package de ÍNDICE DE COSTO DE LA CONSTRUCCIÓN DE EDIFICACIONES RESIDENCIALES
    POR MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=617&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=617
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c617-indice-de-costo-de-la-construccion-de-edificaciones-residenciales-por/datapackage.yaml
    sha256: 4bcb8ce49e56d88ff94209ad0b7a10833ce704899affa03fe1f27260949b9889
  distributions:
  - path: /nodes/c617-indice-de-costo-de-la-construccion-de-edificaciones-residenciales-por/data.csv
    sha256: fbe9317d100ab4e35a64dfc6f1d383c9d0d6be92b3177a157c865a748638c92f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2023-01-01'
      end: '2024-12-31'
---

# ÍNDICE DE COSTO DE LA CONSTRUCCIÓN DE EDIFICACIONES RESIDENCIALES POR MES

ÍNDICE DE COSTO DE LA CONSTRUCCIÓN DE EDIFICACIONES RESIDENCIALES POR MES.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `617` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística
- **Unidad de medida:** (Índice Base Dic-2020)
- **Última actualización SIT:** `2025-07-02T16:16:19.129Z`
- **Registros extraídos:** 528 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c617-indice-de-costo-de-la-construccion-de-edificaciones-residenciales-por/datapackage.yaml) y [`data.csv`](../nodes/c617-indice-de-costo-de-la-construccion-de-edificaciones-residenciales-por/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El Índice de Costo de la Construcción se encuentra actualmente en proceso de elaboración por parte del Instituto Nacional de Estadísticas; por tanto, los resultados presentados son preliminares y están sujetos a ajustes hasta su publicación oficial

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c617-indice-de-costo-de-la-construccion-de-edificaciones-residenciales-por/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=617&o=c`, API `GET cuadro/617`).
