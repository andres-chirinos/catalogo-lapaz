---
type: Dataset
title: CANTIDAD DE HORAS DESTINADAS A REUNIONES PARTICIPATIVAS (1) SEGÚN MACRODISTRITO Y DISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE HORAS DESTINADAS A REUNIONES PARTICIPATIVAS
  (1) SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021 (p) ((En número)). Fuente: Subalcaldías.'
resource: /nodes/c579-cantidad-de-horas-destinadas-a-reuniones-participativas-1-segun-macrod/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c579-cantidad-de-horas-destinadas-a-reuniones-participativas-1-segun-macrod/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE HORAS DESTINADAS A REUNIONES PARTICIPATIVAS
    (1) SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=579&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=579
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c579-cantidad-de-horas-destinadas-a-reuniones-participativas-1-segun-macrod/datapackage.yaml
    sha256: 3d531a8cd5edba7802b3469150b0a01852031ad27e3ebd428ff14ea8c305fb1f
  distributions:
  - path: /nodes/c579-cantidad-de-horas-destinadas-a-reuniones-participativas-1-segun-macrod/data.csv
    sha256: 5291c4f9d0f6f787dd01a91c2be3cdb0a85c5cf647ef15f413e2968ddc285d7d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE HORAS DESTINADAS A REUNIONES PARTICIPATIVAS (1) SEGÚN MACRODISTRITO Y DISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE HORAS DESTINADAS A REUNIONES PARTICIPATIVAS (1) SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `579` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Subalcaldías
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T22:38:17.762Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c579-cantidad-de-horas-destinadas-a-reuniones-participativas-1-segun-macrod/datapackage.yaml) y [`data.csv`](../nodes/c579-cantidad-de-horas-destinadas-a-reuniones-participativas-1-segun-macrod/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Son reuniones que se realizan con los vecinos de acuerdo a cronograma establecido en cada distrito

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c579-cantidad-de-horas-destinadas-a-reuniones-participativas-1-segun-macrod/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=579&o=c`, API `GET cuadro/579`).
