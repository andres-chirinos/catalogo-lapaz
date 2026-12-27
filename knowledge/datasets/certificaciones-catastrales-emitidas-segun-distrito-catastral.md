---
type: Dataset
title: CERTIFICACIONES CATASTRALES EMITIDAS (1) SEGUN DISTRITO CATASTRAL, 2010-2024 (p)
description: Entre 2010 a 2024 se han emitido mas de 206 mil certificados catastrales, donde la mayor
  cantidad se realizo en el año 2015 con más de 23 mil certificados catastrales.
resource: /nodes/certificaciones-catastrales-emitidas-segun-distrito-catastral/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/certificaciones-catastrales-emitidas-segun-distrito-catastral/datapackage.yaml
  title: Contrato Frictionless Data Package de CERTIFICACIONES CATASTRALES EMITIDAS (1) SEGUN DISTRITO
    CATASTRAL, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=182)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F182.csv
  title: Espejo histórico en Kaggle (datasets/182.csv)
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
    path: /nodes/certificaciones-catastrales-emitidas-segun-distrito-catastral/datapackage.yaml
    sha256: a61fcbfc6dd4ed4fc40e7e3efb38652522e0afff6b771a88b2067698e15f3a81
  distributions:
  - path: /nodes/certificaciones-catastrales-emitidas-segun-distrito-catastral/data.csv
    sha256: c99ab62032a625369f3fba07eae2fff1703d50b0167219ef593b248b97de8b0d
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/182
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/distrito-catastral.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# CERTIFICACIONES CATASTRALES EMITIDAS (1) SEGUN DISTRITO CATASTRAL, 2010-2024 (p)

Entre 2010 a 2024 se han emitido mas de 206 mil certificados catastrales, donde la mayor cantidad se realizo en el año 2015 con más de 23 mil certificados catastrales.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Planificación, Catastro y Territorio
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación  - Dirección de Política Urbana y Territorial - Base de datos SITV2 
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=182` (última actualización SIT: `2025-07-22T20:46:40.649Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=348` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/certificaciones-catastrales-emitidas-segun-distrito-catastral/datapackage.yaml) y [`data.csv`](../nodes/certificaciones-catastrales-emitidas-segun-distrito-catastral/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/certificaciones-catastrales-emitidas-segun-distrito-catastral/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=182`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/182.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
