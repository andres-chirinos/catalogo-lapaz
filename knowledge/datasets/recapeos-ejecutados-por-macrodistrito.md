---
type: Dataset
title: RECAPEOS EJECUTADOS POR MACRODISTRITO, 2012-2024 (p)
description: Entre 2012 a 2024 se han realizado más de 624 mil metros cuadrados en recapeos en el Municipio
  de La Paz, siendo 2023 el año con la mayor cantidad de estas intervenciones alcanzando más de 144 mil
  metros cuadrados en recapeos.
resource: /nodes/recapeos-ejecutados-por-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/recapeos-ejecutados-por-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de RECAPEOS EJECUTADOS POR MACRODISTRITO, 2012-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=141)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F141.csv
  title: Espejo histórico en Kaggle (datasets/141.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2024-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/recapeos-ejecutados-por-macrodistrito/datapackage.yaml
    sha256: 8daefcfe7264b8916c1c8d1ff4dedfc0abbc48f64c6a787e681f274da8628a8c
  distributions:
  - path: /nodes/recapeos-ejecutados-por-macrodistrito/data.csv
    sha256: 9b95d58dc438adcac54915baeb9131e8407aadc36529b5e27f624938790af42e
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/141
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

# RECAPEOS EJECUTADOS POR MACRODISTRITO, 2012-2024 (p)

Entre 2012 a 2024 se han realizado más de 624 mil metros cuadrados en recapeos en el Municipio de La Paz, siendo 2023 el año con la mayor cantidad de estas intervenciones alcanzando más de 144 mil metros cuadrados en recapeos.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Infraestructura, Resiliencia y Vías
- **Entidad custodia / fuente:** Empresa Municipal de Asfaltos y Vías
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=141` (última actualización SIT: `2025-07-23T19:33:50.591Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=563` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/recapeos-ejecutados-por-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/recapeos-ejecutados-por-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/recapeos-ejecutados-por-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=141`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/141.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
