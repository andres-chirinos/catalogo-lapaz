---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN SANEAMIENTO BÁSICO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN SANEAMIENTO BÁSICO,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c276-inversion-programada-y-ejecutada-en-saneamiento-basico/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c276-inversion-programada-y-ejecutada-en-saneamiento-basico/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN SANEAMIENTO BÁSICO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=276&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=276
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c276-inversion-programada-y-ejecutada-en-saneamiento-basico/datapackage.yaml
    sha256: ac44f783c58ea401697a51786c34905bb5292fc9301d9d203fe9026bb790a4b4
  distributions:
  - path: /nodes/c276-inversion-programada-y-ejecutada-en-saneamiento-basico/data.csv
    sha256: e06c57d3aaadcabe15f5f56456d3364f4f2e42402ae08261d08795e149e8cc1e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN SANEAMIENTO BÁSICO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN SANEAMIENTO BÁSICO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `276` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-11T22:55:16.796Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c276-inversion-programada-y-ejecutada-en-saneamiento-basico/datapackage.yaml) y [`data.csv`](../nodes/c276-inversion-programada-y-ejecutada-en-saneamiento-basico/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Saneamiento básico contempla la construcción, mantenimiento y refacción de la infraestructura sanitaria (alcantarillado Pluvial)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c276-inversion-programada-y-ejecutada-en-saneamiento-basico/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=276&o=c`, API `GET cuadro/276`).
