---
type: Dataset
title: INVERSIÓN PROGRAMADO Y EJECUTADO EN TURISMO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADO Y EJECUTADO EN TURISMO, 2010
  - 2021 (p) ((En bolivianos)). Fuente: Secretaria Municipal de Planificación - Dirección de Investigación,
  Información y Estadísticas Municipales - Base Físico Financiera.'
resource: /nodes/c332-inversion-programado-y-ejecutado-en-turismo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c332-inversion-programado-y-ejecutado-en-turismo/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADO Y EJECUTADO EN TURISMO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=332&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=332
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c332-inversion-programado-y-ejecutado-en-turismo/datapackage.yaml
    sha256: 11bc0a8a9d6fdea7279f951886d5de20088564de9c6eff7cab68e134460b42f3
  distributions:
  - path: /nodes/c332-inversion-programado-y-ejecutado-en-turismo/data.csv
    sha256: 3aadb86eb63e8ad71530ceee91b84255c486feaeba66625cc985e9ac2ef851f5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADO Y EJECUTADO EN TURISMO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADO Y EJECUTADO EN TURISMO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `332` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Base Físico Financiera
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-13T15:38:53.101Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c332-inversion-programado-y-ejecutado-en-turismo/datapackage.yaml) y [`data.csv`](../nodes/c332-inversion-programado-y-ejecutado-en-turismo/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c332-inversion-programado-y-ejecutado-en-turismo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=332&o=c`, API `GET cuadro/332`).
