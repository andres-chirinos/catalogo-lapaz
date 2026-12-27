---
type: Dataset
title: INVERSIÓN EN EL ÁREA URBANA Y RURAL PARA CONSTRUCCIÓN, MANTENIMIENTO Y FORTALECIMIENTO DE ESPACIOS
  TURÍSTICOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EN EL ÁREA URBANA Y RURAL PARA CONSTRUCCIÓN,
  MANTENIMIENTO Y FORTALECIMIENTO DE ESPACIOS TURÍSTICOS, 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría
  Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Base
  Físico Financiera - Área línea base de Turismo.'
resource: /nodes/c331-inversion-en-el-area-urbana-y-rural-para-construccion-mantenimiento-y/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c331-inversion-en-el-area-urbana-y-rural-para-construccion-mantenimiento-y/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN EN EL ÁREA URBANA Y RURAL PARA CONSTRUCCIÓN,
    MANTENIMIENTO Y FORTALECIMIENTO DE ESPACIOS TURÍSTICOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=331&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=331
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c331-inversion-en-el-area-urbana-y-rural-para-construccion-mantenimiento-y/datapackage.yaml
    sha256: 2c085d5654c2c3731eb3868f9f43ced52b3f0d55b5fbd97c5f18be4fa96d5478
  distributions:
  - path: /nodes/c331-inversion-en-el-area-urbana-y-rural-para-construccion-mantenimiento-y/data.csv
    sha256: 25ade9f18ca4341b474efc86d91c15fc382bb0bdf3c942548d1b4cafbb479cde
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN EN EL ÁREA URBANA Y RURAL PARA CONSTRUCCIÓN, MANTENIMIENTO Y FORTALECIMIENTO DE ESPACIOS TURÍSTICOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EN EL ÁREA URBANA Y RURAL PARA CONSTRUCCIÓN, MANTENIMIENTO Y FORTALECIMIENTO DE ESPACIOS TURÍSTICOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `331` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Base Físico Financiera - Área línea base de Turismo
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-13T15:38:16.591Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c331-inversion-en-el-area-urbana-y-rural-para-construccion-mantenimiento-y/datapackage.yaml) y [`data.csv`](../nodes/c331-inversion-en-el-area-urbana-y-rural-para-construccion-mantenimiento-y/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Se tomó en cuenta el área línea base turismo a nivel operaciones y se clasificó en construcción, mantenimiento y fortalecimiento

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c331-inversion-en-el-area-urbana-y-rural-para-construccion-mantenimiento-y/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=331&o=c`, API `GET cuadro/331`).
