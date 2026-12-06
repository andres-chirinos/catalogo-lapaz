---
type: Dataset
title: INGRESOS PERCIBIDOS POR USO DE MINGITORIOS DE LA TERMINAL MINASA, SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INGRESOS PERCIBIDOS POR USO DE MINGITORIOS DE LA
  TERMINAL MINASA, SEGÚN MES, 2017 - 2021 (p) ((En número de personas y en bolivianos)). Fuente: Entidad
  Descentralizada Municipal Terminal de Buses La Paz - Terminal Minasa.'
resource: /nodes/c548-ingresos-percibidos-por-uso-de-mingitorios-de-la-terminal-minasa-segun/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c548-ingresos-percibidos-por-uso-de-mingitorios-de-la-terminal-minasa-segun/datapackage.yaml
  title: Contrato Frictionless Data Package de INGRESOS PERCIBIDOS POR USO DE MINGITORIOS DE LA TERMINAL
    MINASA, SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=548&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=548
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c548-ingresos-percibidos-por-uso-de-mingitorios-de-la-terminal-minasa-segun/datapackage.yaml
    sha256: 3fb1d889e1cb142e0fe01d4061b858d4f52d3c8689bed59ec1cf9c70bca8533e
  distributions:
  - path: /nodes/c548-ingresos-percibidos-por-uso-de-mingitorios-de-la-terminal-minasa-segun/data.csv
    sha256: 4f0b66d5a74d2fe6def0252d9d4f190f4fd7ac7ec0bf73779be2ca54e1a8dc6f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2017-01-01'
      end: '2025-12-31'
---

# INGRESOS PERCIBIDOS POR USO DE MINGITORIOS DE LA TERMINAL MINASA, SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INGRESOS PERCIBIDOS POR USO DE MINGITORIOS DE LA TERMINAL MINASA, SEGÚN MES, 2017 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `548` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz - Terminal Minasa
- **Unidad de medida:** (En número de personas y en bolivianos)
- **Última actualización SIT:** `2026-09-11T15:51:07.001Z`
- **Registros extraídos:** 216 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c548-ingresos-percibidos-por-uso-de-mingitorios-de-la-terminal-minasa-segun/datapackage.yaml) y [`data.csv`](../nodes/c548-ingresos-percibidos-por-uso-de-mingitorios-de-la-terminal-minasa-segun/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Para la gestión 2025 se extrajo los montos a través del SIGEP

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c548-ingresos-percibidos-por-uso-de-mingitorios-de-la-terminal-minasa-segun/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=548&o=c`, API `GET cuadro/548`).
