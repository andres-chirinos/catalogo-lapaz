---
type: Dataset
title: PERSONAS QUE CONSULTARON BIBLIOGRAFÍA EN LAS BIBLIOTECAS MUNICIPALES, 2010-2024 (p)
description: En 2024 más de 39 mil personas consultaron bibliografía en las bibliotecas municipales y
  mas de 28 mil personas realizaron las consultas en los telecentros municipales
resource: /nodes/personas-que-consultaron-bibliografia-en-las-bibliotecas-municipales/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/personas-que-consultaron-bibliografia-en-las-bibliotecas-municipales/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS QUE CONSULTARON BIBLIOGRAFÍA EN LAS BIBLIOTECAS
    MUNICIPALES, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=148)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F148.csv
  title: Espejo histórico en Kaggle (datasets/148.csv)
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
      end: '2024-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/personas-que-consultaron-bibliografia-en-las-bibliotecas-municipales/datapackage.yaml
    sha256: 911947c337b1d9a7053c81e2b9f33d7a4c5d9f8a88e0bf6ba00457d014f01d93
  distributions:
  - path: /nodes/personas-que-consultaron-bibliografia-en-las-bibliotecas-municipales/data.csv
    sha256: 3ec478e4eadcfee174b1d18dfb4e022aa966ddf22c81a63bab69a3afe0ba3887
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/148
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# PERSONAS QUE CONSULTARON BIBLIOGRAFÍA EN LAS BIBLIOTECAS MUNICIPALES, 2010-2024 (p)

En 2024 más de 39 mil personas consultaron bibliografía en las bibliotecas municipales y mas de 28 mil personas realizaron las consultas en los telecentros municipales[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Culturas, Museos y Turismo
- **Entidad custodia / fuente:** Secretaría Municipal de Culturas y Turismo - Dirección de Turismo y Espacios Culturales
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=148` (última actualización SIT: `2025-07-23T15:52:05.608Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=419` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/personas-que-consultaron-bibliografia-en-las-bibliotecas-municipales/datapackage.yaml) y [`data.csv`](../nodes/personas-que-consultaron-bibliografia-en-las-bibliotecas-municipales/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/personas-que-consultaron-bibliografia-en-las-bibliotecas-municipales/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=148`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/148.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
