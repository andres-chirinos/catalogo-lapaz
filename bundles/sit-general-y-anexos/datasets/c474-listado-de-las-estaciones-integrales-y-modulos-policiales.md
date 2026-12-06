---
type: Dataset
title: LISTADO DE LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES,
  2021 (p) ((Estaciones integrales y módulos policiales)). Fuente: Secretaría Municipal de Movilidad y
  Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional.'
resource: /nodes/c474-listado-de-las-estaciones-integrales-y-modulos-policiales/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c474-listado-de-las-estaciones-integrales-y-modulos-policiales/datapackage.yaml
  title: Contrato Frictionless Data Package de LISTADO DE LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=474&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=474
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c474-listado-de-las-estaciones-integrales-y-modulos-policiales/datapackage.yaml
    sha256: 15dc9af774334ae9abadfe422474caed592c77b402f831cccc9430382246f516
  distributions:
  - path: /nodes/c474-listado-de-las-estaciones-integrales-y-modulos-policiales/data.csv
    sha256: 92b19f961dd643eda8389f8c1e2263c4fd7e8a2363aa4000cf12fd8a8c98dd77
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# LISTADO DE LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `474` (Capítulo 4: Anexos)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional
- **Unidad de medida:** (Estaciones integrales y módulos policiales)
- **Última actualización SIT:** `2026-09-30T15:52:03.397Z`
- **Registros extraídos:** 515 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c474-listado-de-las-estaciones-integrales-y-modulos-policiales/datapackage.yaml) y [`data.csv`](../nodes/c474-listado-de-las-estaciones-integrales-y-modulos-policiales/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Para 2024 y 2025 el cuadro contiene información únicamente de las las Estaciones Integrales y Módulos Policiales en funcionamiento

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c474-listado-de-las-estaciones-integrales-y-modulos-policiales/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=474&o=c`, API `GET cuadro/474`).
