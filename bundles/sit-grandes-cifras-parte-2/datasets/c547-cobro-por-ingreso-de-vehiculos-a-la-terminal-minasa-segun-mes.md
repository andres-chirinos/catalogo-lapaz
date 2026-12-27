---
type: Dataset
title: COBRO POR INGRESO DE VEHÍCULOS A LA TERMINAL MINASA SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COBRO POR INGRESO DE VEHÍCULOS A LA TERMINAL MINASA
  SEGÚN MES, 2017 - 2021 (p) ((En número de vehículos y en bolivianos)). Fuente: Entidad Descentralizada
  Municipal Terminal de Buses La Paz - Terminal Minasa.'
resource: /nodes/c547-cobro-por-ingreso-de-vehiculos-a-la-terminal-minasa-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c547-cobro-por-ingreso-de-vehiculos-a-la-terminal-minasa-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de COBRO POR INGRESO DE VEHÍCULOS A LA TERMINAL MINASA SEGÚN
    MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=547&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=547
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c547-cobro-por-ingreso-de-vehiculos-a-la-terminal-minasa-segun-mes/datapackage.yaml
    sha256: 348eec252b8d24b4a18d9a7ec0f8b6fd727029553808ba432d6baace8d39b71c
  distributions:
  - path: /nodes/c547-cobro-por-ingreso-de-vehiculos-a-la-terminal-minasa-segun-mes/data.csv
    sha256: 1de65c269e63f8feb1bb3c3da1432f2f66544cf600248527821358c0ced06676
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2017-01-01'
      end: '2025-12-31'
---

# COBRO POR INGRESO DE VEHÍCULOS A LA TERMINAL MINASA SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COBRO POR INGRESO DE VEHÍCULOS A LA TERMINAL MINASA SEGÚN MES, 2017 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `547` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz - Terminal Minasa
- **Unidad de medida:** (En número de vehículos y en bolivianos)
- **Última actualización SIT:** `2026-09-11T15:50:44.030Z`
- **Registros extraídos:** 216 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c547-cobro-por-ingreso-de-vehiculos-a-la-terminal-minasa-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c547-cobro-por-ingreso-de-vehiculos-a-la-terminal-minasa-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Para la gestión 2025 se extrajo los montos a través del SIGEP y se realizo el calculo por el costo de la pre factura

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c547-cobro-por-ingreso-de-vehiculos-a-la-terminal-minasa-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=547&o=c`, API `GET cuadro/547`).
