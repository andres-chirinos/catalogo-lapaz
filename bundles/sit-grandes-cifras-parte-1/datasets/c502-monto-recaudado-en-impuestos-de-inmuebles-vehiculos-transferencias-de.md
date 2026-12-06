---
type: Dataset
title: MONTO RECAUDADO EN IMPUESTOS DE INMUEBLES, VEHÍCULOS, TRANSFERENCIAS DE INMUEBLES Y TRANSFERENCIAS
  DE VEHÍCULOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MONTO RECAUDADO EN IMPUESTOS DE INMUEBLES, VEHÍCULOS,
  TRANSFERENCIAS DE INMUEBLES Y TRANSFERENCIAS DE VEHÍCULOS 2010 - 2021 (p) ((En bolivianos)). Fuente:
  Administración Tributaria Municipal.'
resource: /nodes/c502-monto-recaudado-en-impuestos-de-inmuebles-vehiculos-transferencias-de/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c502-monto-recaudado-en-impuestos-de-inmuebles-vehiculos-transferencias-de/datapackage.yaml
  title: Contrato Frictionless Data Package de MONTO RECAUDADO EN IMPUESTOS DE INMUEBLES, VEHÍCULOS, TRANSFERENCIAS
    DE INMUEBLES Y TRANSFERENCIAS DE VEHÍCULOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=502&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=502
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c502-monto-recaudado-en-impuestos-de-inmuebles-vehiculos-transferencias-de/datapackage.yaml
    sha256: 39b54b8be8f055054af2d646851546b61eba74cf7feed258b3933f79cbba779b
  distributions:
  - path: /nodes/c502-monto-recaudado-en-impuestos-de-inmuebles-vehiculos-transferencias-de/data.csv
    sha256: 4f5d3e10986837aaee4e402f54b2bcb583ddbe97763d087f4174199045458d77
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# MONTO RECAUDADO EN IMPUESTOS DE INMUEBLES, VEHÍCULOS, TRANSFERENCIAS DE INMUEBLES Y TRANSFERENCIAS DE VEHÍCULOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MONTO RECAUDADO EN IMPUESTOS DE INMUEBLES, VEHÍCULOS, TRANSFERENCIAS DE INMUEBLES Y TRANSFERENCIAS DE VEHÍCULOS 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `502` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Administración Tributaria Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-21T15:58:06.994Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c502-monto-recaudado-en-impuestos-de-inmuebles-vehiculos-transferencias-de/datapackage.yaml) y [`data.csv`](../nodes/c502-monto-recaudado-en-impuestos-de-inmuebles-vehiculos-transferencias-de/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La información fue extraída de los datos del Sistema RUAT

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c502-monto-recaudado-en-impuestos-de-inmuebles-vehiculos-transferencias-de/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=502&o=c`, API `GET cuadro/502`).
