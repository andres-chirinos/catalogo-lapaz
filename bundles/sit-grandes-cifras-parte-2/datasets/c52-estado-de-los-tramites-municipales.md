---
type: Dataset
title: ESTADO DE LOS TRÁMITES MUNICIPALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTADOS DE LOS TRÁMITES MUNICIPALES, 2010 - 2021
  (p) ((En número de trámites)). Fuente: Secretaría Municipal de Administración y finanzas - Dirección
  de Administración General.'
resource: /nodes/c52-estado-de-los-tramites-municipales/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c52-estado-de-los-tramites-municipales/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTADO DE LOS TRÁMITES MUNICIPALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=52&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=52
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c52-estado-de-los-tramites-municipales/datapackage.yaml
    sha256: f49138fba92b8d9891fa3284997c049067ee20faa43c266d6d8a4029d561f310
  distributions:
  - path: /nodes/c52-estado-de-los-tramites-municipales/data.csv
    sha256: 3503fb5c361004a914e9e4f39dd1128e0a64347b23ac3f2c070f7a8e4af808a2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ESTADO DE LOS TRÁMITES MUNICIPALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTADOS DE LOS TRÁMITES MUNICIPALES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `52` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y finanzas - Dirección de Administración General
- **Unidad de medida:** (En número de trámites)
- **Última actualización SIT:** `2026-09-10T18:33:21.699Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c52-estado-de-los-tramites-municipales/datapackage.yaml) y [`data.csv`](../nodes/c52-estado-de-los-tramites-municipales/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Sistemas utilizados: Para las gestiones 2010 a 2022, los datos corresponden al Sistema de Tramites Municipales SITRAM 24/7. A finales de la gestión 2023 se implemento el Sistema de Tramites Municipales ecológico (e-Sitram), por tanto, para dicha gestión se consideró la información disponible en ambos sistemas, SITRAM 24/7 y e-Sitram, según corresponda.
- Gestiones 2024 y 2025: Los datos corresponden al sistema e-Sitram, implementado como sistema vigente para la gestión de tramites municipales
- Copias de tramites: Los datos consignados en el presente cuadro no incluyen las copias de tramites generadas durante cada gestión.
- Fuente de información: Los datos históricos correspondientes al periodo 2010-2022 fueron obtenidos de los registros disponibles del SITRAM 24/7. Los datos correspondientes a 2023- 2025 fueron obtenidos de los módulos de reporte de e-Sitram, complementándose la gestión 2023 con la información disponible en ambos sistemas.
- Alcance de categorías: Las cantidades consignadas en "Tramites creados", "Tramites en curso" y "Tramites concluidos" corresponden a los tramites creados, en curso y concluidos dentro de la gestión consultada, respectivamente. SITRAM 24/7: Sistema de Tramites Municipales 24/7 e-Sitram: Sistema de Tramites Municipales ecológico

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c52-estado-de-los-tramites-municipales/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=52&o=c`, API `GET cuadro/52`).
