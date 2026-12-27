---
type: Dataset
title: COBERTURA DE GAS DOMICILIARIO POR AÑO
description: 'COBERTURA DE GAS DOMICILIARIO POR AÑO ((En porcentaje)). Fuente: Yacimientos Petrolíferos
  Fiscales Bolivianos - YFPB.'
resource: /nodes/c253-cobertura-de-gas-domiciliario-por-ano/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c253-cobertura-de-gas-domiciliario-por-ano/datapackage.yaml
  title: Contrato Frictionless Data Package de COBERTURA DE GAS DOMICILIARIO POR AÑO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=253&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=253
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c253-cobertura-de-gas-domiciliario-por-ano/datapackage.yaml
    sha256: 18118c1bc0ac38865e80c61cc511c080113d959fe65da0888d62621567d1d1a7
  distributions:
  - path: /nodes/c253-cobertura-de-gas-domiciliario-por-ano/data.csv
    sha256: a3e1a725a5de703517a100cf2e14b0f1405f0b7afeec5793bad0e1ca1848ec01
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# COBERTURA DE GAS DOMICILIARIO POR AÑO

COBERTURA DE GAS DOMICILIARIO POR AÑO.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `253` (Capítulo 2: Información General)
- **Fuente institucional:** Yacimientos Petrolíferos Fiscales Bolivianos - YFPB
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-13T13:32:38.697Z`
- **Registros extraídos:** 34 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c253-cobertura-de-gas-domiciliario-por-ano/datapackage.yaml) y [`data.csv`](../nodes/c253-cobertura-de-gas-domiciliario-por-ano/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Yacimientos Petrolíferos Fiscales Bolivianos mencionó que esta institución se encuentra a la espera de la publicación oficial de los resultados del censo-2024 para proceder el cálculo respectivo para los años 2023 y 2024
- Nota 2 : para las gestiones 2023, 2024 y 2025 los datos son correspondientes a el informe YPFB/GRGD-DRLA-1558/2026, siendo datos de cada gestión y no así el acumulado.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c253-cobertura-de-gas-domiciliario-por-ano/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=253&o=c`, API `GET cuadro/253`).
