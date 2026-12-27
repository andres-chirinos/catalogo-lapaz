---
type: Dataset
title: PUNTOS NUEVOS HABILITADOS PARA LUMINARIAS (1) SEGÚN MACRODISTRITO, 2010-2024 (p)
description: En 2024 se han habilitado 532 nuevos puntos para luminarias, de los cuales 122 se encuentran
  en el Macrodistrito Cotahuma, 98 en Sur y 96 en San Antonio
resource: /nodes/puntos-nuevos-habilitados-para-luminarias-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/puntos-nuevos-habilitados-para-luminarias-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PUNTOS NUEVOS HABILITADOS PARA LUMINARIAS (1) SEGÚN MACRODISTRITO,
    2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=181)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F181.csv
  title: Espejo histórico en Kaggle (datasets/181.csv)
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
    path: /nodes/puntos-nuevos-habilitados-para-luminarias-segun-macrodistrito/datapackage.yaml
    sha256: f777df1b7577c2cf08357f7c58b45bdf95b89ee735b2e835a0e48bf7f912d3f0
  distributions:
  - path: /nodes/puntos-nuevos-habilitados-para-luminarias-segun-macrodistrito/data.csv
    sha256: 75382359f8ec168086e0ab45eca8149623b8226d8e614269dea86eae19d6ff6f
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/181
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: skos:broader
    path: /concepts/seguridad-alumbrado.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# PUNTOS NUEVOS HABILITADOS PARA LUMINARIAS (1) SEGÚN MACRODISTRITO, 2010-2024 (p)

En 2024 se han habilitado 532 nuevos puntos para luminarias, de los cuales 122 se encuentran en el Macrodistrito Cotahuma, 98 en Sur y 96 en San Antonio[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Seguridad Ciudadana y Alumbrado Público
- **Entidad custodia / fuente:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=181` (última actualización SIT: `2025-07-23T20:55:56.956Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=201` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/puntos-nuevos-habilitados-para-luminarias-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/puntos-nuevos-habilitados-para-luminarias-segun-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/puntos-nuevos-habilitados-para-luminarias-segun-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=181`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/181.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
