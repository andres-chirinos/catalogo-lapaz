---
type: Dataset
title: TASA DE CONTAGIO DEL COVID-19 POR CADA 1000 HABITANTES SEGÚN MES Y MACRODISTRITO
description: 'MUNICIPIO DE LA PAZ: TASA DE CONTAGIO DEL COVID-19 POR CADA 1000 HABITANTES SEGÚN MES Y
  MACRODISTRITO, 2020 y 2021 (p) ((En número)). Fuente: Servicio Departamental de Salud de La Paz.'
resource: /nodes/c596-tasa-de-contagio-del-covid-19-por-cada-1000-habitantes-segun-mes-y-mac/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c596-tasa-de-contagio-del-covid-19-por-cada-1000-habitantes-segun-mes-y-mac/datapackage.yaml
  title: Contrato Frictionless Data Package de TASA DE CONTAGIO DEL COVID-19 POR CADA 1000 HABITANTES
    SEGÚN MES Y MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=596&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=596
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c596-tasa-de-contagio-del-covid-19-por-cada-1000-habitantes-segun-mes-y-mac/datapackage.yaml
    sha256: aa475159cacc71de94f54443bf006c90bf62905c4112f5aa767838528cd5c9dd
  distributions:
  - path: /nodes/c596-tasa-de-contagio-del-covid-19-por-cada-1000-habitantes-segun-mes-y-mac/data.csv
    sha256: cb40c78417c13dc1f9b33e108e55e246128fd79abd1280d0c366f6a9db57c3bc
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2020-01-01'
      end: '2021-12-31'
---

# TASA DE CONTAGIO DEL COVID-19 POR CADA 1000 HABITANTES SEGÚN MES Y MACRODISTRITO

MUNICIPIO DE LA PAZ: TASA DE CONTAGIO DEL COVID-19 POR CADA 1000 HABITANTES SEGÚN MES Y MACRODISTRITO, 2020 y 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `596` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Servicio Departamental de Salud de La Paz
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2025-02-26T20:17:27.744Z`
- **Registros extraídos:** 34 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c596-tasa-de-contagio-del-covid-19-por-cada-1000-habitantes-segun-mes-y-mac/datapackage.yaml) y [`data.csv`](../nodes/c596-tasa-de-contagio-del-covid-19-por-cada-1000-habitantes-segun-mes-y-mac/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Fórmula (Número de casos confirmados en el mes" i")/(Número total de la población que pertenece al macrodistrito" j )*(1000) " i "meses"=1,2..12 ; j "macrodistritos"=1,2,..9
- Nota 2: Se utilizó la población proyectada (Revisión 2020) realizada por el Instituto Nacional de Estadísticas - INE
- Nota 3: La información presentada en este cuadro dejó de actualizarse tras la declaración del fin de la emergencia sanitaria y el descenso de los casos de COVID-19 en el municipio de La Paz.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c596-tasa-de-contagio-del-covid-19-por-cada-1000-habitantes-segun-mes-y-mac/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=596&o=c`, API `GET cuadro/596`).
