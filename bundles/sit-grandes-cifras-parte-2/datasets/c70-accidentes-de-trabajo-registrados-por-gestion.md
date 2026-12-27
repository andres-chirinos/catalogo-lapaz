---
type: Dataset
title: ACCIDENTES DE TRABAJO REGISTRADOS POR GESTIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACCIDENTES DE TRABAJO REGISTRADOS POR GESTIÓN, 2010
  - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Administración y Finanzas - Dirección de Gestión
  de Recursos Humanos.'
resource: /nodes/c70-accidentes-de-trabajo-registrados-por-gestion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c70-accidentes-de-trabajo-registrados-por-gestion/datapackage.yaml
  title: Contrato Frictionless Data Package de ACCIDENTES DE TRABAJO REGISTRADOS POR GESTIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=70&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=70
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c70-accidentes-de-trabajo-registrados-por-gestion/datapackage.yaml
    sha256: b4b31c9a5b3a2d1f135b6ce373582c29fdc51f320c83757f88b2d4be088950c9
  distributions:
  - path: /nodes/c70-accidentes-de-trabajo-registrados-por-gestion/data.csv
    sha256: a723eb18043d4462a7a318adcf0b053d593eb413d9215e91aa5c234929c73e6f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ACCIDENTES DE TRABAJO REGISTRADOS POR GESTIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACCIDENTES DE TRABAJO REGISTRADOS POR GESTIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `70` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y Finanzas - Dirección de Gestión de Recursos Humanos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-21T23:31:38.685Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c70-accidentes-de-trabajo-registrados-por-gestion/datapackage.yaml) y [`data.csv`](../nodes/c70-accidentes-de-trabajo-registrados-por-gestion/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c70-accidentes-de-trabajo-registrados-por-gestion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=70&o=c`, API `GET cuadro/70`).
