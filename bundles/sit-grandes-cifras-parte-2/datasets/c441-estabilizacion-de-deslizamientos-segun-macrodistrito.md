---
type: Dataset
title: ESTABILIZACIÓN DE DESLIZAMIENTOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTABILIZACIÓN DE DESLIZAMIENTOS SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades
  - Dirección de Reducción del Riesgo de Desastres.'
resource: /nodes/c441-estabilizacion-de-deslizamientos-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c441-estabilizacion-de-deslizamientos-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTABILIZACIÓN DE DESLIZAMIENTOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=441&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=441
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c441-estabilizacion-de-deslizamientos-segun-macrodistrito/datapackage.yaml
    sha256: 9178b3ef6de76db413ca70ae89558b9b4c9631f243a57218a26a03ab112c469e
  distributions:
  - path: /nodes/c441-estabilizacion-de-deslizamientos-segun-macrodistrito/data.csv
    sha256: 36db9fa2231bb465cb25a05510fe920d1f736568d389def7ef4f35ed680c17b1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ESTABILIZACIÓN DE DESLIZAMIENTOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTABILIZACIÓN DE DESLIZAMIENTOS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `441` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Reducción del Riesgo de Desastres
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T19:49:57.051Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c441-estabilizacion-de-deslizamientos-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c441-estabilizacion-de-deslizamientos-segun-macrodistrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c441-estabilizacion-de-deslizamientos-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=441&o=c`, API `GET cuadro/441`).
