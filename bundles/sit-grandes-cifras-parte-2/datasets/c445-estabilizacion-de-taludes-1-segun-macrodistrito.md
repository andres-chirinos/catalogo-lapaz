---
type: Dataset
title: ESTABILIZACIÓN DE TALUDES (1) SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTABILIZACIÓN DE TALUDES (1) SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades
  - Dirección de Reducción del Riesgo de Desastres.'
resource: /nodes/c445-estabilizacion-de-taludes-1-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c445-estabilizacion-de-taludes-1-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTABILIZACIÓN DE TALUDES (1) SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=445&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=445
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c445-estabilizacion-de-taludes-1-segun-macrodistrito/datapackage.yaml
    sha256: 743efc4d81e884dd64387f2e778781dce7862bf1bcd2b927cfe7bb648e75ece0
  distributions:
  - path: /nodes/c445-estabilizacion-de-taludes-1-segun-macrodistrito/data.csv
    sha256: 21af8d2ab9bccbaf5e891b3c40a40daffd4c79b799c7c56fe59ff7c35c37e167
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ESTABILIZACIÓN DE TALUDES (1) SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTABILIZACIÓN DE TALUDES (1) SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `445` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Reducción del Riesgo de Desastres
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-04-23T19:14:43.335Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c445-estabilizacion-de-taludes-1-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c445-estabilizacion-de-taludes-1-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Obras realizadas en sectores donde sucedió el evento geodinámico pero se encuentran en riesgo de deslizamiento
- Nota 1: Desde la gestión 2021 no se consideran proyectos ejecutados por las subalacaldías
- Nota 2: Desde la gestión 2023 se consideran los proyectos que cuentan con recepción definitiva, provisional e inicio de obra

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c445-estabilizacion-de-taludes-1-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=445&o=c`, API `GET cuadro/445`).
