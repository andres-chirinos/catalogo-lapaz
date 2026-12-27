---
type: Dataset
title: INVERSIÓN EN ACTIVIDADES PROGRAMADAS Y EJECUTADAS POR LA UNIDAD DE ATENCIÓN INTEGRAL DE ANIMALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EN ACTIVIDADES PROGRAMADAS Y EJECUTADAS
  POR LA UNIDAD DE ATENCIÓN INTEGRAL DE ANIMALES , 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría
  Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea
  Base Histórica de Inversión Municipal.'
resource: /nodes/c328-inversion-en-actividades-programadas-y-ejecutadas-por-la-unidad-de-ate/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c328-inversion-en-actividades-programadas-y-ejecutadas-por-la-unidad-de-ate/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN EN ACTIVIDADES PROGRAMADAS Y EJECUTADAS POR LA
    UNIDAD DE ATENCIÓN INTEGRAL DE ANIMALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=328&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=328
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c328-inversion-en-actividades-programadas-y-ejecutadas-por-la-unidad-de-ate/datapackage.yaml
    sha256: 64753ff401e7833e7043f486a180e156ae47c31816a189ef6627247081515165
  distributions:
  - path: /nodes/c328-inversion-en-actividades-programadas-y-ejecutadas-por-la-unidad-de-ate/data.csv
    sha256: 84763dd71ad708f94c541948ce3315e004b3e701f064b7b81ce2a5c99176ad8e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN EN ACTIVIDADES PROGRAMADAS Y EJECUTADAS POR LA UNIDAD DE ATENCIÓN INTEGRAL DE ANIMALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EN ACTIVIDADES PROGRAMADAS Y EJECUTADAS POR LA UNIDAD DE ATENCIÓN INTEGRAL DE ANIMALES , 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `328` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T22:42:04.525Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c328-inversion-en-actividades-programadas-y-ejecutadas-por-la-unidad-de-ate/datapackage.yaml) y [`data.csv`](../nodes/c328-inversion-en-actividades-programadas-y-ejecutadas-por-la-unidad-de-ate/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Hasta la gestión 2015 la Unidad de Atención Integral de Animales funcionaba con el nombre de Zoonosis

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c328-inversion-en-actividades-programadas-y-ejecutadas-por-la-unidad-de-ate/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=328&o=c`, API `GET cuadro/328`).
