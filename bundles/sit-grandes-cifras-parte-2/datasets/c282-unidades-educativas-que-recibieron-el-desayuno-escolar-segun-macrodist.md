---
type: Dataset
title: UNIDADES EDUCATIVAS QUE RECIBIERON EL DESAYUNO ESCOLAR SEGÚN MACRODISTRITO Y TURNO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: UNIDADES EDUCATIVAS QUE RECIBIERON EL DESAYUNO ESCOLAR
  SEGÚN MACRODISTRITO Y TURNO, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Planificación
  - Dirección de Investigación, Información y Estadísticas Municipales.'
resource: /nodes/c282-unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodist/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c282-unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodist/datapackage.yaml
  title: Contrato Frictionless Data Package de UNIDADES EDUCATIVAS QUE RECIBIERON EL DESAYUNO ESCOLAR
    SEGÚN MACRODISTRITO Y TURNO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=282&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=282
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c282-unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodist/datapackage.yaml
    sha256: 495288c44e8a495e50e150ab3bb9319325fbefc76dcbbcce89b38492b1fbdfad
  distributions:
  - path: /nodes/c282-unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodist/data.csv
    sha256: 645d6c6322611811106e53795045bcab1e81e48e0a12661cf23271a7cef1a266
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# UNIDADES EDUCATIVAS QUE RECIBIERON EL DESAYUNO ESCOLAR SEGÚN MACRODISTRITO Y TURNO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: UNIDADES EDUCATIVAS QUE RECIBIERON EL DESAYUNO ESCOLAR SEGÚN MACRODISTRITO Y TURNO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `282` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-12-02T21:05:15.779Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c282-unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodist/datapackage.yaml) y [`data.csv`](../nodes/c282-unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodist/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Este cuadro fue elaborado con la base de la UNACE
- Nota 2: La cantidad de unidades educativas es calculado con base al código UNACE, el cual corresponde a logística de entrega del desayuno escolar
- Nota 3: La georreferenciación de las infraestructuras educativas está basada en la Normativa de Delimitación de macrodistritos y distritos en el marco de la Ley Nº 166 de 17 de febrero de 2016 y la Resolución Ejecutiva Nº 195/2021 de 28 de abril de 2021
- Nota 4: Entre las gestiones 2021-2022, se cerraron 5 unidades educativas (Humberto Quezada Arce, Hogar de Niños Carlos Villegas, Felix Reyes Ortiz, Huayna Potosí (Coscapa) y Pusillani). Así también, se incrementaron unidades educativas (CEE José Alcides Álvarez Aparicio, España y Don Bosco "C" y "F" actualmente se dividieron)
- UNACE: Unidad de Alimentación Complementaria Escolar

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c282-unidades-educativas-que-recibieron-el-desayuno-escolar-segun-macrodist/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=282&o=c`, API `GET cuadro/282`).
