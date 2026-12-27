---
type: Dataset
title: VÍAS EMPEDRADAS (1) SEGÚN MACRODISTRITO, 2010-2024 (p)
description: Entre 2010 a 2024 se han realizado más de mil vías empedradas en el Municipio de La Paz,
  donde el mayor número de estas intervenciones se las realizó en el Macrodistrito Sur (404 vías en el
  lapso mencionado.), seguido por el Macrodistrito Periférica (233)
resource: /nodes/vias-empedradas-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/vias-empedradas-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de VÍAS EMPEDRADAS (1) SEGÚN MACRODISTRITO, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=154)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F154.csv
  title: Espejo histórico en Kaggle (datasets/154.csv)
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
    path: /nodes/vias-empedradas-segun-macrodistrito/datapackage.yaml
    sha256: 6738ad88e2113cced376a76e3ab80b9d2183fc966e9011d57600ad9f9e0c91e7
  distributions:
  - path: /nodes/vias-empedradas-segun-macrodistrito/data.csv
    sha256: e3eb75d5a4033886a466883e50b7eab2441dd251af623ebd07f38a81876147dc
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/154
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

# VÍAS EMPEDRADAS (1) SEGÚN MACRODISTRITO, 2010-2024 (p)

Entre 2010 a 2024 se han realizado más de mil vías empedradas en el Municipio de La Paz, donde el mayor número de estas intervenciones se las realizó en el Macrodistrito Sur (404 vías en el lapso mencionado.), seguido por el Macrodistrito Periférica (233)[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Infraestructura, Resiliencia y Vías
- **Entidad custodia / fuente:** Subalcaldías
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=154` (última actualización SIT: `2025-07-23T19:23:38.901Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=568` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/vias-empedradas-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/vias-empedradas-segun-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/vias-empedradas-segun-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=154`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/154.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
