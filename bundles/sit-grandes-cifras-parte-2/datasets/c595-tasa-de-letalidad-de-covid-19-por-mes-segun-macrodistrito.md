---
type: Dataset
title: TASA DE LETALIDAD DE COVID-19 POR MES SEGÚN MACRODISTRITO
description: 'MUNICIPIO DE LA PAZ: TASA DE LETALIDAD DE COVID-19 POR MES SEGÚN MACRODISTRITO, 2020 y 2022
  (p) ((En porcentaje)). Fuente: Servicio Departamental de Salud de La Paz.'
resource: /nodes/c595-tasa-de-letalidad-de-covid-19-por-mes-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c595-tasa-de-letalidad-de-covid-19-por-mes-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de TASA DE LETALIDAD DE COVID-19 POR MES SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=595&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=595
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c595-tasa-de-letalidad-de-covid-19-por-mes-segun-macrodistrito/datapackage.yaml
    sha256: 97e0a0ed8665ba65c0468cf0c655ff20cd1792d1b9f14d72982e2c1367c23f7e
  distributions:
  - path: /nodes/c595-tasa-de-letalidad-de-covid-19-por-mes-segun-macrodistrito/data.csv
    sha256: 8e04b771097c2f79e9b566c6b87e2aac80a92d9a438ca448ba506f27a8d28325
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2020-01-01'
      end: '2022-12-31'
---

# TASA DE LETALIDAD DE COVID-19 POR MES SEGÚN MACRODISTRITO

MUNICIPIO DE LA PAZ: TASA DE LETALIDAD DE COVID-19 POR MES SEGÚN MACRODISTRITO, 2020 y 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `595` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Servicio Departamental de Salud de La Paz
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2025-02-26T20:17:38.295Z`
- **Registros extraídos:** 35 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c595-tasa-de-letalidad-de-covid-19-por-mes-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c595-tasa-de-letalidad-de-covid-19-por-mes-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Fórmula (Número de fallecidos en el mes i)/(dividido la cantidad de contagio del mes i ) i"meses"=1,2,3…12
- Nota 2: A partir del año 2022 la tasa de letalidad alcanzo niveles cercanos a 0,0% como resultado de las medidas de inmunización
- Nota 2: La información presentada en este cuadro dejó de actualizarse tras la declaración del fin de la emergencia sanitaria y el descenso de los casos de COVID-19 en el municipio de La Paz.
- n.d.: No definido

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c595-tasa-de-letalidad-de-covid-19-por-mes-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=595&o=c`, API `GET cuadro/595`).
