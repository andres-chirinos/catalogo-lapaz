---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA POR EL SEMA 165 (1)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA POR EL SEMA 165
  (1), 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección
  de Salud y Deportes.'
resource: /nodes/c174-inversion-programada-y-ejecutada-por-el-sema-165-1/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c174-inversion-programada-y-ejecutada-por-el-sema-165-1/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA POR EL SEMA 165 (1)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=174&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=174
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c174-inversion-programada-y-ejecutada-por-el-sema-165-1/datapackage.yaml
    sha256: f2ec2aed1c770fd04099b94fe374fa5c903abad036eb0151067cd88ac0f55710
  distributions:
  - path: /nodes/c174-inversion-programada-y-ejecutada-por-el-sema-165-1/data.csv
    sha256: 1cedcb49b003bcb71561ae41b7cc91e2292900b5789ec05171b194e9b5b4a9c1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA POR EL SEMA 165 (1)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA POR EL SEMA 165 (1), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `174` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-05-26T15:21:36.523Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c174-inversion-programada-y-ejecutada-por-el-sema-165-1/datapackage.yaml) y [`data.csv`](../nodes/c174-inversion-programada-y-ejecutada-por-el-sema-165-1/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) A partir de la gestión 2010 se usa el acrónimo SEMA 165 en sustitución de RED 118, por la resolución emitida por la Superintendencia de Telecomunicaciones Nº 2008/2339
- SEMA: Servicio Municipal de Ambulancias

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c174-inversion-programada-y-ejecutada-por-el-sema-165-1/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=174&o=c`, API `GET cuadro/174`).
