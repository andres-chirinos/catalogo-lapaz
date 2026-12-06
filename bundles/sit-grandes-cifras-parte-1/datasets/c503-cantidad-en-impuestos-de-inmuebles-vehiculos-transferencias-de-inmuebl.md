---
type: Dataset
title: CANTIDAD EN IMPUESTOS DE INMUEBLES, VEHÍCULOS, TRANSFERENCIAS DE INMUEBLES Y TRANSFERENCIAS DE
  VEHÍCULOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD EN IMPUESTOS DE INMUEBLES, VEHÍCULOS, TRANSFERENCIAS
  DE INMUEBLES Y TRANSFERENCIAS DE VEHÍCULOS 2010 - 2021 (p) ((En cantidad)). Fuente: Administración Tributaria
  Municipal.'
resource: /nodes/c503-cantidad-en-impuestos-de-inmuebles-vehiculos-transferencias-de-inmuebl/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c503-cantidad-en-impuestos-de-inmuebles-vehiculos-transferencias-de-inmuebl/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD EN IMPUESTOS DE INMUEBLES, VEHÍCULOS, TRANSFERENCIAS
    DE INMUEBLES Y TRANSFERENCIAS DE VEHÍCULOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=503&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=503
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c503-cantidad-en-impuestos-de-inmuebles-vehiculos-transferencias-de-inmuebl/datapackage.yaml
    sha256: c019e285cb58061b7b494f59338bc2da0b33b96d39bbb4296bf3c635608a2061
  distributions:
  - path: /nodes/c503-cantidad-en-impuestos-de-inmuebles-vehiculos-transferencias-de-inmuebl/data.csv
    sha256: 46935ffb15c01f19ae2f817c578253fa3da1e80c882fc707663a2c7325d3f286
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD EN IMPUESTOS DE INMUEBLES, VEHÍCULOS, TRANSFERENCIAS DE INMUEBLES Y TRANSFERENCIAS DE VEHÍCULOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD EN IMPUESTOS DE INMUEBLES, VEHÍCULOS, TRANSFERENCIAS DE INMUEBLES Y TRANSFERENCIAS DE VEHÍCULOS 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `503` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Administración Tributaria Municipal
- **Unidad de medida:** (En cantidad)
- **Última actualización SIT:** `2026-09-21T15:58:27.145Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c503-cantidad-en-impuestos-de-inmuebles-vehiculos-transferencias-de-inmuebl/datapackage.yaml) y [`data.csv`](../nodes/c503-cantidad-en-impuestos-de-inmuebles-vehiculos-transferencias-de-inmuebl/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La información fue extraída del Sistema de Soporte Gerencial RUAT (Administración Tributaria Municipal)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c503-cantidad-en-impuestos-de-inmuebles-vehiculos-transferencias-de-inmuebl/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=503&o=c`, API `GET cuadro/503`).
