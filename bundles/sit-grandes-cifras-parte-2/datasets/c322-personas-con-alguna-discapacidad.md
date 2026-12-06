---
type: Dataset
title: PERSONAS CON ALGUNA DISCAPACIDAD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS CON ALGUNA DISCAPACIDAD, 2018 ((En porcentaje)).
  Fuente: Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas
  Municipales - Encuesta Municipal de Hogares, 2023.'
resource: /nodes/c322-personas-con-alguna-discapacidad/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c322-personas-con-alguna-discapacidad/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS CON ALGUNA DISCAPACIDAD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=322&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=322
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c322-personas-con-alguna-discapacidad/datapackage.yaml
    sha256: d9e4ad966aadf24dd41524b8ff69ce130147f33cfab47ea1943bb66dcbe8d827
  distributions:
  - path: /nodes/c322-personas-con-alguna-discapacidad/data.csv
    sha256: bb3298640cbb3ed60e760e827a0947f6b7dd8143b4ff1b4a710a1c8f4865829a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2023-01-01'
      end: '2023-12-31'
---

# PERSONAS CON ALGUNA DISCAPACIDAD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS CON ALGUNA DISCAPACIDAD, 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `322` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares, 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2025-03-21T20:08:27.037Z`
- **Registros extraídos:** 8 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c322-personas-con-alguna-discapacidad/datapackage.yaml) y [`data.csv`](../nodes/c322-personas-con-alguna-discapacidad/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Los datos reportados en este cuadro, se refieren al porcentaje de personas con discapacidad respecto al total de la población existente en el municipio

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c322-personas-con-alguna-discapacidad/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=322&o=c`, API `GET cuadro/322`).
