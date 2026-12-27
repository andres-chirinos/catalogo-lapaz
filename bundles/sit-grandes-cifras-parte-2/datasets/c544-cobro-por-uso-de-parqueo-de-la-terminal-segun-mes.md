---
type: Dataset
title: COBRO POR USO DE PARQUEO DE LA TERMINAL SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COBRO POR USO DE PARQUEO DE LA TERMINAL SEGÚN MES,
  2015 - 2021 (p) ((En número de vehículos y en bolivianos)). Fuente: Entidad Descentralizada Municipal
  Terminal de Buses La Paz.'
resource: /nodes/c544-cobro-por-uso-de-parqueo-de-la-terminal-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c544-cobro-por-uso-de-parqueo-de-la-terminal-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de COBRO POR USO DE PARQUEO DE LA TERMINAL SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=544&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=544
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c544-cobro-por-uso-de-parqueo-de-la-terminal-segun-mes/datapackage.yaml
    sha256: 5e916ec72117d946ad3272bfe42827fd806345847c619c4094f313bdbd3fc13c
  distributions:
  - path: /nodes/c544-cobro-por-uso-de-parqueo-de-la-terminal-segun-mes/data.csv
    sha256: eeaf4ed6aa965340255c1c3718eaba6525236f16e855333a3080af9179fa2393
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2025-12-31'
---

# COBRO POR USO DE PARQUEO DE LA TERMINAL SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COBRO POR USO DE PARQUEO DE LA TERMINAL SEGÚN MES, 2015 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `544` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz
- **Unidad de medida:** (En número de vehículos y en bolivianos)
- **Última actualización SIT:** `2026-11-13T13:51:35.347Z`
- **Registros extraídos:** 264 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c544-cobro-por-uso-de-parqueo-de-la-terminal-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c544-cobro-por-uso-de-parqueo-de-la-terminal-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La información actualizada proviene del cobro por uso de parqueo de la Entidad Descentralizada Municipal Terminal de Buses La Paz, Terminal Central
- Nota 2: Para la gestión 2025 se extrajo los montos a través del SIGEP y se realizo el calculo por el costo de la pre factura

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c544-cobro-por-uso-de-parqueo-de-la-terminal-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=544&o=c`, API `GET cuadro/544`).
