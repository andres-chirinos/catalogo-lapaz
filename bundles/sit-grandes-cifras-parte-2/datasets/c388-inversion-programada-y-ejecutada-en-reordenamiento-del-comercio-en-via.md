---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN REORDENAMIENTO DEL COMERCIO EN VÍAS PÚBLICAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN REORDENAMIENTO
  DEL COMERCIO EN VÍAS PÚBLICAS, 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Desarrollo
  Económico - Dirección de Actividades Económicas y Mercados.'
resource: /nodes/c388-inversion-programada-y-ejecutada-en-reordenamiento-del-comercio-en-via/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c388-inversion-programada-y-ejecutada-en-reordenamiento-del-comercio-en-via/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN REORDENAMIENTO DEL
    COMERCIO EN VÍAS PÚBLICAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=388&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=388
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c388-inversion-programada-y-ejecutada-en-reordenamiento-del-comercio-en-via/datapackage.yaml
    sha256: 3091e85410e2ea99053a3677aa400b7421b73babe1f965286e2f635b245b232d
  distributions:
  - path: /nodes/c388-inversion-programada-y-ejecutada-en-reordenamiento-del-comercio-en-via/data.csv
    sha256: 16d27b874b074ca9869b2dd64085d72889b6c0d7678233dd4efff32e2dd18248
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN REORDENAMIENTO DEL COMERCIO EN VÍAS PÚBLICAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN REORDENAMIENTO DEL COMERCIO EN VÍAS PÚBLICAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `388` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Económico - Dirección de Actividades Económicas y Mercados
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-11T16:20:33.493Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c388-inversion-programada-y-ejecutada-en-reordenamiento-del-comercio-en-via/datapackage.yaml) y [`data.csv`](../nodes/c388-inversion-programada-y-ejecutada-en-reordenamiento-del-comercio-en-via/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- s/d: Sin dato

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c388-inversion-programada-y-ejecutada-en-reordenamiento-del-comercio-en-via/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=388&o=c`, API `GET cuadro/388`).
