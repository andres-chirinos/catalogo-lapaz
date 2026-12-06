---
type: Dataset
title: ESTADO DE LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES SEGÚN MACRODISTRITO, 2010-2024 (p)
description: En 2024 de las 104 Estaciones Integrales y Módulos Policiales del Municipio de La Paz, 53
  se encuentran en funcionamiento y 50 se encuentran en construcción o mantenimiento.
resource: /nodes/estado-de-las-estaciones-integrales-y-modulos-policiales-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/estado-de-las-estaciones-integrales-y-modulos-policiales-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTADO DE LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES
    SEGÚN MACRODISTRITO, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=146)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F146.csv
  title: Espejo histórico en Kaggle (datasets/146.csv)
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
    path: /nodes/estado-de-las-estaciones-integrales-y-modulos-policiales-segun-macrodistrito/datapackage.yaml
    sha256: 4893f6ceafedcaa13d78ce2572e8e3593820379b93be80b6193a73be8c42f2ef
  distributions:
  - path: /nodes/estado-de-las-estaciones-integrales-y-modulos-policiales-segun-macrodistrito/data.csv
    sha256: 8f54243ed763deb68f80eea9bc7cf1676c7241c3db8a867af59b59f5354d6dd9
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/146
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

# ESTADO DE LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES SEGÚN MACRODISTRITO, 2010-2024 (p)

En 2024 de las 104 Estaciones Integrales y Módulos Policiales del Municipio de La Paz, 53 se encuentran en funcionamiento y 50 se encuentran en construcción o mantenimiento.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Seguridad Ciudadana y Alumbrado Público
- **Entidad custodia / fuente:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=146` (última actualización SIT: `2025-07-23T21:02:55.592Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=458` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/estado-de-las-estaciones-integrales-y-modulos-policiales-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/estado-de-las-estaciones-integrales-y-modulos-policiales-segun-macrodistrito/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/estado-de-las-estaciones-integrales-y-modulos-policiales-segun-macrodistrito/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=146`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/146.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
