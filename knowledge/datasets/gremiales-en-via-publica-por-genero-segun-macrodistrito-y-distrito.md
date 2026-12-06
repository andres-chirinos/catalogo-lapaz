---
type: Dataset
title: GREMIALES EN VIA PUBLICA POR GÉNERO SEGUN MACRODISTRITO Y DISTRITO, 2010-2024 (p)
description: En 2024 habían mas de 26 mil gremiales en vía pública de los cuales cerca de 22 mll son mujeres
  y 4.504 son hombres
resource: /nodes/gremiales-en-via-publica-por-genero-segun-macrodistrito-y-distrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/gremiales-en-via-publica-por-genero-segun-macrodistrito-y-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de GREMIALES EN VIA PUBLICA POR GÉNERO SEGUN MACRODISTRITO
    Y DISTRITO, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=133)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F133.csv
  title: Espejo histórico en Kaggle (datasets/133.csv)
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
    path: /nodes/gremiales-en-via-publica-por-genero-segun-macrodistrito-y-distrito/datapackage.yaml
    sha256: 659d9eb744a8a45ef84455a7f626d8b3fbedd3f8028e3947abc569d37899f856
  distributions:
  - path: /nodes/gremiales-en-via-publica-por-genero-segun-macrodistrito-y-distrito/data.csv
    sha256: fab1af71cefc4eb5d311fe987a05e46e064c4716e7b8acc1adf55c6bd26479b8
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/133
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/demografia-pobreza.md
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# GREMIALES EN VIA PUBLICA POR GÉNERO SEGUN MACRODISTRITO Y DISTRITO, 2010-2024 (p)

En 2024 habían mas de 26 mil gremiales en vía pública de los cuales cerca de 22 mll son mujeres y 4.504 son hombres[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Demografía, Población y Economía
- **Entidad custodia / fuente:** Secretaría Municipal de Desarrollo Económico - Dirección de Actividades Económicas y Mercados
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=133` (última actualización SIT: `2025-07-23T17:53:08.784Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=383` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/gremiales-en-via-publica-por-genero-segun-macrodistrito-y-distrito/datapackage.yaml) y [`data.csv`](../nodes/gremiales-en-via-publica-por-genero-segun-macrodistrito-y-distrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/gremiales-en-via-publica-por-genero-segun-macrodistrito-y-distrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=133`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/133.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
