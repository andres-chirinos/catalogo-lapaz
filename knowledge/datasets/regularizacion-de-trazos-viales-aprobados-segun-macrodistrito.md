---
type: Dataset
title: REGULARIZACIÓN DE TRAZOS VIALES APROBADOS SEGÚN MACRODISTRITO, 2010-2024 (p)
description: Entre 2010 a 2024 se han regularizado 795 trazos viales, siendo Cotahuma el macrodistrito
  con el mayor numero de regularizaciones (189 regularizaciones) y 2012 el año con el mayor número de
  estas regularizaciones.
resource: /nodes/regularizacion-de-trazos-viales-aprobados-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/regularizacion-de-trazos-viales-aprobados-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de REGULARIZACIÓN DE TRAZOS VIALES APROBADOS SEGÚN MACRODISTRITO,
    2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=125)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F125.csv
  title: Espejo histórico en Kaggle (datasets/125.csv)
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
    path: /nodes/regularizacion-de-trazos-viales-aprobados-segun-macrodistrito/datapackage.yaml
    sha256: ef1c826644b5eb5ab45d0da695724eed7afcaff6e26c54d310fd6b5ae1bda5f8
  distributions:
  - path: /nodes/regularizacion-de-trazos-viales-aprobados-segun-macrodistrito/data.csv
    sha256: eae82d607ac6a3401a882c1e7a4e72c58f42171a5b08bdfbbca2bee0e7a9b824
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/125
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

# REGULARIZACIÓN DE TRAZOS VIALES APROBADOS SEGÚN MACRODISTRITO, 2010-2024 (p)

Entre 2010 a 2024 se han regularizado 795 trazos viales, siendo Cotahuma el macrodistrito con el mayor numero de regularizaciones (189 regularizaciones) y 2012 el año con el mayor número de estas regularizaciones.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Infraestructura, Resiliencia y Vías
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=125` (última actualización SIT: `2025-07-23T19:41:07.855Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=358` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/regularizacion-de-trazos-viales-aprobados-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/regularizacion-de-trazos-viales-aprobados-segun-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/regularizacion-de-trazos-viales-aprobados-segun-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=125`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/125.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
