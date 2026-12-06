---
type: Dataset
title: INVERSIÓN EJECUTADA EN PREVENCIÓN DE RIESGOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EJECUTADA EN PREVENCIÓN DE RIESGOS SEGÚN
  MACRODISTRITO, 2011 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección
  de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c278-inversion-ejecutada-en-prevencion-de-riesgos-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c278-inversion-ejecutada-en-prevencion-de-riesgos-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN EJECUTADA EN PREVENCIÓN DE RIESGOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=278&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=278
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c278-inversion-ejecutada-en-prevencion-de-riesgos-segun-macrodistrito/datapackage.yaml
    sha256: 4bc58dc7da5cdf780bf31e088973a17410d6bbd08f64efbb0e145e85bb198c64
  distributions:
  - path: /nodes/c278-inversion-ejecutada-en-prevencion-de-riesgos-segun-macrodistrito/data.csv
    sha256: 51e37331c763ff380de8b22382bf5181daec7bb66b407ae331445c0f115336de
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2024-12-31'
---

# INVERSIÓN EJECUTADA EN PREVENCIÓN DE RIESGOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EJECUTADA EN PREVENCIÓN DE RIESGOS SEGÚN MACRODISTRITO, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `278` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2025-07-18T20:09:13.950Z`
- **Registros extraídos:** 140 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c278-inversion-ejecutada-en-prevencion-de-riesgos-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c278-inversion-ejecutada-en-prevencion-de-riesgos-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Para las gestiones 2011 - 2020, se consideran las inversiones realizadas en el programa PDM de prevención anual de riesgos, prevención de desastres y prevención estructural de riesgos
- Nota 2: Para las gestiones 2021, se considera las inversiones realizadas por la Dirección de Prevención de Riesgos
- Nota 3: A partir de la gestión 2022, se considera las inversiones y actividades realizadas en el Programa: "Menos Riesgos para La Paz"
- PDM: Plan de Desarrollo Municipal

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c278-inversion-ejecutada-en-prevencion-de-riesgos-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=278&o=c`, API `GET cuadro/278`).
