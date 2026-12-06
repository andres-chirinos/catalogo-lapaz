---
type: Dataset
title: HUMEDAD RELATIVA Y PRECIPITACIÓN PLUVIAL
description: 'MUNICIPIO DE LA PAZ: HUMEDAD RELATIVA Y PRECIPITACIÓN PLUVIAL, 2010 - 2021 (p) ((En porcentaje,
  milímetros, días)). Fuente: Servicio Nacional de Meteorología e Hidrología - SENAMHI.'
resource: /nodes/c216-humedad-relativa-y-precipitacion-pluvial/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-1
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c216-humedad-relativa-y-precipitacion-pluvial/datapackage.yaml
  title: Contrato Frictionless Data Package de HUMEDAD RELATIVA Y PRECIPITACIÓN PLUVIAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=216&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=216
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c216-humedad-relativa-y-precipitacion-pluvial/datapackage.yaml
    sha256: 231f68109a7955ec04ba570a3aa3c6d82e2059d9aa136c645b33a0fe02434229
  distributions:
  - path: /nodes/c216-humedad-relativa-y-precipitacion-pluvial/data.csv
    sha256: 4d773541a55cd255edda80b75fa5d4adc252d9e0dd68fcf21b08ef00c0f96db8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# HUMEDAD RELATIVA Y PRECIPITACIÓN PLUVIAL

MUNICIPIO DE LA PAZ: HUMEDAD RELATIVA Y PRECIPITACIÓN PLUVIAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `216` (Capítulo 1: Aspectos Generales)
- **Fuente institucional:** Servicio Nacional de Meteorología e Hidrología - SENAMHI
- **Unidad de medida:** (En porcentaje, milímetros, días)
- **Última actualización SIT:** `2026-09-07T13:46:57.856Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c216-humedad-relativa-y-precipitacion-pluvial/datapackage.yaml) y [`data.csv`](../nodes/c216-humedad-relativa-y-precipitacion-pluvial/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La información corresponde al Observatorio "San Calixto", estación metereológica del Servicio Nacional de Meteorología e Hidrología

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c216-humedad-relativa-y-precipitacion-pluvial/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=216&o=c`, API `GET cuadro/216`).
