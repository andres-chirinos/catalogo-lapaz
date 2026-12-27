---
type: Dataset
title: LINEAS DE POBREZA Y POBREZA EXTREMA EN BOLIVIANOS POR PERSONA AL MES, SEGÚN ÁREA, 2010-2023
description: En 2023, en el Municipio de La Paz se tenia una línea de pobreza de Bs1.092 por persona/mes
  y Bs532,9 por persona/mes en línea e pobreza extrema
resource: /nodes/lineas-de-pobreza-y-pobreza-extrema-en-bolivianos-por-persona-al-mes-segun-area/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/lineas-de-pobreza-y-pobreza-extrema-en-bolivianos-por-persona-al-mes-segun-area/datapackage.yaml
  title: Contrato Frictionless Data Package de LINEAS DE POBREZA Y POBREZA EXTREMA EN BOLIVIANOS POR PERSONA
    AL MES, SEGÚN ÁREA, 2010-2023
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=168)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F168.csv
  title: Espejo histórico en Kaggle (datasets/168.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2023-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/lineas-de-pobreza-y-pobreza-extrema-en-bolivianos-por-persona-al-mes-segun-area/datapackage.yaml
    sha256: df588ab0c5420539095ea7f741ed7571d8f90196849847f4118460001fde261e
  distributions:
  - path: /nodes/lineas-de-pobreza-y-pobreza-extrema-en-bolivianos-por-persona-al-mes-segun-area/data.csv
    sha256: fbf10dbd8b1bb87ae706da5bc8ca9dc5d955cdf8a126849cafdf8605c3a75177
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/168
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/demografia-pobreza.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# LINEAS DE POBREZA Y POBREZA EXTREMA EN BOLIVIANOS POR PERSONA AL MES, SEGÚN ÁREA, 2010-2023

En 2023, en el Municipio de La Paz se tenia una línea de pobreza de Bs1.092 por persona/mes y Bs532,9 por persona/mes en línea e pobreza extrema[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Demografía, Población y Economía
- **Entidad custodia / fuente:** Instituto Nacional de Estadística- UDAPE en base a datos del INE (Encuesta de Presupuestos Familiares 1990, Encuesta de EVI-FIS 1997, Encuesta de Hogares Programa Medición de Condiciones de Vida). Encuesta de Presupuestos Familiares 2015-2016
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=168` (última actualización SIT: `2025-07-23T17:28:15.491Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=225` (Capítulo 2).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/lineas-de-pobreza-y-pobreza-extrema-en-bolivianos-por-persona-al-mes-segun-area/datapackage.yaml) y [`data.csv`](../nodes/lineas-de-pobreza-y-pobreza-extrema-en-bolivianos-por-persona-al-mes-segun-area/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/lineas-de-pobreza-y-pobreza-extrema-en-bolivianos-por-persona-al-mes-segun-area/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=168`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/168.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
