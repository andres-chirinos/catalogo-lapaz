---
type: Dataset
title: APROBACION DE PERMISOS DE CONSTRUCCION SEGUN MACRODISTRITO, 2010-2024 (p)
description: Entre 2010 a 2024 se han aprobado más de 8 mil permisos de construcción en el Municipio de
  La Paz. donde el mayor número de estas se encuentra en el macrodistrito Sur con 2.648 aprobaciones y
  el año de con mayor número de aprobaciones fue 2011.
resource: /nodes/aprobacion-de-permisos-de-construccion-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/aprobacion-de-permisos-de-construccion-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de APROBACION DE PERMISOS DE CONSTRUCCION SEGUN MACRODISTRITO,
    2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=123)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F123.csv
  title: Espejo histórico en Kaggle (datasets/123.csv)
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
    path: /nodes/aprobacion-de-permisos-de-construccion-segun-macrodistrito/datapackage.yaml
    sha256: 3e0c406758a2fde886b27c46023815484c6d1b6e947cde05bd069bf3b312c6cb
  distributions:
  - path: /nodes/aprobacion-de-permisos-de-construccion-segun-macrodistrito/data.csv
    sha256: 76bdc2ab9312602a1a81bb3e685ce47dc2cfc1e4d454bd1152b39bb4d96b43b1
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/123
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/catastro-edificaciones.md
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# APROBACION DE PERMISOS DE CONSTRUCCION SEGUN MACRODISTRITO, 2010-2024 (p)

Entre 2010 a 2024 se han aprobado más de 8 mil permisos de construcción en el Municipio de La Paz. donde el mayor número de estas se encuentra en el macrodistrito Sur con 2.648 aprobaciones y el año de con mayor número de aprobaciones fue 2011.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Planificación, Catastro y Territorio
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Dirección de Administración y Control Territorial
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=123` (última actualización SIT: `2025-07-22T20:38:51.286Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=353` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/aprobacion-de-permisos-de-construccion-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/aprobacion-de-permisos-de-construccion-segun-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/aprobacion-de-permisos-de-construccion-segun-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=123`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/123.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
