---
type: Dataset
title: RECAUDACIÓN TOTAL DE LA TERMINAL DE BUSES MINASA SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIÓN TOTAL (PASAJEROS, BUSES, VEHÍCULOS, PARQUEO,
  MINGITORIOS Y AUTORIZACIONES) DE LA TERMINAL DE BUSES MINASA SEGÚN MES, 2017 - 2021 (p) ((En bolivianos)).
  Fuente: Entidad Descentralizada Municipal Terminal de Buses La Paz - Terminal Minasa.'
resource: /nodes/c549-recaudacion-total-de-la-terminal-de-buses-minasa-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c549-recaudacion-total-de-la-terminal-de-buses-minasa-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de RECAUDACIÓN TOTAL DE LA TERMINAL DE BUSES MINASA SEGÚN
    MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=549&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=549
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c549-recaudacion-total-de-la-terminal-de-buses-minasa-segun-mes/datapackage.yaml
    sha256: 9d5d88648872fe0662695714906c0ad3ed8ed5117f6d1c387242cd204c66f055
  distributions:
  - path: /nodes/c549-recaudacion-total-de-la-terminal-de-buses-minasa-segun-mes/data.csv
    sha256: e0beceb6e940ae0b83c1c75776043f30a87e0344b3a23e52e264f46749e49511
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2017-01-01'
      end: '2025-12-31'
---

# RECAUDACIÓN TOTAL DE LA TERMINAL DE BUSES MINASA SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIÓN TOTAL (PASAJEROS, BUSES, VEHÍCULOS, PARQUEO, MINGITORIOS Y AUTORIZACIONES) DE LA TERMINAL DE BUSES MINASA SEGÚN MES, 2017 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `549` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz - Terminal Minasa
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-10T17:49:47.878Z`
- **Registros extraídos:** 108 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c549-recaudacion-total-de-la-terminal-de-buses-minasa-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c549-recaudacion-total-de-la-terminal-de-buses-minasa-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La información mostrada en el cuadro, proviene de Recaudación total (pasajeros, buses, parqueo, mingitorios, autorizaciones) de la Terminal Minasa

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c549-recaudacion-total-de-la-terminal-de-buses-minasa-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=549&o=c`, API `GET cuadro/549`).
