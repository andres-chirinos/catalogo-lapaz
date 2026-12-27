---
type: Dataset
title: REMODELACIONES APROBADAS SEGUN MACRODISTRITO, 2010-2023
description: Entre 2010 a 2023 se han aprobado 123 remodelaciones en el Municipio de La Paz, siendo el
  mayor número de estas en el Macrodistrito Periférica con 35 aprobaciones.
resource: /nodes/remodelaciones-aprobadas-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/remodelaciones-aprobadas-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de REMODELACIONES APROBADAS SEGUN MACRODISTRITO, 2010-2023
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=155)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F155.csv
  title: Espejo histórico en Kaggle (datasets/155.csv)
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
      end: '2023-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/remodelaciones-aprobadas-segun-macrodistrito/datapackage.yaml
    sha256: df1ae967e20b448225463233a83574e23182cf85ca9bf92a4f1a69d2d83d011f
  distributions:
  - path: /nodes/remodelaciones-aprobadas-segun-macrodistrito/data.csv
    sha256: 4cb361a0f67f6f44754e116c366ae7abac13cb36a179a88c50055656da233f42
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/155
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

# REMODELACIONES APROBADAS SEGUN MACRODISTRITO, 2010-2023

Entre 2010 a 2023 se han aprobado 123 remodelaciones en el Municipio de La Paz, siendo el mayor número de estas en el Macrodistrito Periférica con 35 aprobaciones.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Planificación, Catastro y Territorio
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=155` (última actualización SIT: `2025-07-23T13:43:03.195Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=356` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/remodelaciones-aprobadas-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/remodelaciones-aprobadas-segun-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/remodelaciones-aprobadas-segun-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=155`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/155.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
