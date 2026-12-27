---
type: Dataset
title: TASA DE DEPENDENCIA DEMOGRÁFICA (1) SEGÚN MACRODISTRITO Y DISTRITO
description: 'MUNICIPIO DE LA PAZ: TASA DE DEPENDENCIA DEMOGRÁFICA (1) SEGÚN MACRODISTRITO Y DISTRITO,
  1992, 2001 Y 2018 ((En porcentaje)). Fuente: Instituto Nacional de Estadística. Censo Nacional de Población
  y Vivienda 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares, 2023.'
resource: /nodes/c223-tasa-de-dependencia-demografica-1-segun-macrodistrito-y-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c223-tasa-de-dependencia-demografica-1-segun-macrodistrito-y-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de TASA DE DEPENDENCIA DEMOGRÁFICA (1) SEGÚN MACRODISTRITO
    Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=223&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=223
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c223-tasa-de-dependencia-demografica-1-segun-macrodistrito-y-distrito/datapackage.yaml
    sha256: 3dc71939a279be6b6c1c6e8b2a509fe2d88e2b826e5e6b3c9410e9b04ea11026
  distributions:
  - path: /nodes/c223-tasa-de-dependencia-demografica-1-segun-macrodistrito-y-distrito/data.csv
    sha256: e287aadd3aef94ba3a4d1a7413137f3f523a65712fa13b5a37686a61c6d3c6f4
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2023-12-31'
---

# TASA DE DEPENDENCIA DEMOGRÁFICA (1) SEGÚN MACRODISTRITO Y DISTRITO

MUNICIPIO DE LA PAZ: TASA DE DEPENDENCIA DEMOGRÁFICA (1) SEGÚN MACRODISTRITO Y DISTRITO, 1992, 2001 Y 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `223` (Capítulo 2: Información General)
- **Fuente institucional:** Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares, 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-09-30T20:51:55.994Z`
- **Registros extraídos:** 99 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c223-tasa-de-dependencia-demografica-1-segun-macrodistrito-y-distrito/datapackage.yaml) y [`data.csv`](../nodes/c223-tasa-de-dependencia-demografica-1-segun-macrodistrito-y-distrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Indicador que expresa la relación entre la población menor de 15 años y mayor de 64 años con respecto a la población adulta (de 15 a 64 años)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c223-tasa-de-dependencia-demografica-1-segun-macrodistrito-y-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=223&o=c`, API `GET cuadro/223`).
