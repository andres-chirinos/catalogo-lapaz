---
type: Dataset
title: INMUEBLES MUNICIPALES REGISTRADOS SEGUN DISTRITO CATASTRAL, 2010-2024 (p)
description: Entre 2010 a 2024 se han registrado 5.019 inmuebles municipales, siendo 2016 el año con la
  mayor cantidad de registros alcanzando 749 registros de inmuebles.
resource: /nodes/inmuebles-municipales-registrados-segun-distrito-catastral/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/inmuebles-municipales-registrados-segun-distrito-catastral/datapackage.yaml
  title: Contrato Frictionless Data Package de INMUEBLES MUNICIPALES REGISTRADOS SEGUN DISTRITO CATASTRAL,
    2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=167)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F167.csv
  title: Espejo histórico en Kaggle (datasets/167.csv)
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
    path: /nodes/inmuebles-municipales-registrados-segun-distrito-catastral/datapackage.yaml
    sha256: 2427a6dfac6c242a924b1e035e62d71d25e516a81d3b332e1d37470e74b9e7ba
  distributions:
  - path: /nodes/inmuebles-municipales-registrados-segun-distrito-catastral/data.csv
    sha256: d84347d68790410dcad6979bd61f52d707c0aabd62d25dd08cdccba1cff2d233
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/167
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/catastro-edificaciones.md
  - predicate: skos:broader
    path: /concepts/distrito-catastral.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# INMUEBLES MUNICIPALES REGISTRADOS SEGUN DISTRITO CATASTRAL, 2010-2024 (p)

Entre 2010 a 2024 se han registrado 5.019 inmuebles municipales, siendo 2016 el año con la mayor cantidad de registros alcanzando 749 registros de inmuebles.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Planificación, Catastro y Territorio
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Dirección de Política Urbana y Territorial
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=167` (última actualización SIT: `2025-07-23T13:25:19.175Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=295` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/inmuebles-municipales-registrados-segun-distrito-catastral/datapackage.yaml) y [`data.csv`](../nodes/inmuebles-municipales-registrados-segun-distrito-catastral/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/inmuebles-municipales-registrados-segun-distrito-catastral/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=167`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/167.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
