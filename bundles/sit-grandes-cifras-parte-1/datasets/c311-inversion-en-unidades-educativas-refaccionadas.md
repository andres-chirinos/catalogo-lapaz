---
type: Dataset
title: INVERSIÓN EN UNIDADES EDUCATIVAS REFACCIONADAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EN UNIDADES EDUCATIVAS REFACCIONADAS, 2010
  - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Información,
  Investigación y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c311-inversion-en-unidades-educativas-refaccionadas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c311-inversion-en-unidades-educativas-refaccionadas/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN EN UNIDADES EDUCATIVAS REFACCIONADAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=311&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=311
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c311-inversion-en-unidades-educativas-refaccionadas/datapackage.yaml
    sha256: 86ca17ba43c1d5d818082168c28bcd3ae8fd1ccc4b94d8d9421a19145c7f95d3
  distributions:
  - path: /nodes/c311-inversion-en-unidades-educativas-refaccionadas/data.csv
    sha256: 112f5396b45379319aeea33260111e351874ea428bf32e481c0a8fbd20cc8866
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN EN UNIDADES EDUCATIVAS REFACCIONADAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EN UNIDADES EDUCATIVAS REFACCIONADAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `311` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Información, Investigación y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T19:42:36.227Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c311-inversion-en-unidades-educativas-refaccionadas/datapackage.yaml) y [`data.csv`](../nodes/c311-inversion-en-unidades-educativas-refaccionadas/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c311-inversion-en-unidades-educativas-refaccionadas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=311&o=c`, API `GET cuadro/311`).
