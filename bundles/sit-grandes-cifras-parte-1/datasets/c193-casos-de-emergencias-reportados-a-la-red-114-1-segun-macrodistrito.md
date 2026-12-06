---
type: Dataset
title: CASOS DE EMERGENCIAS REPORTADOS A LA RED 114 (1) SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS DE EMERGENCIAS REPORTADOS A LA RED - 114 (1)
  SEGÚN MACRODISTRITO, 2010 - 2021 (p) ((En número de casos)). Fuente: Secretaría Municipal de Infraestructura
  Pública - Dirección de Mantenimiento.'
resource: /nodes/c193-casos-de-emergencias-reportados-a-la-red-114-1-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c193-casos-de-emergencias-reportados-a-la-red-114-1-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS DE EMERGENCIAS REPORTADOS A LA RED 114 (1) SEGÚN
    MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=193&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=193
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c193-casos-de-emergencias-reportados-a-la-red-114-1-segun-macrodistrito/datapackage.yaml
    sha256: 577a60845f4006d0a4e3fbc7de8d0cba1277d4212a92990933f1415fe4b1cd06
  distributions:
  - path: /nodes/c193-casos-de-emergencias-reportados-a-la-red-114-1-segun-macrodistrito/data.csv
    sha256: 45cc86c4742bb6aace7135e488bf3d8b1705041c4e05845244fdaed0d21ed4a8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CASOS DE EMERGENCIAS REPORTADOS A LA RED 114 (1) SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS DE EMERGENCIAS REPORTADOS A LA RED - 114 (1) SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `193` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (En número de casos)
- **Última actualización SIT:** `2026-10-29T19:06:33.900Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c193-casos-de-emergencias-reportados-a-la-red-114-1-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c193-casos-de-emergencias-reportados-a-la-red-114-1-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Las cantidades de casos reportados corresponden a las demandas efectuadas por la población mediante la línea gratuita 114 y que son registradas en el Módulo de Registro y Seguimiento de Casos Reportados a la Red 114 del Sistema de Información Geográfico del Servicio de Semaforización y Alumbrado Público

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c193-casos-de-emergencias-reportados-a-la-red-114-1-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=193&o=c`, API `GET cuadro/193`).
