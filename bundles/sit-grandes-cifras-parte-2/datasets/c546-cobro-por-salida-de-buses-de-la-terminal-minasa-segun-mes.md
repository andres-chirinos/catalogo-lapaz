---
type: Dataset
title: COBRO POR SALIDA DE BUSES DE LA TERMINAL MINASA, SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COBRO POR SALIDA DE BUSES DE LA TERMINAL MINASA,
  SEGÚN MES, 2017 - 2021 (p) ((En número de buses y en bolivianos)). Fuente: Entidad Descentralizada Municipal
  Terminal de Buses La Paz - Terminal Minasa.'
resource: /nodes/c546-cobro-por-salida-de-buses-de-la-terminal-minasa-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c546-cobro-por-salida-de-buses-de-la-terminal-minasa-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de COBRO POR SALIDA DE BUSES DE LA TERMINAL MINASA, SEGÚN
    MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=546&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=546
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c546-cobro-por-salida-de-buses-de-la-terminal-minasa-segun-mes/datapackage.yaml
    sha256: 35635528df45d0bb8b54b26a7fa32c462451d8e6e6100b20dc3b390d54302799
  distributions:
  - path: /nodes/c546-cobro-por-salida-de-buses-de-la-terminal-minasa-segun-mes/data.csv
    sha256: 9b8b26248b10432f2d6fc8c8e7e04d8d2f92241a41dcc2313a60a68b08bee334
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2017-01-01'
      end: '2025-12-31'
---

# COBRO POR SALIDA DE BUSES DE LA TERMINAL MINASA, SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COBRO POR SALIDA DE BUSES DE LA TERMINAL MINASA, SEGÚN MES, 2017 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `546` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz - Terminal Minasa
- **Unidad de medida:** (En número de buses y en bolivianos)
- **Última actualización SIT:** `2026-11-13T13:50:40.615Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c546-cobro-por-salida-de-buses-de-la-terminal-minasa-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c546-cobro-por-salida-de-buses-de-la-terminal-minasa-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En la gestión 2021 no se realizó el cobro por salida de buses en la Termina Minasa
- Nota 2: Para la gestión 2022 del mes de enero a septiembre, la terminal de Minasa si bien se tuvo ingresos por otros rubros en las fechas mencionadas no se contaba con la herramienta legal con la que se pueda cobrar la salida de buses. De octubre en adelante ya se cuenta con norma que pueda realizar este cobro
- Nota3: Para la gestión 2025 se extrajo los montos a través del SIGEP y se realizo el calculo por el costo de la pre factura

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c546-cobro-por-salida-de-buses-de-la-terminal-minasa-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=546&o=c`, API `GET cuadro/546`).
