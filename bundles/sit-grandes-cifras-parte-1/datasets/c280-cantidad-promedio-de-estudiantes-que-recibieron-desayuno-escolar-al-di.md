---
type: Dataset
title: CANTIDAD PROMEDIO DE ESTUDIANTES QUE RECIBIERON DESAYUNO ESCOLAR AL DÍA SEGÚN MACRODISTRITO Y NIVEL
  ESCOLAR
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTUDIANTES EFECTIVOS QUE RECIBIERON EL DESAYUNO
  ESCOLAR SEGÚN MACRODISTRITO Y NIVEL, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de
  Planificación - Dirección de Investigación, Información y Estadísticas Municipales.'
resource: /nodes/c280-cantidad-promedio-de-estudiantes-que-recibieron-desayuno-escolar-al-di/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c280-cantidad-promedio-de-estudiantes-que-recibieron-desayuno-escolar-al-di/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD PROMEDIO DE ESTUDIANTES QUE RECIBIERON DESAYUNO
    ESCOLAR AL DÍA SEGÚN MACRODISTRITO Y NIVEL ESCOLAR
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=280&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=280
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c280-cantidad-promedio-de-estudiantes-que-recibieron-desayuno-escolar-al-di/datapackage.yaml
    sha256: 3771fdd9705bd64ed7944e51cfc0b5d90dcb10b4e6afcb61146769bb9ab629f3
  distributions:
  - path: /nodes/c280-cantidad-promedio-de-estudiantes-que-recibieron-desayuno-escolar-al-di/data.csv
    sha256: c99671dcbbe56687905d85f678f6e695c611bb72ed27b4d3e24d2741a66c3984
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD PROMEDIO DE ESTUDIANTES QUE RECIBIERON DESAYUNO ESCOLAR AL DÍA SEGÚN MACRODISTRITO Y NIVEL ESCOLAR

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTUDIANTES EFECTIVOS QUE RECIBIERON EL DESAYUNO ESCOLAR SEGÚN MACRODISTRITO Y NIVEL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `280` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-12-02T18:32:49.978Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c280-cantidad-promedio-de-estudiantes-que-recibieron-desayuno-escolar-al-di/datapackage.yaml) y [`data.csv`](../nodes/c280-cantidad-promedio-de-estudiantes-que-recibieron-desayuno-escolar-al-di/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Este cuadro fue elaborado con la base de la UNACE
- Nota 2: La georreferenciación de las infraestructuras educativas está basada en la Normativa de Delimitación de macrodistritos y distritos en el marco de la Ley Nº 166 de 17 de febrero de 2016 y la Resolución Ejecutiva Nº 195/2021 de 28 de abril de 2021
- UNACE: Unidad de Alimentación Complementaria Escolar

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c280-cantidad-promedio-de-estudiantes-que-recibieron-desayuno-escolar-al-di/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=280&o=c`, API `GET cuadro/280`).
