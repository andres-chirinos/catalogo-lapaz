---
type: Dataset
title: LISTADO DE HIDRANTES SEGÚN MACRODISTRITO Y DISTRITO
description: 'LISTADO DE HIDRANTES SEGÚN MACRODISTRITO Y DISTRITO, 2022 (p) ((Hidrantes)). Fuente: Empresa
  Pública Social de Agua y Saneamiento.'
resource: /nodes/c614-listado-de-hidrantes-segun-macrodistrito-y-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c614-listado-de-hidrantes-segun-macrodistrito-y-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de LISTADO DE HIDRANTES SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=614&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=614
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c614-listado-de-hidrantes-segun-macrodistrito-y-distrito/datapackage.yaml
    sha256: c9e5741d32102fa136669f47db63118e75e0c03d0e349a1990b87dc939260d21
  distributions:
  - path: /nodes/c614-listado-de-hidrantes-segun-macrodistrito-y-distrito/data.csv
    sha256: a41ce3058accec9ab622bc7cd0454bc07723db02c65580548ebed143fdbaec03
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2022-01-01'
      end: '2022-12-31'
---

# LISTADO DE HIDRANTES SEGÚN MACRODISTRITO Y DISTRITO

LISTADO DE HIDRANTES SEGÚN MACRODISTRITO Y DISTRITO, 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `614` (Capítulo 4: Anexos)
- **Fuente institucional:** Empresa Pública Social de Agua y Saneamiento
- **Unidad de medida:** (Hidrantes)
- **Última actualización SIT:** `2026-11-13T13:02:26.270Z`
- **Registros extraídos:** 431 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c614-listado-de-hidrantes-segun-macrodistrito-y-distrito/datapackage.yaml) y [`data.csv`](../nodes/c614-listado-de-hidrantes-segun-macrodistrito-y-distrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c614-listado-de-hidrantes-segun-macrodistrito-y-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=614&o=c`, API `GET cuadro/614`).
