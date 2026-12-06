---
type: Dataset
title: CASOS DE EMERGENCIA REPORTADOS A LA RED 114 SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS DE EMERGENCIA REPORTADOS A LA RED - 114 SEGÚN
  MES, 2010 - 2021 (p) ((En número de casos)). Fuente: Secretaría Municipal de Infraestructura Pública
  - Dirección de Mantenimiento.'
resource: /nodes/c194-casos-de-emergencia-reportados-a-la-red-114-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c194-casos-de-emergencia-reportados-a-la-red-114-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS DE EMERGENCIA REPORTADOS A LA RED 114 SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=194&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=194
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c194-casos-de-emergencia-reportados-a-la-red-114-segun-mes/datapackage.yaml
    sha256: 7ae948bb7eafb3936edb8504d75a23784429b9b0969a193b7b9e27bfcb7dff1e
  distributions:
  - path: /nodes/c194-casos-de-emergencia-reportados-a-la-red-114-segun-mes/data.csv
    sha256: 3f7c925270ed14aed7751e35983a9938fd489ccb5acd7e315c828ef79425ab77
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CASOS DE EMERGENCIA REPORTADOS A LA RED 114 SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS DE EMERGENCIA REPORTADOS A LA RED - 114 SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `194` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (En número de casos)
- **Última actualización SIT:** `2026-10-29T19:06:52.967Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c194-casos-de-emergencia-reportados-a-la-red-114-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c194-casos-de-emergencia-reportados-a-la-red-114-segun-mes/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c194-casos-de-emergencia-reportados-a-la-red-114-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=194&o=c`, API `GET cuadro/194`).
