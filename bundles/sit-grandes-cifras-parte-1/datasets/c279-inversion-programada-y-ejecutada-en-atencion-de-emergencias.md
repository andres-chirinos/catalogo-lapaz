---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN ATENCIÓN DE EMERGENCIAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN ATENCIÓN DE EMERGENCIAS,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales.'
resource: /nodes/c279-inversion-programada-y-ejecutada-en-atencion-de-emergencias/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c279-inversion-programada-y-ejecutada-en-atencion-de-emergencias/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN ATENCIÓN DE EMERGENCIAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=279&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=279
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c279-inversion-programada-y-ejecutada-en-atencion-de-emergencias/datapackage.yaml
    sha256: d177ca6dfb047c0a26b0045db7661ede4230eecc24d86a059d627956203279c8
  distributions:
  - path: /nodes/c279-inversion-programada-y-ejecutada-en-atencion-de-emergencias/data.csv
    sha256: 91e5ed0b73e27c0307ee17b87159ac0510c9ea05fd4743b1d5e5f4e28e560cd2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN ATENCIÓN DE EMERGENCIAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN ATENCIÓN DE EMERGENCIAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `279` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-11T23:46:10.215Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c279-inversion-programada-y-ejecutada-en-atencion-de-emergencias/datapackage.yaml) y [`data.csv`](../nodes/c279-inversion-programada-y-ejecutada-en-atencion-de-emergencias/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: A partir del 2021 la inversión programada y ejecutada se calcula con base en los programas de la Línea Base Histórica de Inversión Municipal

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c279-inversion-programada-y-ejecutada-en-atencion-de-emergencias/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=279&o=c`, API `GET cuadro/279`).
