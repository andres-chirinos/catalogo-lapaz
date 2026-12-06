---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN GRADERÍAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN GRADERÍAS, 2010
  - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c303-inversion-programada-y-ejecutada-en-graderias/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c303-inversion-programada-y-ejecutada-en-graderias/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN GRADERÍAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=303&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=303
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c303-inversion-programada-y-ejecutada-en-graderias/datapackage.yaml
    sha256: b6be91725167d20c65ef5a51db153def99623df6a63736c806f3094eb4906b9f
  distributions:
  - path: /nodes/c303-inversion-programada-y-ejecutada-en-graderias/data.csv
    sha256: fd1d536d3eaaca49aa1a1ab841c36275a9f288ac7e0d40160bcfc8ee37703360
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN GRADERÍAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN GRADERÍAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `303` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T19:25:03.982Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c303-inversion-programada-y-ejecutada-en-graderias/datapackage.yaml) y [`data.csv`](../nodes/c303-inversion-programada-y-ejecutada-en-graderias/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c303-inversion-programada-y-ejecutada-en-graderias/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=303&o=c`, API `GET cuadro/303`).
