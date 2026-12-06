---
type: Dataset
title: RESIDUOS TRANSPORTADOS AL RELLENO SANITARIO POR PARTICULARES SEGÚN MES, 2010-2024 (p)
description: En 2024 se han transportado 491 toneladas métricas al relleno sanitario por particulares.
resource: /nodes/residuos-transportados-al-relleno-sanitario-por-particulares-segun-mes/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/residuos-transportados-al-relleno-sanitario-por-particulares-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de RESIDUOS TRANSPORTADOS AL RELLENO SANITARIO POR PARTICULARES
    SEGÚN MES, 2010-2024 (p)
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=166)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F166.csv
  title: Espejo histórico en Kaggle (datasets/166.csv)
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
    path: /nodes/residuos-transportados-al-relleno-sanitario-por-particulares-segun-mes/datapackage.yaml
    sha256: 444118bd045cd6b806ed65f84b0abbea7d9dacd3381ef9cbc2f64e63b245e672
  distributions:
  - path: /nodes/residuos-transportados-al-relleno-sanitario-por-particulares-segun-mes/data.csv
    sha256: 5761fb7901ff875e0aecddd51325b9cd4c2a6dde0831e57199e7afaa3d312f07
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/166
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/residuos-solidos.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# RESIDUOS TRANSPORTADOS AL RELLENO SANITARIO POR PARTICULARES SEGÚN MES, 2010-2024 (p)

En 2024 se han transportado 491 toneladas métricas al relleno sanitario por particulares.[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Residuos Sólidos y Servicios Municipales
- **Entidad custodia / fuente:** Sistema de Regulación y Supervisión Municipal
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=166` (última actualización SIT: `2025-07-23T20:07:13.392Z`).[^sit-datos-abiertos]
- **Cuadro equivalente en `#/datos-estadisticos`:** `cdr_id=513` (Capítulo 3).
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/residuos-transportados-al-relleno-sanitario-por-particulares-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/residuos-transportados-al-relleno-sanitario-por-particulares-segun-mes/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/residuos-transportados-al-relleno-sanitario-por-particulares-segun-mes/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=166`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/166.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
