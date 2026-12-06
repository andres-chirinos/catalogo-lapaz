---
type: Dataset
title: RECAUDACIÓN TOTAL DE LA TERMINAL DE BUSES SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIÓN TOTAL (PASAJEROS, BUSES, VEHÍCULOS, PARQUEO,
  MINGITORIOS Y AUTORIZACIONES) DE LA TERMINAL DE BUSES SEGÚN MES, 2010 - 2021 (p) ((En bolivianos)).
  Fuente: Entidad Descentralizada Municipal Terminal de Buses La Paz.'
resource: /nodes/c542-recaudacion-total-de-la-terminal-de-buses-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c542-recaudacion-total-de-la-terminal-de-buses-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de RECAUDACIÓN TOTAL DE LA TERMINAL DE BUSES SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=542&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=542
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c542-recaudacion-total-de-la-terminal-de-buses-segun-mes/datapackage.yaml
    sha256: c529750377cea871d92a2810a079f9b365301a149ea8ea3125dbff7967d76d4f
  distributions:
  - path: /nodes/c542-recaudacion-total-de-la-terminal-de-buses-segun-mes/data.csv
    sha256: 867f61415335c6fe6475bf33fcdd5b8410c78663776ba36fd879aa072568dbd1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RECAUDACIÓN TOTAL DE LA TERMINAL DE BUSES SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIÓN TOTAL (PASAJEROS, BUSES, VEHÍCULOS, PARQUEO, MINGITORIOS Y AUTORIZACIONES) DE LA TERMINAL DE BUSES SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `542` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-13T13:52:00.546Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c542-recaudacion-total-de-la-terminal-de-buses-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c542-recaudacion-total-de-la-terminal-de-buses-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La información mostrada en el cuadro, proviene de recaudación total (pasajeros, buses, parqueo, mingitorios, autorizaciones) de la Entidad Descentralizada Municipal Terminal de Buses La Paz, Terminal Central
- Nota 2: Para la gestión 2025 se extrajo la información a través del SIGEP (Ingresos Consolidados de Distribución para la Terminal de La Paz)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c542-recaudacion-total-de-la-terminal-de-buses-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=542&o=c`, API `GET cuadro/542`).
