---
type: Dataset
title: CASOS DE EMERGENCIA REPORTADOS RED 114 (1) SEGÚN TIPOLOGÍA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS DE EMERGENCIA REPORTADOS RED - 114 SEGÚN TIPOLOGÍA,
  2010 - 2021 (p) ((En número de casos)). Fuente: Secretaría Municipal de Infraestructura Pública - Dirección
  de Mantenimiento.'
resource: /nodes/c195-casos-de-emergencia-reportados-red-114-1-segun-tipologia/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c195-casos-de-emergencia-reportados-red-114-1-segun-tipologia/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS DE EMERGENCIA REPORTADOS RED 114 (1) SEGÚN TIPOLOGÍA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=195&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=195
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c195-casos-de-emergencia-reportados-red-114-1-segun-tipologia/datapackage.yaml
    sha256: bbd6a40bb3e35ef8046a559cd8c38b3f26e0908e6390b6286a9fddbe386711b7
  distributions:
  - path: /nodes/c195-casos-de-emergencia-reportados-red-114-1-segun-tipologia/data.csv
    sha256: 400eb8ae36093f8af958546175838c947ae6385ce7f0632a7e89a3b08d61e9da
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CASOS DE EMERGENCIA REPORTADOS RED 114 (1) SEGÚN TIPOLOGÍA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS DE EMERGENCIA REPORTADOS RED - 114 SEGÚN TIPOLOGÍA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `195` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (En número de casos)
- **Última actualización SIT:** `2026-10-29T19:07:46.166Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c195-casos-de-emergencia-reportados-red-114-1-segun-tipologia/datapackage.yaml) y [`data.csv`](../nodes/c195-casos-de-emergencia-reportados-red-114-1-segun-tipologia/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Las cantidades de casos reportados corresponden a las demandas efectuadas por la población mediante la línea gratuita 114 y que son registradas en el Módulo de Registro y Seguimiento de Casos Reportados a la Red 114 del Sistema de Información Geográfico del Servicio de Semaforización y Alumbrado Público

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c195-casos-de-emergencia-reportados-red-114-1-segun-tipologia/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=195&o=c`, API `GET cuadro/195`).
