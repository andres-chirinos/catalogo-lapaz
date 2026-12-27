---
type: Dataset
title: POBLACION POR SEXO SEGUN GRUPOS DE EDAD, 1992, 2001, 2012 y 2025 (pry)
description: Para 2023 se proyecta que la población del Municipio de La Paz supere el millón de habitantes.
resource: /nodes/poblacion-por-sexo-segun-grupos-de-edad-pry/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/poblacion-por-sexo-segun-grupos-de-edad-pry/datapackage.yaml
  title: Contrato Frictionless Data Package de POBLACION POR SEXO SEGUN GRUPOS DE EDAD, 1992, 2001, 2012
    y 2025 (pry)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=144)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F144.csv
  title: Espejo histórico en Kaggle (datasets/144.csv)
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
    path: /nodes/poblacion-por-sexo-segun-grupos-de-edad-pry/datapackage.yaml
    sha256: 5efc9e20a633f745136625fe188c742bb75800f3c2b0a083f88500cf0879c7cd
  distributions:
  - path: /nodes/poblacion-por-sexo-segun-grupos-de-edad-pry/data.csv
    sha256: 18a208dc82ce13643ceaf30c5e8699da019298f33660707a3861353be26a6e01
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/144
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# POBLACION POR SEXO SEGUN GRUPOS DE EDAD, 1992, 2001, 2012 y 2025 (pry)

Para 2023 se proyecta que la población del Municipio de La Paz supere el millón de habitantes.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Demografía, Población y Economía
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Instituto Nacional de Estadística. Censo Nacional de Población y Vivienda 1992, 2001
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=144` (última actualización SIT: `2025-07-23T17:34:14.319Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=220` (Capítulo 2).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/poblacion-por-sexo-segun-grupos-de-edad-pry/datapackage.yaml) y [`data.csv`](../nodes/poblacion-por-sexo-segun-grupos-de-edad-pry/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/poblacion-por-sexo-segun-grupos-de-edad-pry/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=144`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/144.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
