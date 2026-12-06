---
type: Dataset
title: INVERSIÓN EJECUTADA CON ACCIONES DE MANTENIMIENTO Y/O MEJORAMIENTO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EJECUTADA EN MEJORAMIENTO INTEGRAL DE BARRIOS,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Infraestructura Pública - Dirección
  de Mantenimiento.'
resource: /nodes/c203-inversion-ejecutada-con-acciones-de-mantenimiento-y-o-mejoramiento/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c203-inversion-ejecutada-con-acciones-de-mantenimiento-y-o-mejoramiento/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN EJECUTADA CON ACCIONES DE MANTENIMIENTO Y/O MEJORAMIENTO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=203&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=203
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c203-inversion-ejecutada-con-acciones-de-mantenimiento-y-o-mejoramiento/datapackage.yaml
    sha256: 8a4ffea79728e74b5004c3ddf9dc6c7806f1430fabec160479d91e75631eb801
  distributions:
  - path: /nodes/c203-inversion-ejecutada-con-acciones-de-mantenimiento-y-o-mejoramiento/data.csv
    sha256: 12bda7bafba93c830f233155ebd0bc59c3f918cf5d5e490d5f5dcf5a33b5413d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN EJECUTADA CON ACCIONES DE MANTENIMIENTO Y/O MEJORAMIENTO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EJECUTADA EN MEJORAMIENTO INTEGRAL DE BARRIOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `203` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-09T20:01:51.537Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c203-inversion-ejecutada-con-acciones-de-mantenimiento-y-o-mejoramiento/datapackage.yaml) y [`data.csv`](../nodes/c203-inversion-ejecutada-con-acciones-de-mantenimiento-y-o-mejoramiento/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Durante la gestión 2020 no se realizaron intervenciones en el marco del Plan Integral de Barrios debido a la pandemia por COVID-19

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c203-inversion-ejecutada-con-acciones-de-mantenimiento-y-o-mejoramiento/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=203&o=c`, API `GET cuadro/203`).
