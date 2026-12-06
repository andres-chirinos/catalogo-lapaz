---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN ASFALTOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN ASFALTOS, 2010
  - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c301-inversion-programada-y-ejecutada-en-asfaltos/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c301-inversion-programada-y-ejecutada-en-asfaltos/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN ASFALTOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=301&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=301
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c301-inversion-programada-y-ejecutada-en-asfaltos/datapackage.yaml
    sha256: 95e23f0fa72e83b5249594696d88744792b62a8ca7a26e8e7d1bdd00a496946d
  distributions:
  - path: /nodes/c301-inversion-programada-y-ejecutada-en-asfaltos/data.csv
    sha256: ca6c0f8290bfaf6d29180c8052ed7a42b8a27cd9157bdeb9cc552a39aaa6ab62
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN ASFALTOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN ASFALTOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `301` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T19:22:39.638Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c301-inversion-programada-y-ejecutada-en-asfaltos/datapackage.yaml) y [`data.csv`](../nodes/c301-inversion-programada-y-ejecutada-en-asfaltos/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c301-inversion-programada-y-ejecutada-en-asfaltos/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=301&o=c`, API `GET cuadro/301`).
