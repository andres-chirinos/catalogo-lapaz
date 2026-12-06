---
type: Dataset
title: ÍNDICE DE COSTO DE LA CONSTRUCCIÓN DE EDIFICACIONES RESIDENCIALES, SEGÚN FASE Y COMPONENTE
description: 'DEPARTAMENTO DE LA PAZ: ÍNDICE DE COSTO DE LA CONSTRUCCIÓN DE EDIFICACIONES RESIDENCIALES,
  SEGÚN FASE ((Índice Base Dic-2020)). Fuente: Instituto Nacional de Estadística.'
resource: /nodes/c616-indice-de-costo-de-la-construccion-de-edificaciones-residenciales-segu/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c616-indice-de-costo-de-la-construccion-de-edificaciones-residenciales-segu/datapackage.yaml
  title: Contrato Frictionless Data Package de ÍNDICE DE COSTO DE LA CONSTRUCCIÓN DE EDIFICACIONES RESIDENCIALES,
    SEGÚN FASE Y COMPONENTE
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=616&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=616
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c616-indice-de-costo-de-la-construccion-de-edificaciones-residenciales-segu/datapackage.yaml
    sha256: a8e834d682ecfafe1cdac7f63610d8b9ece82cff1b44f84b94c6cb73ab71d4e8
  distributions:
  - path: /nodes/c616-indice-de-costo-de-la-construccion-de-edificaciones-residenciales-segu/data.csv
    sha256: ed9962895666b61707991ace98c8c81ff1c97cfcc7daad0ac7f77789de336bf6
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2024-12-31'
---

# ÍNDICE DE COSTO DE LA CONSTRUCCIÓN DE EDIFICACIONES RESIDENCIALES, SEGÚN FASE Y COMPONENTE

DEPARTAMENTO DE LA PAZ: ÍNDICE DE COSTO DE LA CONSTRUCCIÓN DE EDIFICACIONES RESIDENCIALES, SEGÚN FASE.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `616` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística
- **Unidad de medida:** (Índice Base Dic-2020)
- **Última actualización SIT:** `2025-07-02T18:23:19.897Z`
- **Registros extraídos:** 88 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c616-indice-de-costo-de-la-construccion-de-edificaciones-residenciales-segu/datapackage.yaml) y [`data.csv`](../nodes/c616-indice-de-costo-de-la-construccion-de-edificaciones-residenciales-segu/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El Índice de Costo de la Construcción se encuentra actualmente en proceso de elaboración por parte del Instituto Nacional de Estadística; por tanto, los resultados presentados son preliminares y están sujetos a ajustes hasta su publicación oficial

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c616-indice-de-costo-de-la-construccion-de-edificaciones-residenciales-segu/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=616&o=c`, API `GET cuadro/616`).
