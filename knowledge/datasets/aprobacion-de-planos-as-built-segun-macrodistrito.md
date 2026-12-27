---
type: Dataset
title: APROBACION DE PLANOS AS BUILT SEGUN MACRODISTRITO, 2010-2024 (p)
description: Entre 2010 a 2024 se han aprobado 1.633 planos as built en el Municipio de La Paz, donde
  el mayor número de estas se realizó en el macrodistrito Sur con 813 aprobaciones.
resource: /nodes/aprobacion-de-planos-as-built-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/aprobacion-de-planos-as-built-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de APROBACION DE PLANOS AS BUILT SEGUN MACRODISTRITO, 2010-2024
    (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=161)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F161.csv
  title: Espejo histórico en Kaggle (datasets/161.csv)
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
    path: /nodes/aprobacion-de-planos-as-built-segun-macrodistrito/datapackage.yaml
    sha256: c33bd86d483a71040ffeb162eae69b95872faa7773f0a12cad5eb565fcc5010a
  distributions:
  - path: /nodes/aprobacion-de-planos-as-built-segun-macrodistrito/data.csv
    sha256: 66f695c66c375d86f63d3656499ecd877008a58ada924b6fd610b0f130ea4f56
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/161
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

# APROBACION DE PLANOS AS BUILT SEGUN MACRODISTRITO, 2010-2024 (p)

Entre 2010 a 2024 se han aprobado 1.633 planos as built en el Municipio de La Paz, donde el mayor número de estas se realizó en el macrodistrito Sur con 813 aprobaciones.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Planificación, Catastro y Territorio
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Dirección de Administración y Control Territorial
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=161` (última actualización SIT: `2025-07-22T20:42:13.117Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=354` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/aprobacion-de-planos-as-built-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/aprobacion-de-planos-as-built-segun-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/aprobacion-de-planos-as-built-segun-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=161`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/161.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
