---
type: Dataset
title: SERVICIO PRESTADO Y NÚMERO DE MUESTRAS PROCESADAS POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SERVICIO PRESTADO Y NÚMERO DE MUESTRAS PROCESADAS
  POR MACRODISTRITO, 2015 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Resiliencia y Gestión
  de Vulnerabilidades - Laboratorio de Suelos y Materiales.'
resource: /nodes/c208-servicio-prestado-y-numero-de-muestras-procesadas-por-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c208-servicio-prestado-y-numero-de-muestras-procesadas-por-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de SERVICIO PRESTADO Y NÚMERO DE MUESTRAS PROCESADAS POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=208&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=208
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c208-servicio-prestado-y-numero-de-muestras-procesadas-por-macrodistrito/datapackage.yaml
    sha256: 9da035af489617c58b195e108ce2bebfac3b88af746a568bb155602a382b2b99
  distributions:
  - path: /nodes/c208-servicio-prestado-y-numero-de-muestras-procesadas-por-macrodistrito/data.csv
    sha256: d21169dacc73ac2497fbbc6593803ce7e05f63e30a324478e9c36231de9d70c3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2021-12-31'
---

# SERVICIO PRESTADO Y NÚMERO DE MUESTRAS PROCESADAS POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SERVICIO PRESTADO Y NÚMERO DE MUESTRAS PROCESADAS POR MACRODISTRITO, 2015 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `208` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Laboratorio de Suelos y Materiales
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-11T19:15:32.413Z`
- **Registros extraídos:** 99 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c208-servicio-prestado-y-numero-de-muestras-procesadas-por-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c208-servicio-prestado-y-numero-de-muestras-procesadas-por-macrodistrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c208-servicio-prestado-y-numero-de-muestras-procesadas-por-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=208&o=c`, API `GET cuadro/208`).
