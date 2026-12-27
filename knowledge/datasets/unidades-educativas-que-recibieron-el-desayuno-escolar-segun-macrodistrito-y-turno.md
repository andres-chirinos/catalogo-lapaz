---
type: Dataset
title: UNIDADES EDUCATIVAS QUE RECIBIERON EL DESAYUNO ESCOLAR SEGÚN MACRODISTRITO Y TURNO, 2010-2024 (p)
description: En 2024, 368 unidades educativas en el Municipio de La Paz fueron beneficiadas con el desayuno
  escolar..
resource: /nodes/unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-turno/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-turno/datapackage.yaml
  title: Contrato Frictionless Data Package de UNIDADES EDUCATIVAS QUE RECIBIERON EL DESAYUNO ESCOLAR
    SEGÚN MACRODISTRITO Y TURNO, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=152)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F152.csv
  title: Espejo histórico en Kaggle (datasets/152.csv)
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
    path: /nodes/unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-turno/datapackage.yaml
    sha256: b25ec76f391164d3aa9a91dafb79218c52548de361a9d3e9666f54a6e2762bc4
  distributions:
  - path: /nodes/unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-turno/data.csv
    sha256: 1a9fa53a8d6b95c26de83a855abc5b7ddaae626b6d8d18266352028510d7c251
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/152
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

# UNIDADES EDUCATIVAS QUE RECIBIERON EL DESAYUNO ESCOLAR SEGÚN MACRODISTRITO Y TURNO, 2010-2024 (p)

En 2024, 368 unidades educativas en el Municipio de La Paz fueron beneficiadas con el desayuno escolar..[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Educación y Desarrollo Social
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=152` (última actualización SIT: `2025-07-23T18:54:06.986Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=282` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-turno/datapackage.yaml) y [`data.csv`](../nodes/unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-turno/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-turno/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=152`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/152.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
