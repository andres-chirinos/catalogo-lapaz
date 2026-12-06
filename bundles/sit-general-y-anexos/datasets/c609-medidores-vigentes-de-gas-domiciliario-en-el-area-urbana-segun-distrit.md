---
type: Dataset
title: MEDIDORES VIGENTES DE GAS DOMICILIARIO EN EL ÁREA ÚRBANA SEGÚN DISTRITO
description: 'MUNICIPIO DE LA PAZ: MEDIDORES VIGENTES DE GAS DOMICILIARIO EN EL ÁREA ÚRBANA SEGÚN DISTRITO,
  2002 - 2021 (p) ((En número)). Fuente: Yacimientos Petrolíferos Fiscales Bolivianos - YFPB.'
resource: /nodes/c609-medidores-vigentes-de-gas-domiciliario-en-el-area-urbana-segun-distrit/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c609-medidores-vigentes-de-gas-domiciliario-en-el-area-urbana-segun-distrit/datapackage.yaml
  title: Contrato Frictionless Data Package de MEDIDORES VIGENTES DE GAS DOMICILIARIO EN EL ÁREA ÚRBANA
    SEGÚN DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=609&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=609
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c609-medidores-vigentes-de-gas-domiciliario-en-el-area-urbana-segun-distrit/datapackage.yaml
    sha256: 2d11349dec1d705f0321d925e414086e9a6ed595032f33958dfb893836defcd7
  distributions:
  - path: /nodes/c609-medidores-vigentes-de-gas-domiciliario-en-el-area-urbana-segun-distrit/data.csv
    sha256: d442d7284cf31f14d3a4b59864dfdfb1e00298cc7c408165243ad7d64e949055
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2002-01-01'
      end: '2025-12-31'
---

# MEDIDORES VIGENTES DE GAS DOMICILIARIO EN EL ÁREA ÚRBANA SEGÚN DISTRITO

MUNICIPIO DE LA PAZ: MEDIDORES VIGENTES DE GAS DOMICILIARIO EN EL ÁREA ÚRBANA SEGÚN DISTRITO, 2002 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `609` (Capítulo 2: Información General)
- **Fuente institucional:** Yacimientos Petrolíferos Fiscales Bolivianos - YFPB
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-13T14:02:09.178Z`
- **Registros extraídos:** 126 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c609-medidores-vigentes-de-gas-domiciliario-en-el-area-urbana-segun-distrit/datapackage.yaml) y [`data.csv`](../nodes/c609-medidores-vigentes-de-gas-domiciliario-en-el-area-urbana-segun-distrit/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Se consideran los medidores (instalaciones internas/altas-físico)
- Nota 2: Para las gestiones 2023, 2024 y 2025 los datos son correspondientes a el informe YPFB/GRGD-DRLA-1558/2026

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c609-medidores-vigentes-de-gas-domiciliario-en-el-area-urbana-segun-distrit/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=609&o=c`, API `GET cuadro/609`).
