---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN ALQUILER DE MAQUINARIA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN ALQUILER DE MAQUINARIA,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c307-inversion-programada-y-ejecutada-en-alquiler-de-maquinaria/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c307-inversion-programada-y-ejecutada-en-alquiler-de-maquinaria/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN ALQUILER DE MAQUINARIA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=307&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=307
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c307-inversion-programada-y-ejecutada-en-alquiler-de-maquinaria/datapackage.yaml
    sha256: 042b25007bd09d1144bf77515e6157ad6db9b4c24d0b0498ba59f1e7c062203f
  distributions:
  - path: /nodes/c307-inversion-programada-y-ejecutada-en-alquiler-de-maquinaria/data.csv
    sha256: 57171c2c87438713e0714c38496e772f2d2a375973f545e6a26904301e1ac97f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN ALQUILER DE MAQUINARIA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN ALQUILER DE MAQUINARIA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `307` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T19:39:26.510Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c307-inversion-programada-y-ejecutada-en-alquiler-de-maquinaria/datapackage.yaml) y [`data.csv`](../nodes/c307-inversion-programada-y-ejecutada-en-alquiler-de-maquinaria/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c307-inversion-programada-y-ejecutada-en-alquiler-de-maquinaria/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=307&o=c`, API `GET cuadro/307`).
