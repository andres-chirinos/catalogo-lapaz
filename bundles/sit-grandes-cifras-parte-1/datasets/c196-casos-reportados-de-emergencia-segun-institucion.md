---
type: Dataset
title: CASOS REPORTADOS DE EMERGENCIA SEGÚN INSTITUCIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS REPORTADOS DE EMERGENCIA SEGÚN INSTITUCIÓN,
  2010 - 2021 (p) ((En número de casos)). Fuente: Secretaría Municipal de Infraestructura Pública - Dirección
  de Mantenimiento.'
resource: /nodes/c196-casos-reportados-de-emergencia-segun-institucion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c196-casos-reportados-de-emergencia-segun-institucion/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS REPORTADOS DE EMERGENCIA SEGÚN INSTITUCIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=196&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=196
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c196-casos-reportados-de-emergencia-segun-institucion/datapackage.yaml
    sha256: abf30c6f2f8851babb8617006a1508dce54ae3b9d8469524f1995cdb2e23c6df
  distributions:
  - path: /nodes/c196-casos-reportados-de-emergencia-segun-institucion/data.csv
    sha256: 797c65379ac543743ed93f97f684dd5e2920e0bddd124410bdfa7487ff14f990
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CASOS REPORTADOS DE EMERGENCIA SEGÚN INSTITUCIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS REPORTADOS DE EMERGENCIA SEGÚN INSTITUCIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `196` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (En número de casos)
- **Última actualización SIT:** `2026-10-29T19:38:49.713Z`
- **Registros extraídos:** 176 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c196-casos-reportados-de-emergencia-segun-institucion/datapackage.yaml) y [`data.csv`](../nodes/c196-casos-reportados-de-emergencia-segun-institucion/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c196-casos-reportados-de-emergencia-segun-institucion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=196&o=c`, API `GET cuadro/196`).
