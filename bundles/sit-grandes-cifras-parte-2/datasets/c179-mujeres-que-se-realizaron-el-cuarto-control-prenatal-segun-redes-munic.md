---
type: Dataset
title: MUJERES QUE SE REALIZARON EL CUARTO CONTROL PRENATAL SEGÚN REDES MUNICIPALES DE SALUD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MUJERES QUE SE REALIZARON EL CUARTO CONTROL PRENATAL
  SEGÚN REDES MUNICIPALES DE SALUD, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo
  Humano - Dirección de Salud y Deportes.'
resource: /nodes/c179-mujeres-que-se-realizaron-el-cuarto-control-prenatal-segun-redes-munic/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c179-mujeres-que-se-realizaron-el-cuarto-control-prenatal-segun-redes-munic/datapackage.yaml
  title: Contrato Frictionless Data Package de MUJERES QUE SE REALIZARON EL CUARTO CONTROL PRENATAL SEGÚN
    REDES MUNICIPALES DE SALUD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=179&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=179
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c179-mujeres-que-se-realizaron-el-cuarto-control-prenatal-segun-redes-munic/datapackage.yaml
    sha256: b89aebd3adb0f2962d16c6fc4535e69899005e72d2b960297804be1bd5f59325
  distributions:
  - path: /nodes/c179-mujeres-que-se-realizaron-el-cuarto-control-prenatal-segun-redes-munic/data.csv
    sha256: 8be31eeffd71fd6dd713532751bf7fa08c5f3cfdf0f3dfd1f477735abfe49dff
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# MUJERES QUE SE REALIZARON EL CUARTO CONTROL PRENATAL SEGÚN REDES MUNICIPALES DE SALUD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MUJERES QUE SE REALIZARON EL CUARTO CONTROL PRENATAL SEGÚN REDES MUNICIPALES DE SALUD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `179` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-05-26T15:35:26.598Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c179-mujeres-que-se-realizaron-el-cuarto-control-prenatal-segun-redes-munic/datapackage.yaml) y [`data.csv`](../nodes/c179-mujeres-que-se-realizaron-el-cuarto-control-prenatal-segun-redes-munic/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c179-mujeres-que-se-realizaron-el-cuarto-control-prenatal-segun-redes-munic/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=179&o=c`, API `GET cuadro/179`).
