---
type: Dataset
title: MEDIDAS DE PREVENCIÓN SEGÚN CUENCA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MEDIDAS DE PREVENCIÓN SEGÚN CUENCA, 2010 - 2021 (p)
  ((En número)). Fuente: Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección
  de Reducción del Riesgo de Desastres.'
resource: /nodes/c448-medidas-de-prevencion-segun-cuenca/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c448-medidas-de-prevencion-segun-cuenca/datapackage.yaml
  title: Contrato Frictionless Data Package de MEDIDAS DE PREVENCIÓN SEGÚN CUENCA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=448&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=448
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c448-medidas-de-prevencion-segun-cuenca/datapackage.yaml
    sha256: 423fd1f668c612a1cb7873caafe650505abc9e32993c01378d1768840f80c84f
  distributions:
  - path: /nodes/c448-medidas-de-prevencion-segun-cuenca/data.csv
    sha256: b760eb25e86cfd4286f72d42b5d49b0c9482c227f8c1e92faf113b04da446f9e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# MEDIDAS DE PREVENCIÓN SEGÚN CUENCA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MEDIDAS DE PREVENCIÓN SEGÚN CUENCA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `448` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Reducción del Riesgo de Desastres
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-04-23T19:15:34.718Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c448-medidas-de-prevencion-segun-cuenca/datapackage.yaml) y [`data.csv`](../nodes/c448-medidas-de-prevencion-segun-cuenca/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Las medidas de prevención incluyen obras hidráulicas, escollera, encauce y limpieza de río y limpieza de desarenadores

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c448-medidas-de-prevencion-segun-cuenca/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=448&o=c`, API `GET cuadro/448`).
