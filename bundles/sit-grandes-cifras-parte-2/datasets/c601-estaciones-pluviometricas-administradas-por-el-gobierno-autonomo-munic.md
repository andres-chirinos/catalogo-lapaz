---
type: Dataset
title: ESTACIONES PLUVIOMÉTRICAS ADMINISTRADAS POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN CUENCA
description: 'MUNICIPIO DE LA PAZ: ESTACIONES PLUVIOMÉTRICAS ADMINISTRADAS POR EL GOBIERNO AUTÓNOMO MUNICIPAL
  DE LA PAZ SEGÚN CUENCA, 2022 (p) ((En número)). Fuente: Secretaría Municipal de Resiliencia y Gestión
  de Vulnerabilidades - Dirección de Análisis del Riesgo y Proyectos Estratégicos - Unidad de Sistema
  de Alerta Temprana.'
resource: /nodes/c601-estaciones-pluviometricas-administradas-por-el-gobierno-autonomo-munic/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c601-estaciones-pluviometricas-administradas-por-el-gobierno-autonomo-munic/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTACIONES PLUVIOMÉTRICAS ADMINISTRADAS POR EL GOBIERNO
    AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN CUENCA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=601&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=601
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c601-estaciones-pluviometricas-administradas-por-el-gobierno-autonomo-munic/datapackage.yaml
    sha256: d6afd82d2d335e0b34ea57c4bf66b848d90875eb59caf9c9bcbc9048dadf3fe3
  distributions:
  - path: /nodes/c601-estaciones-pluviometricas-administradas-por-el-gobierno-autonomo-munic/data.csv
    sha256: 8d1783ad03648fbb644ef778092f7acaf2c07a78b8fefd9298656c7731c17d7a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2022-01-01'
      end: '2025-12-31'
---

# ESTACIONES PLUVIOMÉTRICAS ADMINISTRADAS POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN CUENCA

MUNICIPIO DE LA PAZ: ESTACIONES PLUVIOMÉTRICAS ADMINISTRADAS POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN CUENCA, 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `601` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Análisis del Riesgo y Proyectos Estratégicos - Unidad de Sistema de Alerta Temprana
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-07T14:41:11.492Z`
- **Registros extraídos:** 24 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c601-estaciones-pluviometricas-administradas-por-el-gobierno-autonomo-munic/datapackage.yaml) y [`data.csv`](../nodes/c601-estaciones-pluviometricas-administradas-por-el-gobierno-autonomo-munic/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c601-estaciones-pluviometricas-administradas-por-el-gobierno-autonomo-munic/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=601&o=c`, API `GET cuadro/601`).
