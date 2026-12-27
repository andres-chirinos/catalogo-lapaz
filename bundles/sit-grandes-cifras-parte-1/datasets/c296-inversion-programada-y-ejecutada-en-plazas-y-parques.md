---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN PLAZAS Y PARQUES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN PLAZAS Y PARQUES,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c296-inversion-programada-y-ejecutada-en-plazas-y-parques/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c296-inversion-programada-y-ejecutada-en-plazas-y-parques/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN PLAZAS Y PARQUES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=296&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=296
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c296-inversion-programada-y-ejecutada-en-plazas-y-parques/datapackage.yaml
    sha256: 4b71f7c7a0573d1208f30ccb540b690f780a8c6d1961d7c4ff78aee0d774b049
  distributions:
  - path: /nodes/c296-inversion-programada-y-ejecutada-en-plazas-y-parques/data.csv
    sha256: 5b79914f0e7f62931cdbaa1ffcd3850fd1226a914599b437db60d59a5905361e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN PLAZAS Y PARQUES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN PLAZAS Y PARQUES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `296` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T15:09:39.592Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c296-inversion-programada-y-ejecutada-en-plazas-y-parques/datapackage.yaml) y [`data.csv`](../nodes/c296-inversion-programada-y-ejecutada-en-plazas-y-parques/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c296-inversion-programada-y-ejecutada-en-plazas-y-parques/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=296&o=c`, API `GET cuadro/296`).
