---
type: Dataset
title: ASFALTOS Y BACHEOS EJECUTADOS POR MACRODISTRITO, 2010-2024 (p)
description: Entre 2010 a 2024 se han ejecutado mas de 2,7 millones de metros cuadrados en asfaltos y
  bacheos en el Municipio de La Paz, donde la mayor parte se realizo en el Macrodistrito Sur (577.709
  m2) seguido por el Macrodistrito Periférica (461.495)
resource: /nodes/asfaltos-y-bacheos-ejecutados-por-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/asfaltos-y-bacheos-ejecutados-por-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de ASFALTOS Y BACHEOS EJECUTADOS POR MACRODISTRITO, 2010-2024
    (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=143)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F143.csv
  title: Espejo histórico en Kaggle (datasets/143.csv)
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
    path: /nodes/asfaltos-y-bacheos-ejecutados-por-macrodistrito/datapackage.yaml
    sha256: 5d8c584939b3db7752db95ba868258651d31b3b9ff44508d5e78a6e61fdb0ecd
  distributions:
  - path: /nodes/asfaltos-y-bacheos-ejecutados-por-macrodistrito/data.csv
    sha256: 47882d35b3d38c9548354cae4780a3f287688a310032e00655579845b68d0bf9
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/143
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

# ASFALTOS Y BACHEOS EJECUTADOS POR MACRODISTRITO, 2010-2024 (p)

Entre 2010 a 2024 se han ejecutado mas de 2,7 millones de metros cuadrados en asfaltos y bacheos en el Municipio de La Paz, donde la mayor parte se realizo en el Macrodistrito Sur (577.709 m2) seguido por el Macrodistrito Periférica (461.495)[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Infraestructura, Resiliencia y Vías
- **Entidad custodia / fuente:** Empresa Municipal de Asfaltos y Vías
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=143` (última actualización SIT: `2025-07-23T19:29:21.566Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=562` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/asfaltos-y-bacheos-ejecutados-por-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/asfaltos-y-bacheos-ejecutados-por-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/asfaltos-y-bacheos-ejecutados-por-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=143`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/143.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
