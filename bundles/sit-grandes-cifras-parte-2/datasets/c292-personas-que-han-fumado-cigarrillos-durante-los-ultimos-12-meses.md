---
type: Dataset
title: PERSONAS QUE HAN FUMADO CIGARRILLOS DURANTE LOS ÚLTIMOS 12 MESES
description: 'MUNICIPIO DE LA PAZ: PERSONAS QUE HAN FUMADO CIGARRILLOS DURANTE LOS ÚLTIMOS 12 MESES, 2018
  ((En porcentaje)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación, Información
  y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c292-personas-que-han-fumado-cigarrillos-durante-los-ultimos-12-meses/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c292-personas-que-han-fumado-cigarrillos-durante-los-ultimos-12-meses/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS QUE HAN FUMADO CIGARRILLOS DURANTE LOS ÚLTIMOS
    12 MESES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=292&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=292
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c292-personas-que-han-fumado-cigarrillos-durante-los-ultimos-12-meses/datapackage.yaml
    sha256: 691f42fabb8753717c26130af02f7ba8b21e09db5881fe65ddebc0768595d013
  distributions:
  - path: /nodes/c292-personas-que-han-fumado-cigarrillos-durante-los-ultimos-12-meses/data.csv
    sha256: 86142d4836cffd894c9c0509381a9e1ad76d5ec589734ce2474c062cbdaa02f1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2023-12-31'
---

# PERSONAS QUE HAN FUMADO CIGARRILLOS DURANTE LOS ÚLTIMOS 12 MESES

MUNICIPIO DE LA PAZ: PERSONAS QUE HAN FUMADO CIGARRILLOS DURANTE LOS ÚLTIMOS 12 MESES, 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `292` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2024-12-12T22:33:13.977Z`
- **Registros extraídos:** 40 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c292-personas-que-han-fumado-cigarrillos-durante-los-ultimos-12-meses/datapackage.yaml) y [`data.csv`](../nodes/c292-personas-que-han-fumado-cigarrillos-durante-los-ultimos-12-meses/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c292-personas-que-han-fumado-cigarrillos-durante-los-ultimos-12-meses/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=292&o=c`, API `GET cuadro/292`).
