---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN TEATROS Y SALAS CULTURALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN TEATROS Y SALAS
  CULTURALES, 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección
  de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c319-inversion-programada-y-ejecutada-en-teatros-y-salas-culturales/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c319-inversion-programada-y-ejecutada-en-teatros-y-salas-culturales/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN TEATROS Y SALAS CULTURALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=319&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=319
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c319-inversion-programada-y-ejecutada-en-teatros-y-salas-culturales/datapackage.yaml
    sha256: c7bc92f3e739256a1eb8d882bee6dcd8301e3bbf6c62e80fce2b83e429502627
  distributions:
  - path: /nodes/c319-inversion-programada-y-ejecutada-en-teatros-y-salas-culturales/data.csv
    sha256: e79c49e94b04dd7ecceb1816ffc013397ea42c88c99b0b3f73e6839338d90b35
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2024-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN TEATROS Y SALAS CULTURALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN TEATROS Y SALAS CULTURALES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `319` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2025-07-14T16:07:40.862Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c319-inversion-programada-y-ejecutada-en-teatros-y-salas-culturales/datapackage.yaml) y [`data.csv`](../nodes/c319-inversion-programada-y-ejecutada-en-teatros-y-salas-culturales/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Las inversiones corresponden al fortalecimiento, mejoramiento y equipamiento en Espacios Escénicos Municipales y Salas de Esparcimiento Cultural
- Nota 2: En las gestiones 2017, 2020 y 2021 no se asignó presupuesto

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c319-inversion-programada-y-ejecutada-en-teatros-y-salas-culturales/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=319&o=c`, API `GET cuadro/319`).
