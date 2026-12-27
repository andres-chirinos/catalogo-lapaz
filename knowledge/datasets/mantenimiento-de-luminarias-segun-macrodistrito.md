---
type: Dataset
title: MANTENIMIENTO DE LUMINARIAS SEGUN MACRODISTRITO, 2010-2024 (p)
description: En 2024 se ha realizado el mantenimiento correctivo de más de 13 mil luminarias y el mantenimiento
  preventivo de 897 luminarias en el Municipio de La Paz.
resource: /nodes/mantenimiento-de-luminarias-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/mantenimiento-de-luminarias-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de MANTENIMIENTO DE LUMINARIAS SEGUN MACRODISTRITO, 2010-2024
    (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=162)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F162.csv
  title: Espejo histórico en Kaggle (datasets/162.csv)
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
    path: /nodes/mantenimiento-de-luminarias-segun-macrodistrito/datapackage.yaml
    sha256: fb4c9021f4b3a017e7cf059ade963e5db73fccfd8d419268a58b0ae6c11397af
  distributions:
  - path: /nodes/mantenimiento-de-luminarias-segun-macrodistrito/data.csv
    sha256: f46409aea608e1205345d65c112c8ff4a34806ec920035d3a5bf2b4c67c43181
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/162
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

# MANTENIMIENTO DE LUMINARIAS SEGUN MACRODISTRITO, 2010-2024 (p)

En 2024 se ha realizado el mantenimiento correctivo de más de 13 mil luminarias y el mantenimiento preventivo de 897 luminarias en el Municipio de La Paz.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Seguridad Ciudadana y Alumbrado Público
- **Entidad custodia / fuente:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=162` (última actualización SIT: `2025-07-23T20:52:36.952Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=199` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/mantenimiento-de-luminarias-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/mantenimiento-de-luminarias-segun-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/mantenimiento-de-luminarias-segun-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=162`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/162.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
