---
type: Dataset
title: EJECUCIÓN DE LOS INGRESOS TOTALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EJECUCIÓN DE LOS INGRESOS TOTALES, 2010 - 2021 ((En
  bolivianos)). Fuente: Secretaría Ejecutiva Municipal de Gestión Eficiente - Dirección de Finanzas.'
resource: /nodes/c363-ejecucion-de-los-ingresos-totales/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c363-ejecucion-de-los-ingresos-totales/datapackage.yaml
  title: Contrato Frictionless Data Package de EJECUCIÓN DE LOS INGRESOS TOTALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=363&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=363
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c363-ejecucion-de-los-ingresos-totales/datapackage.yaml
    sha256: 3358fbf214f8fe2c8fda31c1d4e0a3ade02dd88d193cd7789faacc6d0967063c
  distributions:
  - path: /nodes/c363-ejecucion-de-los-ingresos-totales/data.csv
    sha256: 7b1e18ddbbeabec9fab22a431ff6b591eed447af7bb0a682311d9b12f0597ec6
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# EJECUCIÓN DE LOS INGRESOS TOTALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EJECUCIÓN DE LOS INGRESOS TOTALES, 2010 - 2021.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `363` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal de Gestión Eficiente - Dirección de Finanzas
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-15T15:02:08.879Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c363-ejecucion-de-los-ingresos-totales/datapackage.yaml) y [`data.csv`](../nodes/c363-ejecucion-de-los-ingresos-totales/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) La información fue extraída del Sistema de Gestión Pública (SIGEP)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c363-ejecucion-de-los-ingresos-totales/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=363&o=c`, API `GET cuadro/363`).
