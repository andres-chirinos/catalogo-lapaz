---
type: Dataset
title: OCUPACION PRINCIPAL DE LA POBLACION POR SEXO, SEGUN MACRODISTRITO Y ACTIVIDAD ECONOMICA, 1992,2001,2018,
  2023(p)
description: En 2023, la ocupación principal de la población fue en la actividad económica referente a
  venta y reparaciones (25,5% del total), seguido por Industria manufacturera (11,0%) y servicios inmobiliarios,
  empresariales y de alquiler (10,8%)
resource: /nodes/ocupacion-principal-de-la-poblacion-por-sexo-segun-macrodistrito-y-actividad-economic/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/ocupacion-principal-de-la-poblacion-por-sexo-segun-macrodistrito-y-actividad-economic/datapackage.yaml
  title: Contrato Frictionless Data Package de OCUPACION PRINCIPAL DE LA POBLACION POR SEXO, SEGUN MACRODISTRITO
    Y ACTIVIDAD ECONOMICA, 1992,2001,2018, 2023(p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=135)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F135.csv
  title: Espejo histórico en Kaggle (datasets/135.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '1992-01-01'
      end: '2001-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/ocupacion-principal-de-la-poblacion-por-sexo-segun-macrodistrito-y-actividad-economic/datapackage.yaml
    sha256: ad07b50fe07c27e9cfa4c105f93d6e49d447caebb17c4231fe5c2dd66c420e6d
  distributions:
  - path: /nodes/ocupacion-principal-de-la-poblacion-por-sexo-segun-macrodistrito-y-actividad-economic/data.csv
    sha256: 7c61f3807c0deb1aab83692c8e3eea8e17eecb599f046b936b1d65f8587cd93f
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/135
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# OCUPACION PRINCIPAL DE LA POBLACION POR SEXO, SEGUN MACRODISTRITO Y ACTIVIDAD ECONOMICA, 1992,2001,2018, 2023(p)

En 2023, la ocupación principal de la población fue en la actividad económica referente a venta y reparaciones (25,5% del total), seguido por Industria manufacturera (11,0%) y servicios inmobiliarios, empresariales y de alquiler (10,8%)[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Demografía, Población y Economía
- **Entidad custodia / fuente:** Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992 y 2001 - Secretaría Municipal de Planificación. Encuesta Municipal de Hogares 2018 y 2023
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=135` (última actualización SIT: `2025-07-23T17:30:46.547Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=232` (Capítulo 2).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/ocupacion-principal-de-la-poblacion-por-sexo-segun-macrodistrito-y-actividad-economic/datapackage.yaml) y [`data.csv`](../nodes/ocupacion-principal-de-la-poblacion-por-sexo-segun-macrodistrito-y-actividad-economic/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/ocupacion-principal-de-la-poblacion-por-sexo-segun-macrodistrito-y-actividad-economic/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=135`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/135.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
