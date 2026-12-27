---
type: Dataset
title: COBRO POR INGRESO DE VEHÍCULOS A LA TERMINAL SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COBRO POR INGRESO DE VEHÍCULOS A LA TERMINAL SEGÚN
  MES, 2010 - 2021 (p) ((En número de vehículos y en bolivianos)). Fuente: Entidad Descentralizada Municipal
  Terminal de Buses La Paz.'
resource: /nodes/c540-cobro-por-ingreso-de-vehiculos-a-la-terminal-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c540-cobro-por-ingreso-de-vehiculos-a-la-terminal-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de COBRO POR INGRESO DE VEHÍCULOS A LA TERMINAL SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=540&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=540
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c540-cobro-por-ingreso-de-vehiculos-a-la-terminal-segun-mes/datapackage.yaml
    sha256: fa75bee15df461b1b289b5c1d3e889db2e1e3f14787e802a21a73f6a49c7fcd0
  distributions:
  - path: /nodes/c540-cobro-por-ingreso-de-vehiculos-a-la-terminal-segun-mes/data.csv
    sha256: 49ca45efa212a35eeb8512e6d134e6e9bf50cad369fc7ba81b6798ceac315b1f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# COBRO POR INGRESO DE VEHÍCULOS A LA TERMINAL SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COBRO POR INGRESO DE VEHÍCULOS A LA TERMINAL SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `540` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz
- **Unidad de medida:** (En número de vehículos y en bolivianos)
- **Última actualización SIT:** `2026-11-13T13:52:32.083Z`
- **Registros extraídos:** 384 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c540-cobro-por-ingreso-de-vehiculos-a-la-terminal-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c540-cobro-por-ingreso-de-vehiculos-a-la-terminal-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La información actualizada proviene del del cobro por Ingresos de Vehículos de la Entidad Descentralizada Municipal Terminal de Buses La Paz. Terminal Central
- Nota 2: Para la gestión 2025 se extrajo los montos a través del SIGEP y se realizo el calculo por el costo de la pre factura

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c540-cobro-por-ingreso-de-vehiculos-a-la-terminal-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=540&o=c`, API `GET cuadro/540`).
