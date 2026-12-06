---
type: Dataset
title: EJECUCIÓN PRESUPUESTARIA POR TIPO DE GASTO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EJECUCIÓN PRESUPUESTARIA POR TIPO DE GASTO, 2010
  - 2021 ((En bolivianos y porcentaje)). Fuente: Secretaría Ejecutiva Municipal de Gestión Eficiente -
  Dirección de Finanzas.'
resource: /nodes/c364-ejecucion-presupuestaria-por-tipo-de-gasto/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c364-ejecucion-presupuestaria-por-tipo-de-gasto/datapackage.yaml
  title: Contrato Frictionless Data Package de EJECUCIÓN PRESUPUESTARIA POR TIPO DE GASTO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=364&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=364
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c364-ejecucion-presupuestaria-por-tipo-de-gasto/datapackage.yaml
    sha256: 571f3449e6eaebadf05bc3ef44bfd7330047a9f6c623bbf012250a2241c811a9
  distributions:
  - path: /nodes/c364-ejecucion-presupuestaria-por-tipo-de-gasto/data.csv
    sha256: bb5e97ba9135a965a9c78818439d8e98ff8fe25cc73c91a7ee31181aa9faf9ed
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# EJECUCIÓN PRESUPUESTARIA POR TIPO DE GASTO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EJECUCIÓN PRESUPUESTARIA POR TIPO DE GASTO, 2010 - 2021.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `364` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal de Gestión Eficiente - Dirección de Finanzas
- **Unidad de medida:** (En bolivianos y porcentaje)
- **Última actualización SIT:** `2026-09-15T15:04:08.410Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c364-ejecucion-presupuestaria-por-tipo-de-gasto/datapackage.yaml) y [`data.csv`](../nodes/c364-ejecucion-presupuestaria-por-tipo-de-gasto/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) La información fue extraída del Sistema de Gestión Pública (SIGEP)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c364-ejecucion-presupuestaria-por-tipo-de-gasto/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=364&o=c`, API `GET cuadro/364`).
