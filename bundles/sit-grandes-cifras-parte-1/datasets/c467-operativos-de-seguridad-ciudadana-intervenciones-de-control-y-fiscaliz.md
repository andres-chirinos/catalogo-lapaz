---
type: Dataset
title: OPERATIVOS DE SEGURIDAD CIUDADANA - INTERVENCIONES DE CONTROL Y FISCALIZACIÓN A ACTIVIDADES ECONÓMICAS
  DE EXPENDIO Y CONSUMO DE BEBIDAS ALCOHÓLICAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: OPERATIVOS DE SEGURIDAD CIUDADANA - INTERVENCIONES
  DE CONTROL Y FISCALIZACIÓN A ACTIVIDADES ECONÓMICAS DE EXPENDIO Y CONSUMO DE BEBIDAS ALCOHÓLICAS, 2010
  - 2020 ((En número de intervenciones)). Fuente: Secretaría Municipal de Movilidad y Seguridad Ciudadana
  - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional.'
resource: /nodes/c467-operativos-de-seguridad-ciudadana-intervenciones-de-control-y-fiscaliz/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c467-operativos-de-seguridad-ciudadana-intervenciones-de-control-y-fiscaliz/datapackage.yaml
  title: Contrato Frictionless Data Package de OPERATIVOS DE SEGURIDAD CIUDADANA - INTERVENCIONES DE CONTROL
    Y FISCALIZACIÓN A ACTIVIDADES ECONÓMICAS DE EXPENDIO Y CONSUMO DE BEBIDAS ALCOHÓLICAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=467&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=467
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c467-operativos-de-seguridad-ciudadana-intervenciones-de-control-y-fiscaliz/datapackage.yaml
    sha256: 7be2644b2f6ddd7884ca2ac4af61c2e2ab658d04a44cd47ce42f90f2423dd2ab
  distributions:
  - path: /nodes/c467-operativos-de-seguridad-ciudadana-intervenciones-de-control-y-fiscaliz/data.csv
    sha256: 77f3551108090528fe2b651022a5d8ad477a74b3ba968f5d2a61a276b6b3624b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# OPERATIVOS DE SEGURIDAD CIUDADANA - INTERVENCIONES DE CONTROL Y FISCALIZACIÓN A ACTIVIDADES ECONÓMICAS DE EXPENDIO Y CONSUMO DE BEBIDAS ALCOHÓLICAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: OPERATIVOS DE SEGURIDAD CIUDADANA - INTERVENCIONES DE CONTROL Y FISCALIZACIÓN A ACTIVIDADES ECONÓMICAS DE EXPENDIO Y CONSUMO DE BEBIDAS ALCOHÓLICAS, 2010 - 2020.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `467` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional
- **Unidad de medida:** (En número de intervenciones)
- **Última actualización SIT:** `2026-04-29T18:48:45.412Z`
- **Registros extraídos:** 105 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c467-operativos-de-seguridad-ciudadana-intervenciones-de-control-y-fiscaliz/datapackage.yaml) y [`data.csv`](../nodes/c467-operativos-de-seguridad-ciudadana-intervenciones-de-control-y-fiscaliz/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En la gestión 2021, no se disponía de información sobre las intervenciones de control y fiscalización a actividades económicas de expendio y consumo de bebidas alcohólicas

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c467-operativos-de-seguridad-ciudadana-intervenciones-de-control-y-fiscaliz/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=467&o=c`, API `GET cuadro/467`).
