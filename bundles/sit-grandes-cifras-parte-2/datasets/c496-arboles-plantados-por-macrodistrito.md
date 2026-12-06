---
type: Dataset
title: ÁRBOLES PLANTADOS POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ÁRBOLES PLANTADOS POR MACRODISTRITO, 2010 - 2022
  ((En número)). Fuente: Autoridad Ambiental Municipal - Unidad de Biodiversidad y Conservación.'
resource: /nodes/c496-arboles-plantados-por-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c496-arboles-plantados-por-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de ÁRBOLES PLANTADOS POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=496&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=496
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c496-arboles-plantados-por-macrodistrito/datapackage.yaml
    sha256: 164b8c4f84284e5d27dad884eda54dbb4ff56f83b36844e6e9aecf3f0ae1f12c
  distributions:
  - path: /nodes/c496-arboles-plantados-por-macrodistrito/data.csv
    sha256: 4fa1d17b72c0a5230540d903ddfcc0680e8fe6a50ea2291fa91619332b2e84d8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ÁRBOLES PLANTADOS POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ÁRBOLES PLANTADOS POR MACRODISTRITO, 2010 - 2022.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `496` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal - Unidad de Biodiversidad y Conservación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T23:04:58.068Z`
- **Registros extraídos:** 160 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c496-arboles-plantados-por-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c496-arboles-plantados-por-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La superficie en m2, se obtiene multiplicando el número de árboles plantados por el espacio necesario para su desarrollo que aproximadamente es de 9 m2 por plantín, tomando en cuenta la pendiente del terreno, el ancho, entre otros.
- ha: Hectárea
- m2: Metro Cuadrado

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c496-arboles-plantados-por-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=496&o=c`, API `GET cuadro/496`).
