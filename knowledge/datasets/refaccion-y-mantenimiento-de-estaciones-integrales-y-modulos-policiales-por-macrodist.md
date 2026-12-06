---
type: Dataset
title: REFACCIÓN Y MANTENIMIENTO DE ESTACIONES INTEGRALES Y MÓDULOS POLICIALES POR MACRODISTRITO, 2010-2024
  (p)
description: En 2024 se han refaccionado 50 Estaciones Integrales y Módulos Policiales a nivel municipal.
resource: /nodes/refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiales-por-macrodist/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiales-por-macrodist/datapackage.yaml
  title: Contrato Frictionless Data Package de REFACCIÓN Y MANTENIMIENTO DE ESTACIONES INTEGRALES Y MÓDULOS
    POLICIALES POR MACRODISTRITO, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=130)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F130.csv
  title: Espejo histórico en Kaggle (datasets/130.csv)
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
    path: /nodes/refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiales-por-macrodist/datapackage.yaml
    sha256: e0b421accdfa38ae2194ad019c611ea019d083edd67ff7d4a830da76830ff5ec
  distributions:
  - path: /nodes/refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiales-por-macrodist/data.csv
    sha256: 1e6fb5790eedd742f8fb1f6ef3acf5daa820d2982844a6c2f0549d1305746f11
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/130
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

# REFACCIÓN Y MANTENIMIENTO DE ESTACIONES INTEGRALES Y MÓDULOS POLICIALES POR MACRODISTRITO, 2010-2024 (p)

En 2024 se han refaccionado 50 Estaciones Integrales y Módulos Policiales a nivel municipal.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Seguridad Ciudadana y Alumbrado Público
- **Entidad custodia / fuente:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=130` (última actualización SIT: `2025-07-23T20:56:54.913Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=452` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiales-por-macrodist/datapackage.yaml) y [`data.csv`](../nodes/refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiales-por-macrodist/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/refaccion-y-mantenimiento-de-estaciones-integrales-y-modulos-policiales-por-macrodist/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=130`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/130.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
