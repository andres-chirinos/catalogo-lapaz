---
type: Dataset
title: CASOS DE MALTRATO AL ADULTO MAYOR Y PERSONAS CON DISCAPACIDAD POR SEXO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS DE MALTRATO AL ADULTO MAYOR Y PERSONAS CON
  DISCAPACIDAD POR SEXO, 2010 - 2021 (p) ((En número de casos)). Fuente: Secretaria Municipal de Desarrollo
  Humano -Dirección de Atención Social Integral -Unidad del Adulto Mayor.'
resource: /nodes/c124-casos-de-maltrato-al-adulto-mayor-y-personas-con-discapacidad-por-sexo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c124-casos-de-maltrato-al-adulto-mayor-y-personas-con-discapacidad-por-sexo/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS DE MALTRATO AL ADULTO MAYOR Y PERSONAS CON DISCAPACIDAD
    POR SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=124&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=124
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c124-casos-de-maltrato-al-adulto-mayor-y-personas-con-discapacidad-por-sexo/datapackage.yaml
    sha256: 1ea213c0e1977893d1d98c4842a880b839aecac8a215e4485d1757f6cce7b4d8
  distributions:
  - path: /nodes/c124-casos-de-maltrato-al-adulto-mayor-y-personas-con-discapacidad-por-sexo/data.csv
    sha256: b7e628538ffe2224102c2444c1605635374689791eaef25b50f7bbf8ba7b1d4a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CASOS DE MALTRATO AL ADULTO MAYOR Y PERSONAS CON DISCAPACIDAD POR SEXO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS DE MALTRATO AL ADULTO MAYOR Y PERSONAS CON DISCAPACIDAD POR SEXO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `124` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad del Adulto Mayor
- **Unidad de medida:** (En número de casos)
- **Última actualización SIT:** `2026-09-10T19:30:22.224Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c124-casos-de-maltrato-al-adulto-mayor-y-personas-con-discapacidad-por-sexo/datapackage.yaml) y [`data.csv`](../nodes/c124-casos-de-maltrato-al-adulto-mayor-y-personas-con-discapacidad-por-sexo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) A partir de 2012, la atención a Personas con Discapacidad es realizada por el PAIAM y las Casas y Espacios de la Inclusión que realizan atención diferenciada de acuerdo a necesidades de Rehabilitación, orientación, e información integral
- (2) En la gestión 2017, 2019 y 2020 no existen casos reportados de personas con discapacidad
- (5) Para el 2023, se registraron un total de 43 casos de maltrato hacia los adultos mayores, no se dispone de datos desglosados por género

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c124-casos-de-maltrato-al-adulto-mayor-y-personas-con-discapacidad-por-sexo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=124&o=c`, API `GET cuadro/124`).
