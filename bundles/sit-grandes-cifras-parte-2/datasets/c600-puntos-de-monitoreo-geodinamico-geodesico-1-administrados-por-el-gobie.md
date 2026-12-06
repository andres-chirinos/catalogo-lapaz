---
type: Dataset
title: PUNTOS DE MONITOREO GEODINÁMICO GEODÉSICO(1) ADMINISTRADOS POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE
  LA PAZ SEGÚN MACRODISTRITO
description: 'MUNICIPIO DE LA PAZ: PUNTOS DE MONITOREO GEODINÁMICO GEODÉSICO¹ ADMINISTRADOS POR EL GOBIERNO
  AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN MACRODISTRITO, 2022 (p) ((En número)). Fuente: Secretaría Municipal
  de Resiliencia y Gestión de Vulnerabilidades - Dirección de Análisis del Riesgo y Proyectos Estratégicos
  - Unidad de Proyectos de Gestión del Riesgo.'
resource: /nodes/c600-puntos-de-monitoreo-geodinamico-geodesico-1-administrados-por-el-gobie/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c600-puntos-de-monitoreo-geodinamico-geodesico-1-administrados-por-el-gobie/datapackage.yaml
  title: Contrato Frictionless Data Package de PUNTOS DE MONITOREO GEODINÁMICO GEODÉSICO(1) ADMINISTRADOS
    POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=600&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=600
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c600-puntos-de-monitoreo-geodinamico-geodesico-1-administrados-por-el-gobie/datapackage.yaml
    sha256: 05c8284c55bac7bab8248aa85fd3d0da650bcc27dd04b044a1c841ca3d913b95
  distributions:
  - path: /nodes/c600-puntos-de-monitoreo-geodinamico-geodesico-1-administrados-por-el-gobie/data.csv
    sha256: 8e280a5ba01f1d5d075c49f16c8030f69a14aab975c9869b4cf27e08227a1872
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2022-01-01'
      end: '2025-12-31'
---

# PUNTOS DE MONITOREO GEODINÁMICO GEODÉSICO(1) ADMINISTRADOS POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN MACRODISTRITO

MUNICIPIO DE LA PAZ: PUNTOS DE MONITOREO GEODINÁMICO GEODÉSICO¹ ADMINISTRADOS POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN MACRODISTRITO, 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `600` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Análisis del Riesgo y Proyectos Estratégicos - Unidad de Proyectos de Gestión del Riesgo
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-07T14:07:41.092Z`
- **Registros extraídos:** 12 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c600-puntos-de-monitoreo-geodinamico-geodesico-1-administrados-por-el-gobie/datapackage.yaml) y [`data.csv`](../nodes/c600-puntos-de-monitoreo-geodinamico-geodesico-1-administrados-por-el-gobie/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Levantamiento de puntos con GPS diferencial

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c600-puntos-de-monitoreo-geodinamico-geodesico-1-administrados-por-el-gobie/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=600&o=c`, API `GET cuadro/600`).
