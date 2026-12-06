---
type: Dataset
title: PRESENTACIÓN DE ACCIONES ANTE EL TRIBUNAL CONSTITUCIONAL SEGÚN ESTADO DE SITUACIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRESENTACIÓN DE ACCIONES ANTE EL TRIBUNAL CONSTITUCIONAL
  SEGÚN ESTADO DE SITUACIÓN, 2010 - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección
  General de Asuntos Jurídicos.'
resource: /nodes/c10-presentacion-de-acciones-ante-el-tribunal-constitucional-segun-estado-d/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c10-presentacion-de-acciones-ante-el-tribunal-constitucional-segun-estado-d/datapackage.yaml
  title: Contrato Frictionless Data Package de PRESENTACIÓN DE ACCIONES ANTE EL TRIBUNAL CONSTITUCIONAL
    SEGÚN ESTADO DE SITUACIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=10&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=10
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c10-presentacion-de-acciones-ante-el-tribunal-constitucional-segun-estado-d/datapackage.yaml
    sha256: 3cd2520d4aad51f20f1f0a81555130891dd246b5d50f524584749cda58b68aa8
  distributions:
  - path: /nodes/c10-presentacion-de-acciones-ante-el-tribunal-constitucional-segun-estado-d/data.csv
    sha256: 4cf78128cb405a35560f54653eec827aab76a6dd7156c122314a52e0e4115dbe
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PRESENTACIÓN DE ACCIONES ANTE EL TRIBUNAL CONSTITUCIONAL SEGÚN ESTADO DE SITUACIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRESENTACIÓN DE ACCIONES ANTE EL TRIBUNAL CONSTITUCIONAL SEGÚN ESTADO DE SITUACIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `10` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-24T20:13:32.964Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c10-presentacion-de-acciones-ante-el-tribunal-constitucional-segun-estado-d/datapackage.yaml) y [`data.csv`](../nodes/c10-presentacion-de-acciones-ante-el-tribunal-constitucional-segun-estado-d/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c10-presentacion-de-acciones-ante-el-tribunal-constitucional-segun-estado-d/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=10&o=c`, API `GET cuadro/10`).
