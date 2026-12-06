---
type: Dataset
title: PERCEPCION SOBRE LA UTILIDAD DEL DESAYUNO ESCOLAR PARA LA NUTRICION, SEGUN MACRODISTRITO, 2011-2016
description: La percepción del desayuno escolar en 2016 es de un 72% de aprobación a nivel municipal.
resource: /nodes/percepcion-sobre-la-utilidad-del-desayuno-escolar-para-la-nutricion-segun-macrodistri/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/percepcion-sobre-la-utilidad-del-desayuno-escolar-para-la-nutricion-segun-macrodistri/datapackage.yaml
  title: Contrato Frictionless Data Package de PERCEPCION SOBRE LA UTILIDAD DEL DESAYUNO ESCOLAR PARA
    LA NUTRICION, SEGUN MACRODISTRITO, 2011-2016
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=131)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F131.csv
  title: Espejo histórico en Kaggle (datasets/131.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2016-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/percepcion-sobre-la-utilidad-del-desayuno-escolar-para-la-nutricion-segun-macrodistri/datapackage.yaml
    sha256: 4a0fcae54894c681d947ead34d0ebc98093706a7eca93f9eac0e901b095ae81e
  distributions:
  - path: /nodes/percepcion-sobre-la-utilidad-del-desayuno-escolar-para-la-nutricion-segun-macrodistri/data.csv
    sha256: ee3967cdb2300211f8a198b09a587c3111474d4f0b4c5a45288854d1ef6cb607
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/131
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: skos:broader
    path: /concepts/nutricion-educacion.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# PERCEPCION SOBRE LA UTILIDAD DEL DESAYUNO ESCOLAR PARA LA NUTRICION, SEGUN MACRODISTRITO, 2011-2016

La percepción del desayuno escolar en 2016 es de un 72% de aprobación a nivel municipal.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Educación y Desarrollo Social
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal SISMA 2011, 2012, 2014 y 2016
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=131` (última actualización SIT: `2025-07-23T18:38:01.702Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=284` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/percepcion-sobre-la-utilidad-del-desayuno-escolar-para-la-nutricion-segun-macrodistri/datapackage.yaml) y [`data.csv`](../nodes/percepcion-sobre-la-utilidad-del-desayuno-escolar-para-la-nutricion-segun-macrodistri/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/percepcion-sobre-la-utilidad-del-desayuno-escolar-para-la-nutricion-segun-macrodistri/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=131`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/131.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
