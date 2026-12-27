---
type: Dataset
title: COBRO POR SALIDA DE BUSES DE LA TERMINAL SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COBRO POR SALIDA DE BUSES DE LA TERMINAL SEGÚN MES,
  2010 - 2021 (p) ((En número de buses y en bolivianos)). Fuente: Entidad Descentralizada Municipal Terminal
  de Buses La Paz.'
resource: /nodes/c539-cobro-por-salida-de-buses-de-la-terminal-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c539-cobro-por-salida-de-buses-de-la-terminal-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de COBRO POR SALIDA DE BUSES DE LA TERMINAL SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=539&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=539
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c539-cobro-por-salida-de-buses-de-la-terminal-segun-mes/datapackage.yaml
    sha256: 1448673c90092ef45c9c1080e872212582903ea4a7d240e4146cd7471cbd5c3c
  distributions:
  - path: /nodes/c539-cobro-por-salida-de-buses-de-la-terminal-segun-mes/data.csv
    sha256: 660b8f3bf6403e4da4410e625c71983d8063ce8cde45dde0c86cbe60f975aaea
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# COBRO POR SALIDA DE BUSES DE LA TERMINAL SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COBRO POR SALIDA DE BUSES DE LA TERMINAL SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `539` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz
- **Unidad de medida:** (En número de buses y en bolivianos)
- **Última actualización SIT:** `2026-11-13T13:53:07.423Z`
- **Registros extraídos:** 384 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c539-cobro-por-salida-de-buses-de-la-terminal-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c539-cobro-por-salida-de-buses-de-la-terminal-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La información actualizada proviene del Cobro por salida de buses de la Entidad Descentralizada Municipal Terminal de Buses La Paz, Terminal Central
- Nota 2: Para la gestión 2025 se extrajo los montos a través del SIGEP y se realizo el calculo por el costo de la pre factura

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c539-cobro-por-salida-de-buses-de-la-terminal-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=539&o=c`, API `GET cuadro/539`).
