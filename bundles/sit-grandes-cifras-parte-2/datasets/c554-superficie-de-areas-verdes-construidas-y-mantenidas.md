---
type: Dataset
title: SUPERFICIE DE ÁREAS VERDES CONSTRUIDAS Y MANTENIDAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SUPERFICIE DE ÁREAS VERDES CONSTRUIDAS Y MANTENIDAS,
  2010 - 2021 (p) ((En metros cuadrados)). Fuente: Empresa Municipal de Áreas Verdes, Parques y Forestación.'
resource: /nodes/c554-superficie-de-areas-verdes-construidas-y-mantenidas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c554-superficie-de-areas-verdes-construidas-y-mantenidas/datapackage.yaml
  title: Contrato Frictionless Data Package de SUPERFICIE DE ÁREAS VERDES CONSTRUIDAS Y MANTENIDAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=554&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=554
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c554-superficie-de-areas-verdes-construidas-y-mantenidas/datapackage.yaml
    sha256: 2f03faa7fa7ed87a117a6d1c7c0a2bbaf766ceb46f7006fdb7a80613ead6b11c
  distributions:
  - path: /nodes/c554-superficie-de-areas-verdes-construidas-y-mantenidas/data.csv
    sha256: acad2b97237e32c38b0d4a2346d5cabd9cfa867e7fa2b1551519c23d5013c278
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# SUPERFICIE DE ÁREAS VERDES CONSTRUIDAS Y MANTENIDAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SUPERFICIE DE ÁREAS VERDES CONSTRUIDAS Y MANTENIDAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `554` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Municipal de Áreas Verdes, Parques y Forestación
- **Unidad de medida:** (En metros cuadrados)
- **Última actualización SIT:** `2026-09-21T20:46:50.158Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c554-superficie-de-areas-verdes-construidas-y-mantenidas/datapackage.yaml) y [`data.csv`](../nodes/c554-superficie-de-areas-verdes-construidas-y-mantenidas/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Los datos del rubro de áreas verdes mantenidas, representa una estimación de la cantidad de m2 acumulada, bajo el criterio definido por EMAVERDE de que las intervenciones de mantenimiento se ejecutan inmediatamente y son entregadas
- (2) Superficie cuantificada entre áreas remodeladas y construidas
- (3) En la gestión 2022, se ha construido 122 m2 de área verde debido a que la ejecución ha sido mayor para proyectos de infraestructura

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c554-superficie-de-areas-verdes-construidas-y-mantenidas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=554&o=c`, API `GET cuadro/554`).
