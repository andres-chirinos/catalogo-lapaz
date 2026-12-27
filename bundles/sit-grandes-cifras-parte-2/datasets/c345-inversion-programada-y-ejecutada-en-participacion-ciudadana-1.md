---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN PARTICIPACIÓN CIUDADANA (1)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN PARTICIPACIÓN
  CIUDADANA (1), 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección
  de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c345-inversion-programada-y-ejecutada-en-participacion-ciudadana-1/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c345-inversion-programada-y-ejecutada-en-participacion-ciudadana-1/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN PARTICIPACIÓN CIUDADANA
    (1)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=345&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=345
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c345-inversion-programada-y-ejecutada-en-participacion-ciudadana-1/datapackage.yaml
    sha256: 7cfb998cc2a4a50f6df9142ad1bf0c8c372236b3dd3946f67b98879d0c089c56
  distributions:
  - path: /nodes/c345-inversion-programada-y-ejecutada-en-participacion-ciudadana-1/data.csv
    sha256: f749a1d95a90375fde1a32996c24787e0dd79937497f1ffdc3cc67468be2f883
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN PARTICIPACIÓN CIUDADANA (1)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN PARTICIPACIÓN CIUDADANA (1), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `345` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-13T15:54:20.120Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c345-inversion-programada-y-ejecutada-en-participacion-ciudadana-1/datapackage.yaml) y [`data.csv`](../nodes/c345-inversion-programada-y-ejecutada-en-participacion-ciudadana-1/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) A partir de la gestión 2017 se consideran las operaciones realizadas en Fortalecimiento del Organismo de Participación y Control

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c345-inversion-programada-y-ejecutada-en-participacion-ciudadana-1/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=345&o=c`, API `GET cuadro/345`).
