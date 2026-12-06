---
type: Dataset
title: UNIDADES EDUCATIVAS QUE RECIBIERON EL DESAYUNO ESCOLAR SEGÚN MACRODISTRITO Y NIVEL, 2010-2024 (p)
description: En 2024, 368 unidades educativas en el Municipio de La Paz fueron beneficiadas con el desayuno
  escolar..
resource: /nodes/unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-nivel/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-nivel/datapackage.yaml
  title: Contrato Frictionless Data Package de UNIDADES EDUCATIVAS QUE RECIBIERON EL DESAYUNO ESCOLAR
    SEGÚN MACRODISTRITO Y NIVEL, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=128)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F128.csv
  title: Espejo histórico en Kaggle (datasets/128.csv)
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
    path: /nodes/unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-nivel/datapackage.yaml
    sha256: 475a97d73f5356f2151aa6a8b11e14785dafac09b5784087bb00bf4242010e43
  distributions:
  - path: /nodes/unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-nivel/data.csv
    sha256: b1d741e8f7bab3d317786e04003634e97b1cfbfadc8356bfdb171e14c67e0309
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/128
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

# UNIDADES EDUCATIVAS QUE RECIBIERON EL DESAYUNO ESCOLAR SEGÚN MACRODISTRITO Y NIVEL, 2010-2024 (p)

En 2024, 368 unidades educativas en el Municipio de La Paz fueron beneficiadas con el desayuno escolar..[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Educación y Desarrollo Social
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=128` (última actualización SIT: `2025-07-23T18:48:01.963Z`).[^sit-datos-abiertos]
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-nivel/datapackage.yaml) y [`data.csv`](../nodes/unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-nivel/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodistrito-y-nivel/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=128`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/128.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
