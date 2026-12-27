---
type: Dataset
title: COBRO A PASAJEROS POR USO DE TERMINAL SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COBRO A PASAJEROS POR USO DE TERMINAL SEGÚN MES,
  2010 - 2021 (p) ((En número de personas y en bolivianos)). Fuente: Entidad Descentralizada Municipal
  Terminal de Buses La Paz.'
resource: /nodes/c537-cobro-a-pasajeros-por-uso-de-terminal-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c537-cobro-a-pasajeros-por-uso-de-terminal-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de COBRO A PASAJEROS POR USO DE TERMINAL SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=537&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=537
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c537-cobro-a-pasajeros-por-uso-de-terminal-segun-mes/datapackage.yaml
    sha256: ae06def56bdc81e89b063612a5455b5761d3483108190791b2cd012ee4a53ed5
  distributions:
  - path: /nodes/c537-cobro-a-pasajeros-por-uso-de-terminal-segun-mes/data.csv
    sha256: 67d37f4717a1ff49e6b6323023da59b0a84cffa35677012a8c6e87f173856dc8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# COBRO A PASAJEROS POR USO DE TERMINAL SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COBRO A PASAJEROS POR USO DE TERMINAL SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `537` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz
- **Unidad de medida:** (En número de personas y en bolivianos)
- **Última actualización SIT:** `2026-09-11T15:46:20.255Z`
- **Registros extraídos:** 384 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c537-cobro-a-pasajeros-por-uso-de-terminal-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c537-cobro-a-pasajeros-por-uso-de-terminal-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Se detalla el cobro de pasajeros por uso terminal según mes, de la Entidad Descentralizada Municipal Terminal de Buses La Paz, de la Terminal Central
- Nota 2: El cobro a pasajeros por uso de terminal se redujo el 2020 y 2021 por la crisis sanitaria por COVID-19
- Nota 3: Para la gestión 2025 se extrajo los montos a través del SIGEP y se realizo el calculo por el costo de la pre factura

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c537-cobro-a-pasajeros-por-uso-de-terminal-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=537&o=c`, API `GET cuadro/537`).
