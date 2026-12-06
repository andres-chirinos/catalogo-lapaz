---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN EL PROGRAMA "MI PRIMER EMPLEO"
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN EL PROGRAMA "MI
  PRIMER EMPLEO", 2011 - 2021 (p) ((En bolivianos)). Fuente: Secretaria Municipal de Desarrollo Humano
  -Dirección de Atención Social Integral –Instituto de la Juventud.'
resource: /nodes/c100-inversion-programada-y-ejecutada-en-el-programa-mi-primer-empleo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c100-inversion-programada-y-ejecutada-en-el-programa-mi-primer-empleo/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN EL PROGRAMA "MI PRIMER
    EMPLEO"
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=100&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=100
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c100-inversion-programada-y-ejecutada-en-el-programa-mi-primer-empleo/datapackage.yaml
    sha256: 93880c557e096dbf76691b8f5a50adac35e7fa64a9ecfbdbdb63f9d932428fbd
  distributions:
  - path: /nodes/c100-inversion-programada-y-ejecutada-en-el-programa-mi-primer-empleo/data.csv
    sha256: 175bc405ea2cd0c1dd76f9a5fa442b548c1c0ac07902c32fc9f22f1387f606d3
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2021-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN EL PROGRAMA "MI PRIMER EMPLEO"

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN EL PROGRAMA "MI PRIMER EMPLEO", 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `100` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral –Instituto de la Juventud
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-13T16:05:37.044Z`
- **Registros extraídos:** 22 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c100-inversion-programada-y-ejecutada-en-el-programa-mi-primer-empleo/datapackage.yaml) y [`data.csv`](../nodes/c100-inversion-programada-y-ejecutada-en-el-programa-mi-primer-empleo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Programa que facilita la contratación de jóvenes recién egresados o titulados para trabajar en el Gobierno Autónomo Municipal de La Paz
- Nota 2: Desde la gestión 2021 el programa Mi Primer Empleo y fue absorbido como proyecto por el Ministerio de Trabajo
- (1) Los datos expresados en la tabla incluyen información de jóvenes beneficiados con el Programa ¨Mi Primer Empleo como un Derecho¨ a partir de la gestión 2012
- (2) El año 2020 se suspendió el programa Mi Primer Empleo debido a la imposibilidad de su continuidad durante la pandemia por COVID-19

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c100-inversion-programada-y-ejecutada-en-el-programa-mi-primer-empleo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=100&o=c`, API `GET cuadro/100`).
