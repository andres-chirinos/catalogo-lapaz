---
type: Dataset
title: LISTADO DE PLAZAS Y PARQUES CON ÁREAS VERDES INTERVENIDAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE PLAZAS Y PARQUES CON ÁREAS VERDES INTERVENIDAS,
  2010 - 2022 (p). Fuente: Empresa Municipal de Áreas Verdes, Parques y Forestación.'
resource: /nodes/c561-listado-de-plazas-y-parques-con-areas-verdes-intervenidas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c561-listado-de-plazas-y-parques-con-areas-verdes-intervenidas/datapackage.yaml
  title: Contrato Frictionless Data Package de LISTADO DE PLAZAS Y PARQUES CON ÁREAS VERDES INTERVENIDAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=561&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=561
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c561-listado-de-plazas-y-parques-con-areas-verdes-intervenidas/datapackage.yaml
    sha256: 9771f1fad5437831e8909b0f5259e7e6e07d93d7f1ee89294cfe01f5cbf46718
  distributions:
  - path: /nodes/c561-listado-de-plazas-y-parques-con-areas-verdes-intervenidas/data.csv
    sha256: 5b487b29adf447113e43a5139b3bacc3628847454be6fd74f06d87af1b2d3fb3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2022-12-31'
---

# LISTADO DE PLAZAS Y PARQUES CON ÁREAS VERDES INTERVENIDAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE PLAZAS Y PARQUES CON ÁREAS VERDES INTERVENIDAS, 2010 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `561` (Capítulo 4: Anexos)
- **Fuente institucional:** Empresa Municipal de Áreas Verdes, Parques y Forestación
- **Unidad de medida:** No especificada
- **Última actualización SIT:** `2026-12-03T16:54:47.446Z`
- **Registros extraídos:** 7378 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c561-listado-de-plazas-y-parques-con-areas-verdes-intervenidas/datapackage.yaml) y [`data.csv`](../nodes/c561-listado-de-plazas-y-parques-con-areas-verdes-intervenidas/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- PUC: Parque Urbano Central
- Km: Kilómetro
- m2: Metro Cuadrado

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c561-listado-de-plazas-y-parques-con-areas-verdes-intervenidas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=561&o=c`, API `GET cuadro/561`).
