---
type: Dataset
title: CASOS ATENDIDOS EN EL ÁREA DE PSICOLOGÍA, SEGÚN PROBLEMÁTICA EN LOS CENTROS MUNICIPALES PARA EL
  DESARROLLO INFANTIL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS ATENDIDOS EN EL ÁREA DE PSICOLOGÍA, SEGÚN PROBLEMÁTICA
  EN LOS CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL, 2011 - 2021 (p) ((En número de niños/as asistentes)).
  Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral.'
resource: /nodes/c110-casos-atendidos-en-el-area-de-psicologia-segun-problematica-en-los-cen/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c110-casos-atendidos-en-el-area-de-psicologia-segun-problematica-en-los-cen/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS ATENDIDOS EN EL ÁREA DE PSICOLOGÍA, SEGÚN PROBLEMÁTICA
    EN LOS CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=110&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=110
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c110-casos-atendidos-en-el-area-de-psicologia-segun-problematica-en-los-cen/datapackage.yaml
    sha256: e0213515ecd6a7a519400067e8ded329b0d89bd3c903ca64b2b9fc1cd9e1fb76
  distributions:
  - path: /nodes/c110-casos-atendidos-en-el-area-de-psicologia-segun-problematica-en-los-cen/data.csv
    sha256: 7d16b8a77b4a658aaba03c6831159be0d2bc9565fa151a7a00b54e4354181fda
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# CASOS ATENDIDOS EN EL ÁREA DE PSICOLOGÍA, SEGÚN PROBLEMÁTICA EN LOS CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS ATENDIDOS EN EL ÁREA DE PSICOLOGÍA, SEGÚN PROBLEMÁTICA EN LOS CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `110` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral
- **Unidad de medida:** (En número de niños/as asistentes)
- **Última actualización SIT:** `2026-09-10T15:24:40.270Z`
- **Registros extraídos:** 180 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c110-casos-atendidos-en-el-area-de-psicologia-segun-problematica-en-los-cen/datapackage.yaml) y [`data.csv`](../nodes/c110-casos-atendidos-en-el-area-de-psicologia-segun-problematica-en-los-cen/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Desde la gestión 2012 se incorporaron dos indicadores en la atención de casos en psicología de niños y niñas menores de 6 años que asisten a los Centros Infantiles Municipales: Pautas de crianza y Evaluación Psicológica
- Nota 2: Desde la gestión 2017, los Centros se denominan Centros Municipales para el Desarrollo Infantil
- Nota 3: Desde de la gestión 2018 los Centros Municipales para el Desarrollo Infantil han diseñado una tipología de atención de casos, mismo que fue diseñado en función a los reportes recibidos de las educadoras y responsables de los Centros
- Nota 4: Debido a las restricciones legales y sanitarias impuestas por la Ley Municipal 407/409 y la Resolución Ejecutiva 182/2020, la interrupción del servicio presencial en los Centros Municipales para el Desarrollo Infantil de La Paz justifica la ausencia de registros estadísticos en el área de psicología durante la mayor parte de la gestión 2020

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c110-casos-atendidos-en-el-area-de-psicologia-segun-problematica-en-los-cen/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=110&o=c`, API `GET cuadro/110`).
