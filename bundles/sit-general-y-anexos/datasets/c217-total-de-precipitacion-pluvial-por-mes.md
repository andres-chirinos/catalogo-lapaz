---
type: Dataset
title: TOTAL DE PRECIPITACIÓN PLUVIAL POR MES
description: 'MUNICIPIO DE LA PAZ: TOTAL DE PRECIPITACIÓN PLUVIAL POR MES, 2010 - 2021 (p) ((En milímetros)).
  Fuente: Servicio Nacional de Meteorología e Hidrología - SENAMHI.'
resource: /nodes/c217-total-de-precipitacion-pluvial-por-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-1
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c217-total-de-precipitacion-pluvial-por-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de TOTAL DE PRECIPITACIÓN PLUVIAL POR MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=217&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=217
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c217-total-de-precipitacion-pluvial-por-mes/datapackage.yaml
    sha256: 6036b173f10e75f6764cd3b3bc480e76bc87641675bdda2051d9a4d303b2d96f
  distributions:
  - path: /nodes/c217-total-de-precipitacion-pluvial-por-mes/data.csv
    sha256: 970aee6c53b18068db2989ce23c33545aedb0f605bf58dd7d852dacca7936e28
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# TOTAL DE PRECIPITACIÓN PLUVIAL POR MES

MUNICIPIO DE LA PAZ: TOTAL DE PRECIPITACIÓN PLUVIAL POR MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `217` (Capítulo 1: Aspectos Generales)
- **Fuente institucional:** Servicio Nacional de Meteorología e Hidrología - SENAMHI
- **Unidad de medida:** (En milímetros)
- **Última actualización SIT:** `2026-09-08T22:47:00.048Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c217-total-de-precipitacion-pluvial-por-mes/datapackage.yaml) y [`data.csv`](../nodes/c217-total-de-precipitacion-pluvial-por-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La información corresponde al Observatorio "San Calixto", estación metereológica del Servicio Nacional de Meteorología e Hidrología

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c217-total-de-precipitacion-pluvial-por-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=217&o=c`, API `GET cuadro/217`).
