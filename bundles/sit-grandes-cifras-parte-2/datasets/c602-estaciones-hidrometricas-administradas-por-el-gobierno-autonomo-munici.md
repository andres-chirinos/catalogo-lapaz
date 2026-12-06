---
type: Dataset
title: ESTACIONES HIDROMÉTRICAS ADMINISTRADAS POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN CUENCA
description: 'MUNICIPIO DE LA PAZ: ESTACIONES HIDROMÉTRICAS ADMINISTRADAS POR EL GOBIERNO AUTÓNOMO MUNICIPAL
  DE LA PAZ SEGÚN CUENCA, 2022 (p) ((En número)). Fuente: Secretaría Municipal de Resiliencia y Gestión
  de Vulnerabilidades - Dirección de Análisis del Riesgo y Proyectos Estratégicos - Unidad de Sistema
  de Alerta Temprana.'
resource: /nodes/c602-estaciones-hidrometricas-administradas-por-el-gobierno-autonomo-munici/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c602-estaciones-hidrometricas-administradas-por-el-gobierno-autonomo-munici/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTACIONES HIDROMÉTRICAS ADMINISTRADAS POR EL GOBIERNO
    AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN CUENCA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=602&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=602
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c602-estaciones-hidrometricas-administradas-por-el-gobierno-autonomo-munici/datapackage.yaml
    sha256: 91957529e0984e78131020e7ccd281fbe51fadf141316ae7612f5d5d21f498eb
  distributions:
  - path: /nodes/c602-estaciones-hidrometricas-administradas-por-el-gobierno-autonomo-munici/data.csv
    sha256: 52e995ac1f81fb270d2c00141821a5b5e9a411830731f8d5e0f146542ad49c7a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2022-01-01'
      end: '2025-12-31'
---

# ESTACIONES HIDROMÉTRICAS ADMINISTRADAS POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN CUENCA

MUNICIPIO DE LA PAZ: ESTACIONES HIDROMÉTRICAS ADMINISTRADAS POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN CUENCA, 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `602` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Análisis del Riesgo y Proyectos Estratégicos - Unidad de Sistema de Alerta Temprana
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-07T14:58:27.988Z`
- **Registros extraídos:** 24 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c602-estaciones-hidrometricas-administradas-por-el-gobierno-autonomo-munici/datapackage.yaml) y [`data.csv`](../nodes/c602-estaciones-hidrometricas-administradas-por-el-gobierno-autonomo-munici/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c602-estaciones-hidrometricas-administradas-por-el-gobierno-autonomo-munici/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=602&o=c`, API `GET cuadro/602`).
