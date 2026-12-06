---
type: Dataset
title: ÁREAS/BARRIOS INTERVENIDOS CON ACCIONES DE MANTENIMIENTO Y/O MEJORAMIENTO, SEGÚN MACRODISTRITO,
  2010-2024 (p)
description: En 2024, se han intervenido 114 áreas/barrios con acciones de mantenimiento y/o mejoramiento;
  el Macrodistrito concentra la mayor cantidad (34), seguido por Max Paredes (22) y Mallasa (13)
resource: /nodes/areas-barrios-intervenidos-con-acciones-de-mantenimiento-y-o-mejoramiento-segun-macro/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/areas-barrios-intervenidos-con-acciones-de-mantenimiento-y-o-mejoramiento-segun-macro/datapackage.yaml
  title: Contrato Frictionless Data Package de ÁREAS/BARRIOS INTERVENIDOS CON ACCIONES DE MANTENIMIENTO
    Y/O MEJORAMIENTO, SEGÚN MACRODISTRITO, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=177)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F177.csv
  title: Espejo histórico en Kaggle (datasets/177.csv)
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
    path: /nodes/areas-barrios-intervenidos-con-acciones-de-mantenimiento-y-o-mejoramiento-segun-macro/datapackage.yaml
    sha256: 762e993f1fed96d92a82d4c416f33f86be82ece74b69de8b948526e0dcbe3032
  distributions:
  - path: /nodes/areas-barrios-intervenidos-con-acciones-de-mantenimiento-y-o-mejoramiento-segun-macro/data.csv
    sha256: 6ae80d3606f71197951018d9c769b79d4e7f3a9e48700080e9241b6681564313
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/177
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

# ÁREAS/BARRIOS INTERVENIDOS CON ACCIONES DE MANTENIMIENTO Y/O MEJORAMIENTO, SEGÚN MACRODISTRITO, 2010-2024 (p)

En 2024, se han intervenido 114 áreas/barrios con acciones de mantenimiento y/o mejoramiento; el Macrodistrito concentra la mayor cantidad (34), seguido por Max Paredes (22) y Mallasa (13)[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Infraestructura, Resiliencia y Vías
- **Entidad custodia / fuente:** Secretaría Municipal de Infraestructura Pública
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=177` (última actualización SIT: `2025-07-23T19:06:23.158Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=202` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/areas-barrios-intervenidos-con-acciones-de-mantenimiento-y-o-mejoramiento-segun-macro/datapackage.yaml) y [`data.csv`](../nodes/areas-barrios-intervenidos-con-acciones-de-mantenimiento-y-o-mejoramiento-segun-macro/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/areas-barrios-intervenidos-con-acciones-de-mantenimiento-y-o-mejoramiento-segun-macro/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=177`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/177.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
