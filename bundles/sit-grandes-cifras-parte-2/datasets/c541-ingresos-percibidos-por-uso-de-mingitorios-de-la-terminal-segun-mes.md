---
type: Dataset
title: INGRESOS PERCIBIDOS POR USO DE MINGITORIOS DE LA TERMINAL SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INGRESOS PERCIBIDOS POR USO DE MINGITORIOS DE LA
  TERMINAL SEGÚN MES, 2010 - 2021 (p) ((En número de personas y en bolivianos)). Fuente: Entidad Descentralizada
  Municipal Terminal de Buses La Paz.'
resource: /nodes/c541-ingresos-percibidos-por-uso-de-mingitorios-de-la-terminal-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c541-ingresos-percibidos-por-uso-de-mingitorios-de-la-terminal-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de INGRESOS PERCIBIDOS POR USO DE MINGITORIOS DE LA TERMINAL
    SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=541&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=541
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c541-ingresos-percibidos-por-uso-de-mingitorios-de-la-terminal-segun-mes/datapackage.yaml
    sha256: 5342495535d0d44085e70979c949db00366a91cc85534055b7bb2bce28b702d0
  distributions:
  - path: /nodes/c541-ingresos-percibidos-por-uso-de-mingitorios-de-la-terminal-segun-mes/data.csv
    sha256: fe42a6589378a6ebef1799ca2e53a2720ccad9895d2748cd0c0ead4e176d494b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INGRESOS PERCIBIDOS POR USO DE MINGITORIOS DE LA TERMINAL SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INGRESOS PERCIBIDOS POR USO DE MINGITORIOS DE LA TERMINAL SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `541` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz
- **Unidad de medida:** (En número de personas y en bolivianos)
- **Última actualización SIT:** `2026-11-13T13:52:18.162Z`
- **Registros extraídos:** 384 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c541-ingresos-percibidos-por-uso-de-mingitorios-de-la-terminal-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c541-ingresos-percibidos-por-uso-de-mingitorios-de-la-terminal-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La información mostrada en el cuadro es correspondiente a los ingresos percibidos por uso mingitorios varones y damas de la Entidad Descentralizada Municipal Terminal de Buses La Paz, Terminal Central
- Nota 2: Para la gestión 2025 se agrupo todo lo recaudado según SIGEP de Mingitorios de la Terminal de Buses La Paz (Varones, Mujeres y PDCs)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c541-ingresos-percibidos-por-uso-de-mingitorios-de-la-terminal-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=541&o=c`, API `GET cuadro/541`).
