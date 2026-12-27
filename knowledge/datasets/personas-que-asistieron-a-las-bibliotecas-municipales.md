---
type: Dataset
title: PERSONAS QUE ASISTIERON A LAS BIBLIOTECAS MUNICIPALES, 2010-2024 (p)
description: En 2024 mas de 206 mil personas asistieron a Bibliotecas Municipales ubicadas en el Municipio
  de La Paz. y 449 realizaron el circuito por diferentes salas y bibliotecas municipales, mediante visitas
  guiadas.
resource: /nodes/personas-que-asistieron-a-las-bibliotecas-municipales/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/personas-que-asistieron-a-las-bibliotecas-municipales/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS QUE ASISTIERON A LAS BIBLIOTECAS MUNICIPALES,
    2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=175)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F175.csv
  title: Espejo histórico en Kaggle (datasets/175.csv)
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
    path: /nodes/personas-que-asistieron-a-las-bibliotecas-municipales/datapackage.yaml
    sha256: b4c08bf7e1e7719583a6a4d37245b0537bbf7b8714d7bbe240f84bc029e69b2d
  distributions:
  - path: /nodes/personas-que-asistieron-a-las-bibliotecas-municipales/data.csv
    sha256: 2626f92734c615ff32576c1432438f571e2a190bb76e252adc639c9153526b22
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/175
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# PERSONAS QUE ASISTIERON A LAS BIBLIOTECAS MUNICIPALES, 2010-2024 (p)

En 2024 mas de 206 mil personas asistieron a Bibliotecas Municipales ubicadas en el Municipio de La Paz. y 449 realizaron el circuito por diferentes salas y bibliotecas municipales, mediante visitas guiadas.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Culturas, Museos y Turismo
- **Entidad custodia / fuente:** Secretaría Municipal de Culturas y Turismo - Dirección de Turismo y Espacios Culturales
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=175` (última actualización SIT: `2025-07-23T15:41:01.024Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=418` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/personas-que-asistieron-a-las-bibliotecas-municipales/datapackage.yaml) y [`data.csv`](../nodes/personas-que-asistieron-a-las-bibliotecas-municipales/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/personas-que-asistieron-a-las-bibliotecas-municipales/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=175`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/175.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
