---
type: Dataset
title: ASPIRANTES A LA CARRERA ADMINISTRATIVA MUNICIPAL (CAM)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASPIRANTES A LA CARRERA ADMINISTRATIVA MUNICIPAL
  (CAM) 2010 - 2021 (p) ((En número)). Fuente: Secretaría Ejecutiva Municipal - Dirección de Gestión de
  Recursos Humanos.'
resource: /nodes/c63-aspirantes-a-la-carrera-administrativa-municipal-cam/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c63-aspirantes-a-la-carrera-administrativa-municipal-cam/datapackage.yaml
  title: Contrato Frictionless Data Package de ASPIRANTES A LA CARRERA ADMINISTRATIVA MUNICIPAL (CAM)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=63&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=63
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c63-aspirantes-a-la-carrera-administrativa-municipal-cam/datapackage.yaml
    sha256: d80c33330749d404cd879fb543413db62dd092ba24cd605cacd9ad522861d4a5
  distributions:
  - path: /nodes/c63-aspirantes-a-la-carrera-administrativa-municipal-cam/data.csv
    sha256: a6841e386e9fe6f4862b0d89689aa9fec4ebd049f5025ad6e01b2ddcd891ab2a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2020-12-31'
---

# ASPIRANTES A LA CARRERA ADMINISTRATIVA MUNICIPAL (CAM)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ASPIRANTES A LA CARRERA ADMINISTRATIVA MUNICIPAL (CAM) 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `63` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Gestión de Recursos Humanos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2023-07-14T21:19:16.125Z`
- **Registros extraídos:** 44 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c63-aspirantes-a-la-carrera-administrativa-municipal-cam/datapackage.yaml) y [`data.csv`](../nodes/c63-aspirantes-a-la-carrera-administrativa-municipal-cam/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: De acuerdo a la Ley Nº 1356 Presupuesto General del Estado 2021, la carrera administrativa queda suprimida

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c63-aspirantes-a-la-carrera-administrativa-municipal-cam/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=63&o=c`, API `GET cuadro/63`).
