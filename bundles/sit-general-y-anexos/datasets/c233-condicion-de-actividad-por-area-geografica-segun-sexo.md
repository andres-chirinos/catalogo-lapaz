---
type: Dataset
title: CONDICIÓN DE ACTIVIDAD POR ÁREA GEOGRÁFICA SEGÚN SEXO
description: 'MUNICIPIO DE LA PAZ: CONDICIÓN DE ACTIVIDAD POR ÁREA GEOGRÁFICA SEGÚN SEXO, 2012 Y 2018
  ((En número de personas)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c233-condicion-de-actividad-por-area-geografica-segun-sexo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c233-condicion-de-actividad-por-area-geografica-segun-sexo/datapackage.yaml
  title: Contrato Frictionless Data Package de CONDICIÓN DE ACTIVIDAD POR ÁREA GEOGRÁFICA SEGÚN SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=233&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=233
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c233-condicion-de-actividad-por-area-geografica-segun-sexo/datapackage.yaml
    sha256: 30a36284be33d979c7cbe27a8852601001c4081f5cb3fb6a8aaef9413fa502e1
  distributions:
  - path: /nodes/c233-condicion-de-actividad-por-area-geografica-segun-sexo/data.csv
    sha256: 132d5ac7c26a91cbef07d8260996372d240e903e91e90e8d1f3c0c0df8e1f25e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2023-12-31'
---

# CONDICIÓN DE ACTIVIDAD POR ÁREA GEOGRÁFICA SEGÚN SEXO

MUNICIPIO DE LA PAZ: CONDICIÓN DE ACTIVIDAD POR ÁREA GEOGRÁFICA SEGÚN SEXO, 2012 Y 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `233` (Capítulo 2: Información General)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-11-12T20:02:53.636Z`
- **Registros extraídos:** 60 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c233-condicion-de-actividad-por-area-geografica-segun-sexo/datapackage.yaml) y [`data.csv`](../nodes/c233-condicion-de-actividad-por-area-geografica-segun-sexo/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c233-condicion-de-actividad-por-area-geografica-segun-sexo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=233&o=c`, API `GET cuadro/233`).
