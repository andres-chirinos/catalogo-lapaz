---
type: Dataset
title: PARQUE AUTOMOTOR DOTADO POR EL GAMLP A LA POLICÍA BOLIVIANA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PARQUE AUTOMOTOR DOTADO POR EL GAMLP A LA POLICÍA
  BOLIVIANA, 2010 - 2020 ((En número de vehículos)). Fuente: Secretaría Municipal de Movilidad y Seguridad
  Ciudadana - Dirección de Seguridad Ciudadana.'
resource: /nodes/c462-parque-automotor-dotado-por-el-gamlp-a-la-policia-boliviana/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c462-parque-automotor-dotado-por-el-gamlp-a-la-policia-boliviana/datapackage.yaml
  title: Contrato Frictionless Data Package de PARQUE AUTOMOTOR DOTADO POR EL GAMLP A LA POLICÍA BOLIVIANA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=462&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=462
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c462-parque-automotor-dotado-por-el-gamlp-a-la-policia-boliviana/datapackage.yaml
    sha256: 265aff37247c8bdda0a4a4897e75329e060c825b34b94d51f71d5b0da9a527a0
  distributions:
  - path: /nodes/c462-parque-automotor-dotado-por-el-gamlp-a-la-policia-boliviana/data.csv
    sha256: b3a92083e8073ec7b63fa5cc214fa05bc84ede430959d1f1c6207b5f3d7e6111
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PARQUE AUTOMOTOR DOTADO POR EL GAMLP A LA POLICÍA BOLIVIANA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PARQUE AUTOMOTOR DOTADO POR EL GAMLP A LA POLICÍA BOLIVIANA, 2010 - 2020.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `462` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana
- **Unidad de medida:** (En número de vehículos)
- **Última actualización SIT:** `2026-09-29T22:07:25.485Z`
- **Registros extraídos:** 66 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c462-parque-automotor-dotado-por-el-gamlp-a-la-policia-boliviana/datapackage.yaml) y [`data.csv`](../nodes/c462-parque-automotor-dotado-por-el-gamlp-a-la-policia-boliviana/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: En las gestiones 2015 al 2017, 2021 y 2022, 2023, 2024 Y 2025 no se realizaron dotaciones

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c462-parque-automotor-dotado-por-el-gamlp-a-la-policia-boliviana/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=462&o=c`, API `GET cuadro/462`).
