---
type: Dataset
title: FOROP PROCESADOS Y APROBADOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: FOROP PROCESADOS Y APROBADOS, 2010 - 2021 (p) ((En
  número)). Fuente: Secretaría Municipal de Planificación - Dirección de Planificación Estratégica y Operaciones.'
resource: /nodes/c347-forop-procesados-y-aprobados/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c347-forop-procesados-y-aprobados/datapackage.yaml
  title: Contrato Frictionless Data Package de FOROP PROCESADOS Y APROBADOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=347&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=347
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c347-forop-procesados-y-aprobados/datapackage.yaml
    sha256: 17dc838cd0aafcf4858189f78227c8a463a49dd670e7ff8311fe8cb3e6d98669
  distributions:
  - path: /nodes/c347-forop-procesados-y-aprobados/data.csv
    sha256: 33cabba37ec3e24b5d400181f20c6eae434ab242a4772f737bdf39eb714fc4b3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# FOROP PROCESADOS Y APROBADOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: FOROP PROCESADOS Y APROBADOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `347` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Planificación Estratégica y Operaciones
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-25T15:13:10.654Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c347-forop-procesados-y-aprobados/datapackage.yaml) y [`data.csv`](../nodes/c347-forop-procesados-y-aprobados/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El dato 2021 es considerado hasta el 17 de Diciembre
- Nota 2: La gestión 2022 se emitió la RE N° 904/2022 que posibilita realizar movimientos intercategorías programáticas, optimizando los procesos de modificaciones presupuestarias sin tener que esperar a un proceso de reformulación.
- FOROP: Formulario de Reprogramación de Operaciones y/o Presupuesto

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c347-forop-procesados-y-aprobados/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=347&o=c`, API `GET cuadro/347`).
