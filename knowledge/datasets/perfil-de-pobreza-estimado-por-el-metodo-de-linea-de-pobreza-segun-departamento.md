---
type: Dataset
title: PERFIL DE POBREZA ESTIMADO POR EL MÉTODO DE LÍNEA DE POBREZA SEGÚN DEPARTAMENTO, 2023
description: Para 2023, el perfil de pobreza estimado por el método de pobreza por departamento y área
  geográfica muestra que el 36,4% de la población es en pobreza moderada y 11,9% en pobreza extrema
resource: /nodes/perfil-de-pobreza-estimado-por-el-metodo-de-linea-de-pobreza-segun-departamento/data.csv
tags:
- lapaz
- gamlp
- datos-abiertos
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/perfil-de-pobreza-estimado-por-el-metodo-de-linea-de-pobreza-segun-departamento/datapackage.yaml
  title: Contrato Frictionless Data Package de PERFIL DE POBREZA ESTIMADO POR EL MÉTODO DE LÍNEA DE POBREZA
    SEGÚN DEPARTAMENTO, 2023
- id: sit-datos-abiertos
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/datos-abiertos
  title: Portal Estadístico de La Paz - Datos Abiertos (dab_id=139)
- id: kaggle-mirror
  resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz?select=datasets%2F139.csv
  title: Espejo histórico en Kaggle (datasets/139.csv)
- id: directrices-gamlp
  resource: /rules/directrices-estadisticas-gamlp.md
  title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  coverage:
    temporal:
      start: '2023-01-01'
      end: '2023-12-31'
      accrual_periodicity: P1Y
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/perfil-de-pobreza-estimado-por-el-metodo-de-linea-de-pobreza-segun-departamento/datapackage.yaml
    sha256: 308570cbbe0d7e2de351420334607c1482e289dae0c8e16a02151a72bbed5609
  distributions:
  - path: /nodes/perfil-de-pobreza-estimado-por-el-metodo-de-linea-de-pobreza-segun-departamento/data.csv
    sha256: 82433076c0f14ab66ffc9d15c198a7614bce39b6e47939af2c68b3f7be3226c3
    media_type: text/csv
  - ref: https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/139
    format: csv
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:broader
    path: /concepts/demografia-pobreza.md
  - predicate: skos:related
    path: /services/sit-portal-estadistico.md
---

# PERFIL DE POBREZA ESTIMADO POR EL MÉTODO DE LÍNEA DE POBREZA SEGÚN DEPARTAMENTO, 2023

Para 2023, el perfil de pobreza estimado por el método de pobreza por departamento y área geográfica muestra que el 36,4% de la población es en pobreza moderada y 11,9% en pobreza extrema[^contrato-dp]

## Procedencia y Mantenibilidad

- **Categoría temática:** Demografía, Población y Economía
- **Entidad custodia / fuente:** Unidad de Análisis de Políticas Sociales y Económicas con base en información del Instituto Nacional de Estadística
- **Frecuencia de actualización:** Anual
- **ID vivo en SIT (`#/datos-abiertos`):** `dab_id=139` (última actualización SIT: `2025-07-23T17:58:03.273Z`).[^sit-datos-abiertos]
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/perfil-de-pobreza-estimado-por-el-metodo-de-linea-de-pobreza-segun-departamento/datapackage.yaml) y [`data.csv`](../nodes/perfil-de-pobreza-estimado-por-el-metodo-de-linea-de-pobreza-segun-departamento/data.csv). La estructura de columnas y tipos vive exclusivamente en el contrato Frictionless.

Las series marcadas con `(p)` o `(pry)` siguen las [Directrices Estadísticas del GAMLP](../rules/directrices-estadisticas-gamlp.md).[^directrices-gamlp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/perfil-de-pobreza-estimado-por-el-metodo-de-linea-de-pobreza-segun-departamento/datapackage.yaml`).
[^sit-datos-abiertos]: Portal Estadístico de La Paz (`#/datos-abiertos`, `dab_id=139`).
[^kaggle-mirror]: Espejo histórico en Kaggle (`sociest/datos-abiertos-lapaz`, `datasets/139.csv`).
[^directrices-gamlp]: Directrices Estadísticas y Convenciones Metodológicas del GAMLP.
