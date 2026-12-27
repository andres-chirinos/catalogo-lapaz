---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN REFACCIÓN Y MANTENIMIENTO DE HOSPITALES Y CENTROS DE SALUD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN REFACCIÓN Y MANTENIMIENTO
  DE HOSPITALES Y CENTROS DE SALUD, 2010 - 2022 (p) ((En bolivianos y porcentaje)). Fuente: Secretaría
  Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea
  Base Histórica de Inversión Municipal.'
resource: /nodes/c324-inversion-programada-y-ejecutada-en-refaccion-y-mantenimiento-de-hospi/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c324-inversion-programada-y-ejecutada-en-refaccion-y-mantenimiento-de-hospi/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN REFACCIÓN Y MANTENIMIENTO
    DE HOSPITALES Y CENTROS DE SALUD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=324&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=324
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c324-inversion-programada-y-ejecutada-en-refaccion-y-mantenimiento-de-hospi/datapackage.yaml
    sha256: 7ca49d7e2cdab36f324e84829871719557805c72fab2a76ef1d7b5aaea5c55b5
  distributions:
  - path: /nodes/c324-inversion-programada-y-ejecutada-en-refaccion-y-mantenimiento-de-hospi/data.csv
    sha256: 3d4969f252dfff8ed95081c387bc4ec77b9034533911ccabbc123d10a8d962ef
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN REFACCIÓN Y MANTENIMIENTO DE HOSPITALES Y CENTROS DE SALUD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN REFACCIÓN Y MANTENIMIENTO DE HOSPITALES Y CENTROS DE SALUD, 2010 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `324` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos y porcentaje)
- **Última actualización SIT:** `2026-11-12T22:22:54.550Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c324-inversion-programada-y-ejecutada-en-refaccion-y-mantenimiento-de-hospi/datapackage.yaml) y [`data.csv`](../nodes/c324-inversion-programada-y-ejecutada-en-refaccion-y-mantenimiento-de-hospi/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c324-inversion-programada-y-ejecutada-en-refaccion-y-mantenimiento-de-hospi/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=324&o=c`, API `GET cuadro/324`).
