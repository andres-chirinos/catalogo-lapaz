---
type: Dataset
title: CANALIZACIONES REPARADAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANALIZACIONES REPARADAS SEGÚN MACRODISTRITO, 2010
  - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades
  - Dirección de Reducción del Riesgo de Desastres.'
resource: /nodes/c434-canalizaciones-reparadas-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c434-canalizaciones-reparadas-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de CANALIZACIONES REPARADAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=434&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=434
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c434-canalizaciones-reparadas-segun-macrodistrito/datapackage.yaml
    sha256: 0a5049b8c7a7cd2c6bcea2abc3a47181ad26ae617ccac64b6d4247eb6b12a113
  distributions:
  - path: /nodes/c434-canalizaciones-reparadas-segun-macrodistrito/data.csv
    sha256: 17eb3958b3bd2c5ef682184c6fb92608fc5f40bd16e1fa2726a9939fd3263afc
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANALIZACIONES REPARADAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANALIZACIONES REPARADAS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `434` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Reducción del Riesgo de Desastres
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T21:25:39.732Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c434-canalizaciones-reparadas-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c434-canalizaciones-reparadas-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Desde la gestión 2021 no se consideran proyectos ejecutados por las subalcaldías
- Nota 2: Desde la gestión 2023 se consideran los proyectos que cuentan con recepción definitiva, provisional e inicio de obra

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c434-canalizaciones-reparadas-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=434&o=c`, API `GET cuadro/434`).
