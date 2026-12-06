---
type: Dataset
title: CAMPEONATOS Y ACTIVIDADES DEPORTIVAS AUSPICIADAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CAMPEONATOS Y ACTIVIDADES DEPORTIVOS AUSPICIADOS
  (1), 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección de
  Salud y Deportes.'
resource: /nodes/c152-campeonatos-y-actividades-deportivas-auspiciadas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c152-campeonatos-y-actividades-deportivas-auspiciadas/datapackage.yaml
  title: Contrato Frictionless Data Package de CAMPEONATOS Y ACTIVIDADES DEPORTIVAS AUSPICIADAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=152&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=152
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c152-campeonatos-y-actividades-deportivas-auspiciadas/datapackage.yaml
    sha256: f69fc690675d9c08bbf011076fa854e66af754e956dea634f2de634acae2db5b
  distributions:
  - path: /nodes/c152-campeonatos-y-actividades-deportivas-auspiciadas/data.csv
    sha256: 21fe7fdcba6edf83cfb3d31f7cc6bab323f7cecfe69a809e038a543d93870cf1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CAMPEONATOS Y ACTIVIDADES DEPORTIVAS AUSPICIADAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CAMPEONATOS Y ACTIVIDADES DEPORTIVOS AUSPICIADOS (1), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `152` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-05-21T16:39:43.160Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c152-campeonatos-y-actividades-deportivas-auspiciadas/datapackage.yaml) y [`data.csv`](../nodes/c152-campeonatos-y-actividades-deportivas-auspiciadas/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Durante la gestión 2020 no se realizaron actividades debido a la pandemia por COVID-19
- (1) En la gestión 2017 la Dirección de Deportes apoyo a los campeonatos de las diferentes Asociaciones Deportivas, de ADELPAZ y otros

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c152-campeonatos-y-actividades-deportivas-auspiciadas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=152&o=c`, API `GET cuadro/152`).
