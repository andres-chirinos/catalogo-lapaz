---
type: Dataset
title: GASTOS DE MANTENIMIENTO DE LA TERMINAL DE BUSES SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GASTOS DE MANTENIMIENTO DE LA TERMINAL DE BUSES SEGÚN
  MES, 2010 - 2021 (p) ((En bolivianos)). Fuente: Entidad Descentralizada Municipal Terminal de Buses
  La Paz.'
resource: /nodes/c536-gastos-de-mantenimiento-de-la-terminal-de-buses-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c536-gastos-de-mantenimiento-de-la-terminal-de-buses-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de GASTOS DE MANTENIMIENTO DE LA TERMINAL DE BUSES SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=536&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=536
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c536-gastos-de-mantenimiento-de-la-terminal-de-buses-segun-mes/datapackage.yaml
    sha256: 72cc3cb230b430522a017918240511240db50dbe1933152eaf85a2e85e0112e5
  distributions:
  - path: /nodes/c536-gastos-de-mantenimiento-de-la-terminal-de-buses-segun-mes/data.csv
    sha256: 51b22891ac55eebc88c47887ed9e4262266b6211bc1f528c2559235d1a44a055
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# GASTOS DE MANTENIMIENTO DE LA TERMINAL DE BUSES SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GASTOS DE MANTENIMIENTO DE LA TERMINAL DE BUSES SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `536` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-13T13:44:30.938Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c536-gastos-de-mantenimiento-de-la-terminal-de-buses-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c536-gastos-de-mantenimiento-de-la-terminal-de-buses-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Detalle de Inversión Programada y Ejecutada de la Entidad Descentralizada Municipal Terminal de Buses La Paz, Terminal Central
- Nota 2: En la Gestión 2020 y 2021 el gasto en mantimiento se redujo por la crisis sanitaria por COVID-19
- Nota 3: Para la Gestión 2022; Los Gastos de mantenimiento, solo se efectivizaron en los meses de Octubre y Noviembre y no así en los otros meses.
- Nota 4: En la gestión 2023 los gastos de mantenimiento solo se efectuaron en los meses de Marzo, Abril, Junio, Octubre y Diciembre y no así en los otros meses
- Nota 5: Para la gestión 2025 se considero los datos del devengado del SIGEP de la partida de gasto de mantenimiento y reparación de inmuebles

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c536-gastos-de-mantenimiento-de-la-terminal-de-buses-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=536&o=c`, API `GET cuadro/536`).
