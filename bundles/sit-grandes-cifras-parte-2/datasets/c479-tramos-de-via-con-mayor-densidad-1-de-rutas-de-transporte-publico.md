---
type: Dataset
title: TRAMOS DE VÍA CON MAYOR DENSIDAD (1) DE RUTAS DE TRANSPORTE PÚBLICO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TRAMOS DE VÍA CON MAYOR DENSIDAD (1) DE RUTAS DE
  TRANSPORTE PÚBLICO, 2021 (p) (Tramos de vía). Fuente: Secretaría Municipal de Movilidad y Seguridad
  Ciudadana - Dirección de Planificación y Regulación de la Movilidad.'
resource: /nodes/c479-tramos-de-via-con-mayor-densidad-1-de-rutas-de-transporte-publico/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c479-tramos-de-via-con-mayor-densidad-1-de-rutas-de-transporte-publico/datapackage.yaml
  title: Contrato Frictionless Data Package de TRAMOS DE VÍA CON MAYOR DENSIDAD (1) DE RUTAS DE TRANSPORTE
    PÚBLICO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=479&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=479
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c479-tramos-de-via-con-mayor-densidad-1-de-rutas-de-transporte-publico/datapackage.yaml
    sha256: 31c36c79a8f026687aab7a4597798fde572573f95c9e965a73b2aee1b9ca105d
  distributions:
  - path: /nodes/c479-tramos-de-via-con-mayor-densidad-1-de-rutas-de-transporte-publico/data.csv
    sha256: 923d16397d978eb7ab5a51fe948db74a6e60e6b589be5bdb8d202b6ca73c5336
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# TRAMOS DE VÍA CON MAYOR DENSIDAD (1) DE RUTAS DE TRANSPORTE PÚBLICO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TRAMOS DE VÍA CON MAYOR DENSIDAD (1) DE RUTAS DE TRANSPORTE PÚBLICO, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `479` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Planificación y Regulación de la Movilidad
- **Unidad de medida:** Tramos de vía
- **Última actualización SIT:** `2026-09-11T20:58:22.728Z`
- **Registros extraídos:** 63 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c479-tramos-de-via-con-mayor-densidad-1-de-rutas-de-transporte-publico/datapackage.yaml) y [`data.csv`](../nodes/c479-tramos-de-via-con-mayor-densidad-1-de-rutas-de-transporte-publico/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Se entiende como tramos de vía con mayor densidad a aquellas vías por donde pasan más de 170 rutas del servicio público de transporte

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c479-tramos-de-via-con-mayor-densidad-1-de-rutas-de-transporte-publico/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=479&o=c`, API `GET cuadro/479`).
