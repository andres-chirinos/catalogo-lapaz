---
type: Dataset
title: CORDONES DE ACERA CONSTRUIDOS SEGÚN GESTIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CORDONES DE ACERA CONSTRUIDOS SEGÚN GESTIÓN, 2010
  - 2021 (p) ((En metros lineales)). Fuente: Subalcaldías.'
resource: /nodes/c572-cordones-de-acera-construidos-segun-gestion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c572-cordones-de-acera-construidos-segun-gestion/datapackage.yaml
  title: Contrato Frictionless Data Package de CORDONES DE ACERA CONSTRUIDOS SEGÚN GESTIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=572&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=572
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c572-cordones-de-acera-construidos-segun-gestion/datapackage.yaml
    sha256: 6b5fd182c1080d6ab5b738626bb925cb5b2275c0b74231d3ce2d8658a548fe39
  distributions:
  - path: /nodes/c572-cordones-de-acera-construidos-segun-gestion/data.csv
    sha256: 469683ff0b425ee3ac15f2ffb2579cac555c77402ce158dfb06f6a91e118996c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CORDONES DE ACERA CONSTRUIDOS SEGÚN GESTIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CORDONES DE ACERA CONSTRUIDOS SEGÚN GESTIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `572` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Subalcaldías
- **Unidad de medida:** (En metros lineales)
- **Última actualización SIT:** `2026-11-10T15:58:04.688Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c572-cordones-de-acera-construidos-segun-gestion/datapackage.yaml) y [`data.csv`](../nodes/c572-cordones-de-acera-construidos-segun-gestion/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c572-cordones-de-acera-construidos-segun-gestion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=572&o=c`, API `GET cuadro/572`).
