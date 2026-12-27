---
type: Dataset
title: GRADERÍAS CONSTRUIDAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GRADERÍAS CONSTRUIDAS, 2010 - 2021 (p) ((En metros
  lineales)). Fuente: Subalcaldías.'
resource: /nodes/c570-graderias-construidas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c570-graderias-construidas/datapackage.yaml
  title: Contrato Frictionless Data Package de GRADERÍAS CONSTRUIDAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=570&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=570
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c570-graderias-construidas/datapackage.yaml
    sha256: 578532277a5c7a9b50d9a05c50991777e90aa876ab83dc423910b0ff5a74a7e7
  distributions:
  - path: /nodes/c570-graderias-construidas/data.csv
    sha256: b4748442a4d337976fb5dbf40c532f3bae6c1117a01db03af4ed43f384e646ed
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# GRADERÍAS CONSTRUIDAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GRADERÍAS CONSTRUIDAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `570` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Subalcaldías
- **Unidad de medida:** (En metros lineales)
- **Última actualización SIT:** `2026-11-10T16:05:11.931Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c570-graderias-construidas/datapackage.yaml) y [`data.csv`](../nodes/c570-graderias-construidas/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c570-graderias-construidas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=570&o=c`, API `GET cuadro/570`).
