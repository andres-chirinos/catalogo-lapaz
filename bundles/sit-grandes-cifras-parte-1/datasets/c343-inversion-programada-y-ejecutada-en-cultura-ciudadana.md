---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN CULTURA CIUDADANA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN CULTURA CIUDADANA,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Línea Base de Inversión Histórica.'
resource: /nodes/c343-inversion-programada-y-ejecutada-en-cultura-ciudadana/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c343-inversion-programada-y-ejecutada-en-cultura-ciudadana/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN CULTURA CIUDADANA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=343&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=343
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c343-inversion-programada-y-ejecutada-en-cultura-ciudadana/datapackage.yaml
    sha256: 1662d0daa0f846f32e933168419e22d83ed069bdd86f5011b1440a40567e85d9
  distributions:
  - path: /nodes/c343-inversion-programada-y-ejecutada-en-cultura-ciudadana/data.csv
    sha256: be79f2fc170912beac481f5520d105d9ae5e760e15926e3713c5ebb85c6596cf
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN CULTURA CIUDADANA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN CULTURA CIUDADANA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `343` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base de Inversión Histórica
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T23:37:49.222Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c343-inversion-programada-y-ejecutada-en-cultura-ciudadana/datapackage.yaml) y [`data.csv`](../nodes/c343-inversion-programada-y-ejecutada-en-cultura-ciudadana/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c343-inversion-programada-y-ejecutada-en-cultura-ciudadana/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=343&o=c`, API `GET cuadro/343`).
