---
type: Dataset
title: DENUNCIAS DE DELITOS COMUNES POR TIPO DE DELITO
description: 'DEPARTAMENTO DE LA PAZ: DENUNCIAS DE DELITOS COMUNES POR TIPO DE DELITO, 2010 - 2020 ((En
  número de delitos comunes)). Fuente: Instituto Nacional de Estadística - Policía Boliviana.'
resource: /nodes/c265-denuncias-de-delitos-comunes-por-tipo-de-delito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c265-denuncias-de-delitos-comunes-por-tipo-de-delito/datapackage.yaml
  title: Contrato Frictionless Data Package de DENUNCIAS DE DELITOS COMUNES POR TIPO DE DELITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=265&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=265
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c265-denuncias-de-delitos-comunes-por-tipo-de-delito/datapackage.yaml
    sha256: e0b8ef7af99b5ec32c6a6f76b6af86ce7fdfd8b1e0e8aa35aa56ce131832cccd
  distributions:
  - path: /nodes/c265-denuncias-de-delitos-comunes-por-tipo-de-delito/data.csv
    sha256: 1cf8ee3f75ce193996cb36e49a44e26e9f2ca2cc151688cea41c95b4d84732ed
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
---

# DENUNCIAS DE DELITOS COMUNES POR TIPO DE DELITO

DEPARTAMENTO DE LA PAZ: DENUNCIAS DE DELITOS COMUNES POR TIPO DE DELITO, 2010 - 2020.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `265` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística - Policía Boliviana
- **Unidad de medida:** (En número de delitos comunes)
- **Última actualización SIT:** `2026-11-09T20:56:30.190Z`
- **Registros extraídos:** 180 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c265-denuncias-de-delitos-comunes-por-tipo-de-delito/datapackage.yaml) y [`data.csv`](../nodes/c265-denuncias-de-delitos-comunes-por-tipo-de-delito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) La Ley 348 modifica el código Penal incorporando al Titulo VII "Delitos contra la Familia", el Capítulo III denominado "Delitos de violencia económica y patrimonial"
- (2) Abuso deshonesto, según la Ley 348 se modifica por abuso sexual
- (3) Delitos con relación al control de armas, según Ley 400 implementada en la gestión 2013
- (4) Delitos contra la familia, según Ley 348 implementada en la gestión 2023
- (5) Delitos financieros, según Ley 393 implementada en la gestión 2023

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c265-denuncias-de-delitos-comunes-por-tipo-de-delito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=265&o=c`, API `GET cuadro/265`).
