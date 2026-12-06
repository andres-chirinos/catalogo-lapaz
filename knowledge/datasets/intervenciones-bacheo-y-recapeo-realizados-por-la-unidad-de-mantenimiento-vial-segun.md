---
type: Dataset
title: INTERVENCIONES BACHEO Y RECAPEO REALIZADOS POR LA UNIDAD DE MANTENIMIENTO VIAL SEGÚN MACRODISTRITO,
  2014-2024 (p)
description: En 2024 se realizó mas de 53 mil metros cuadrados en bacheos y más de 62 mil metros cuadrados
  en recapeos. siendo el macrodistrito San Antonio el lugar donde se realizo la mayor cantidad intervenciones
  en dicha gestión.
resource: /nodes/intervenciones-bacheo-y-recapeo-realizados-por-la-unidad-de-mantenimiento-vial-segun/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/intervenciones-bacheo-y-recapeo-realizados-por-la-unidad-de-mantenimiento-vial-segun/datapackage.yaml
  title: Contrato Frictionless Data Package de INTERVENCIONES BACHEO Y RECAPEO REALIZADOS POR LA UNIDAD
    DE MANTENIMIENTO VIAL SEGÚN MACRODISTRITO, 2014-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=142)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F142.csv
  title: Espejo histórico en Kaggle (datasets/142.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2014-01-01'
      end: '2024-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/intervenciones-bacheo-y-recapeo-realizados-por-la-unidad-de-mantenimiento-vial-segun/datapackage.yaml
    sha256: 5996189fdeaa62d7cf180b52b2aa6f2542689799d63118f3f245fb60e3cb1d67
  distributions:
  - path: /nodes/intervenciones-bacheo-y-recapeo-realizados-por-la-unidad-de-mantenimiento-vial-segun/data.csv
    sha256: dda9fc04571ce2b7b9c130110fe160f959d4e341b4e6841d1c97535bea2b4fbd
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/142
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/infraestructura-vial.md
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# INTERVENCIONES BACHEO Y RECAPEO REALIZADOS POR LA UNIDAD DE MANTENIMIENTO VIAL SEGÚN MACRODISTRITO, 2014-2024 (p)

En 2024 se realizó mas de 53 mil metros cuadrados en bacheos y más de 62 mil metros cuadrados en recapeos. siendo el macrodistrito San Antonio el lugar donde se realizo la mayor cantidad intervenciones en dicha gestión.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Infraestructura, Resiliencia y Vías
- **Entidad custodia / fuente:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=142` (última actualización SIT: `2025-07-23T19:31:39.459Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=205` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/intervenciones-bacheo-y-recapeo-realizados-por-la-unidad-de-mantenimiento-vial-segun/datapackage.yaml) y [`data.csv`](../nodes/intervenciones-bacheo-y-recapeo-realizados-por-la-unidad-de-mantenimiento-vial-segun/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/intervenciones-bacheo-y-recapeo-realizados-por-la-unidad-de-mantenimiento-vial-segun/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=142`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/142.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
