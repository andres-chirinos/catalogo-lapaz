---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN LA TERMINAL DE BUSES MINASA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN LA TERMINAL DE
  BUSES MINASA, 2016 - 2021 (p) ((En bolivianos)). Fuente: Entidad Descentralizada Municipal Terminal
  de Buses La Paz - Terminal Minasa.'
resource: /nodes/c550-inversion-programada-y-ejecutada-en-la-terminal-de-buses-minasa/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c550-inversion-programada-y-ejecutada-en-la-terminal-de-buses-minasa/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN LA TERMINAL DE BUSES
    MINASA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=550&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=550
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c550-inversion-programada-y-ejecutada-en-la-terminal-de-buses-minasa/datapackage.yaml
    sha256: 476adf03021294c3b7eff4d8dc018ab41e2d952e8f830d60e78166cbe955b202
  distributions:
  - path: /nodes/c550-inversion-programada-y-ejecutada-en-la-terminal-de-buses-minasa/data.csv
    sha256: dce7d3280baa2fcb67a7ca65846df3fb84d128a2ce59f9d5d1d24734e2f8511b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2016-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN LA TERMINAL DE BUSES MINASA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN LA TERMINAL DE BUSES MINASA, 2016 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `550` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz - Terminal Minasa
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-09T15:24:16.491Z`
- **Registros extraídos:** 20 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c550-inversion-programada-y-ejecutada-en-la-terminal-de-buses-minasa/datapackage.yaml) y [`data.csv`](../nodes/c550-inversion-programada-y-ejecutada-en-la-terminal-de-buses-minasa/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: En la gestión 2025 no se realizó la división en la inversión programada y ejecutada para la terminal de Buses La Paz y Minasa, se destinaron presupuesto a ambas en la misma Categoría Programática

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c550-inversion-programada-y-ejecutada-en-la-terminal-de-buses-minasa/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=550&o=c`, API `GET cuadro/550`).
