---
type: Dataset
title: RESIDUOS TRANSPORTADOS AL RELLENO SANITARIO POR PARTICULARES SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESIDUOS TRANSPORTADOS AL RELLENO SANITARIO POR PARTICULARES
  SEGÚN MES, 2010 - 2021 (p) ((En toneladas métricas)). Fuente: Sistema de Regulación y Supervisión Municipal.'
resource: /nodes/c513-residuos-transportados-al-relleno-sanitario-por-particulares-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c513-residuos-transportados-al-relleno-sanitario-por-particulares-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de RESIDUOS TRANSPORTADOS AL RELLENO SANITARIO POR PARTICULARES
    SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=513&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=513
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c513-residuos-transportados-al-relleno-sanitario-por-particulares-segun-mes/datapackage.yaml
    sha256: 38c72adbc9863533f9f10906c173db7e8b71dd00872237508005b185cedfe4df
  distributions:
  - path: /nodes/c513-residuos-transportados-al-relleno-sanitario-por-particulares-segun-mes/data.csv
    sha256: 61842595ab2a9df2c3f850370bf1ffe50e38c96e2fa46d8d3e851c8cc17c76e5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RESIDUOS TRANSPORTADOS AL RELLENO SANITARIO POR PARTICULARES SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RESIDUOS TRANSPORTADOS AL RELLENO SANITARIO POR PARTICULARES SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `513` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En toneladas métricas)
- **Última actualización SIT:** `2026-10-14T21:35:12.691Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c513-residuos-transportados-al-relleno-sanitario-por-particulares-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c513-residuos-transportados-al-relleno-sanitario-por-particulares-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Los residuos considerados en este cuadro, son aquellos transportados por particulares (cualquier persona o empresa ajena a la concesión)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c513-residuos-transportados-al-relleno-sanitario-por-particulares-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=513&o=c`, API `GET cuadro/513`).
