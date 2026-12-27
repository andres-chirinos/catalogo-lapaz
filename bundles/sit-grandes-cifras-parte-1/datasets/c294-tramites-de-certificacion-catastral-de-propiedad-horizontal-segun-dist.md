---
type: Dataset
title: TRÁMITES DE CERTIFICACIÓN CATASTRAL DE PROPIEDAD HORIZONTAL SEGÚN DISTRITO CATASTRAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TRÁMITES DE CERTIFICACIÓN CATASTRAL DE PROPIEDAD
  HORIZONTAL SEGÚN DISTRITO CATASTRAL, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de
  Planificación - Dirección de Desarrollo y Administración Territorial.'
resource: /nodes/c294-tramites-de-certificacion-catastral-de-propiedad-horizontal-segun-dist/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c294-tramites-de-certificacion-catastral-de-propiedad-horizontal-segun-dist/datapackage.yaml
  title: Contrato Frictionless Data Package de TRÁMITES DE CERTIFICACIÓN CATASTRAL DE PROPIEDAD HORIZONTAL
    SEGÚN DISTRITO CATASTRAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=294&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=294
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c294-tramites-de-certificacion-catastral-de-propiedad-horizontal-segun-dist/datapackage.yaml
    sha256: 172ce9f0be48a872df476c2a5f3b4b1bd482f5f5ce43b9c3a70734a94956181b
  distributions:
  - path: /nodes/c294-tramites-de-certificacion-catastral-de-propiedad-horizontal-segun-dist/data.csv
    sha256: a07665ab533d64d1e8578a8447e112d786dd4a5766cf95717b536ec8d0878bbd
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# TRÁMITES DE CERTIFICACIÓN CATASTRAL DE PROPIEDAD HORIZONTAL SEGÚN DISTRITO CATASTRAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TRÁMITES DE CERTIFICACIÓN CATASTRAL DE PROPIEDAD HORIZONTAL SEGÚN DISTRITO CATASTRAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `294` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-13T21:21:27.599Z`
- **Registros extraídos:** 672 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c294-tramites-de-certificacion-catastral-de-propiedad-horizontal-segun-dist/datapackage.yaml) y [`data.csv`](../nodes/c294-tramites-de-certificacion-catastral-de-propiedad-horizontal-segun-dist/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Entre las Certificaciones Catastrales no se incluyen duplicados, cambios de nombre ni re impresiones
- Nota 2: El denominativo Distrito Catastral tiene una aplicación con fines de registro catastral

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c294-tramites-de-certificacion-catastral-de-propiedad-horizontal-segun-dist/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=294&o=c`, API `GET cuadro/294`).
