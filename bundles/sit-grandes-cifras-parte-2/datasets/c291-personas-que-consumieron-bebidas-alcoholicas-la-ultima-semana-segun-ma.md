---
type: Dataset
title: PERSONAS QUE CONSUMIERON BEBIDAS ALCOHÓLICAS LA ÚLTIMA SEMANA SEGÚN MACRODISTRITO
description: 'MUNICIPIO DE LA PAZ: PERSONAS QUE CONSUMIERON BEBIDAS ALCOHÓLICAS LA ÚLTIMA SEMANA SEGÚN
  MACRODISTRITO, 2018 ((En porcentaje)). Fuente: Secretaría Municipal de Planificación - Dirección de
  Investigación , Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c291-personas-que-consumieron-bebidas-alcoholicas-la-ultima-semana-segun-ma/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c291-personas-que-consumieron-bebidas-alcoholicas-la-ultima-semana-segun-ma/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS QUE CONSUMIERON BEBIDAS ALCOHÓLICAS LA ÚLTIMA
    SEMANA SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=291&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=291
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c291-personas-que-consumieron-bebidas-alcoholicas-la-ultima-semana-segun-ma/datapackage.yaml
    sha256: a42a6c103ccb11cb2ac37b51ecc2609cf8497d7facdbcf515618b5aa484977c9
  distributions:
  - path: /nodes/c291-personas-que-consumieron-bebidas-alcoholicas-la-ultima-semana-segun-ma/data.csv
    sha256: 3e827df4de43aef082c770ec13213dc1ad9e339a7256f81128dce56258c61334
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2023-12-31'
---

# PERSONAS QUE CONSUMIERON BEBIDAS ALCOHÓLICAS LA ÚLTIMA SEMANA SEGÚN MACRODISTRITO

MUNICIPIO DE LA PAZ: PERSONAS QUE CONSUMIERON BEBIDAS ALCOHÓLICAS LA ÚLTIMA SEMANA SEGÚN MACRODISTRITO, 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `291` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación , Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2024-12-12T22:52:38.362Z`
- **Registros extraídos:** 60 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c291-personas-que-consumieron-bebidas-alcoholicas-la-ultima-semana-segun-ma/datapackage.yaml) y [`data.csv`](../nodes/c291-personas-que-consumieron-bebidas-alcoholicas-la-ultima-semana-segun-ma/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c291-personas-que-consumieron-bebidas-alcoholicas-la-ultima-semana-segun-ma/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=291&o=c`, API `GET cuadro/291`).
