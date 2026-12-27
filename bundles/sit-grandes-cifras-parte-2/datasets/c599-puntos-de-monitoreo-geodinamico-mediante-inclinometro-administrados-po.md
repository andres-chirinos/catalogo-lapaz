---
type: Dataset
title: PUNTOS DE MONITOREO GEODINÁMICO MEDIANTE INCLINÓMETRO ADMINISTRADOS POR EL GOBIERNO AUTÓNOMO MUNICIPAL
  DE LA PAZ SEGÚN MACRODISTRITO
description: 'MUNICIPIO DE LA PAZ: PUNTOS DE MONITOREO GEODINÁMICO MEDIANTE INCLINÓMETRO ADMINISTRADOS
  POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN MACRODISTRITO, 2022 (p) ((En número)). Fuente: Secretaría
  Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Análisis del Riesgo y Proyectos
  Estratégicos - Unidad de Sistema de Alerta Temprana.'
resource: /nodes/c599-puntos-de-monitoreo-geodinamico-mediante-inclinometro-administrados-po/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c599-puntos-de-monitoreo-geodinamico-mediante-inclinometro-administrados-po/datapackage.yaml
  title: Contrato Frictionless Data Package de PUNTOS DE MONITOREO GEODINÁMICO MEDIANTE INCLINÓMETRO ADMINISTRADOS
    POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=599&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=599
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c599-puntos-de-monitoreo-geodinamico-mediante-inclinometro-administrados-po/datapackage.yaml
    sha256: fb25b13a557ea9370bd7cd662c23517fc1576a8e137d28634b72fdd60ae4a12a
  distributions:
  - path: /nodes/c599-puntos-de-monitoreo-geodinamico-mediante-inclinometro-administrados-po/data.csv
    sha256: ab1e9367eb6ef2f5a8846d940ca017daf5ff2b9b496418673444a36298a1ba77
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2022-01-01'
      end: '2025-12-31'
---

# PUNTOS DE MONITOREO GEODINÁMICO MEDIANTE INCLINÓMETRO ADMINISTRADOS POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN MACRODISTRITO

MUNICIPIO DE LA PAZ: PUNTOS DE MONITOREO GEODINÁMICO MEDIANTE INCLINÓMETRO ADMINISTRADOS POR EL GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ SEGÚN MACRODISTRITO, 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `599` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Análisis del Riesgo y Proyectos Estratégicos - Unidad de Sistema de Alerta Temprana
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-07T14:41:44.079Z`
- **Registros extraídos:** 12 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c599-puntos-de-monitoreo-geodinamico-mediante-inclinometro-administrados-po/datapackage.yaml) y [`data.csv`](../nodes/c599-puntos-de-monitoreo-geodinamico-mediante-inclinometro-administrados-po/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- A la fecha se cuenta con 77 puntos de monitoreo geotécnico con inclinómetro instalados, de los cuales 52 puntos de monitoreo se encuentran operativos.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c599-puntos-de-monitoreo-geodinamico-mediante-inclinometro-administrados-po/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=599&o=c`, API `GET cuadro/599`).
