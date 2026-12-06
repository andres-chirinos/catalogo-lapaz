---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN GESTIÓN TERRITORIAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN GESTIÓN TERRITORIAL,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c360-inversion-programada-y-ejecutada-en-gestion-territorial/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c360-inversion-programada-y-ejecutada-en-gestion-territorial/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN GESTIÓN TERRITORIAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=360&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=360
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c360-inversion-programada-y-ejecutada-en-gestion-territorial/datapackage.yaml
    sha256: 856d5cd18ec6a5467a93714fef172c23a10f65471c4f0fe2ff19d195c75e3693
  distributions:
  - path: /nodes/c360-inversion-programada-y-ejecutada-en-gestion-territorial/data.csv
    sha256: 7feccbda429256adaa2bc4b82fc6eeec7f8868abc7f765796cc4ddf3777eca18
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN GESTIÓN TERRITORIAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN GESTIÓN TERRITORIAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `360` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T19:34:23.648Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c360-inversion-programada-y-ejecutada-en-gestion-territorial/datapackage.yaml) y [`data.csv`](../nodes/c360-inversion-programada-y-ejecutada-en-gestion-territorial/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Se considera la inversión realizada en el Área Línea Base: Ordenamiento Territorial

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c360-inversion-programada-y-ejecutada-en-gestion-territorial/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=360&o=c`, API `GET cuadro/360`).
