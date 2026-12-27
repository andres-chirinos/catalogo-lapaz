---
type: Dataset
title: PLANOS DE DIVISION Y PARTICION APROBADOS SEGUN MACRODISTRITO, 2010-2024 (p)
description: Entre 2010 a 2024 se aprobaron 750 planos de división y partición en el Municipio de La Paz,
  donde el Macrodistrito de Periférica tiene el mayor número de plano aprobados con 226 y el año con mayor
  número de aprobación de planos fue 2018 con 96 planos de partición y aprobación.
resource: /nodes/planos-de-division-y-particion-aprobados-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/planos-de-division-y-particion-aprobados-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PLANOS DE DIVISION Y PARTICION APROBADOS SEGUN MACRODISTRITO,
    2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=124)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F124.csv
  title: Espejo histórico en Kaggle (datasets/124.csv)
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
    path: /nodes/planos-de-division-y-particion-aprobados-segun-macrodistrito/datapackage.yaml
    sha256: 0b3ce7a6114dc921ac8dd5eecd595b8e52bcafbca26958caf6682e4787c28269
  distributions:
  - path: /nodes/planos-de-division-y-particion-aprobados-segun-macrodistrito/data.csv
    sha256: 5f5605964d64651f3141ededaffd9e86cab12da32b18acea7f9b55c85d8a5b24
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/124
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/catastro-edificaciones.md
  - predicate: skos:broader
    path: /concepts/macrodistrito.md
  - predicate: dct:conformsTo
    path: /classifications/macrodistritos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# PLANOS DE DIVISION Y PARTICION APROBADOS SEGUN MACRODISTRITO, 2010-2024 (p)

Entre 2010 a 2024 se aprobaron 750 planos de división y partición en el Municipio de La Paz, donde el Macrodistrito de Periférica tiene el mayor número de plano aprobados con 226 y el año con mayor número de aprobación de planos fue 2018 con 96 planos de partición y aprobación.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Planificación, Catastro y Territorio
- **Entidad custodia / fuente:** Secretaría Municipal de Planificación - Dirección de Administración y Control Territorial
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=124` (última actualización SIT: `2025-07-23T13:29:08.792Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=357` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/planos-de-division-y-particion-aprobados-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/planos-de-division-y-particion-aprobados-segun-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/planos-de-division-y-particion-aprobados-segun-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=124`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/124.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
