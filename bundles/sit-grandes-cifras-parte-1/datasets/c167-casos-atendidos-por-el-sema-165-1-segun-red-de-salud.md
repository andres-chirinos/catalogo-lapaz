---
type: Dataset
title: CASOS ATENDIDOS POR EL SEMA 165 (1), SEGÚN RED DE SALUD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS ATENDIDOS POR EL SEMA 165 (1), SEGÚN RED DE
  SALUD, 2010 - 2021 (p) ((En número y porcentaje)). Fuente: Secretaría Municipal de Desarrollo Humano
  - Dirección de Salud y Deportes.'
resource: /nodes/c167-casos-atendidos-por-el-sema-165-1-segun-red-de-salud/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c167-casos-atendidos-por-el-sema-165-1-segun-red-de-salud/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS ATENDIDOS POR EL SEMA 165 (1), SEGÚN RED DE SALUD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=167&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=167
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c167-casos-atendidos-por-el-sema-165-1-segun-red-de-salud/datapackage.yaml
    sha256: 3418f6006f1b62112e804a309fe1c98fd721b11a982cc3b467b00d28dc0ea456
  distributions:
  - path: /nodes/c167-casos-atendidos-por-el-sema-165-1-segun-red-de-salud/data.csv
    sha256: 8de12d9022a7d81f2dc4920783d83d0fa94e7b3a5c951f6bd61dbdb47655df32
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CASOS ATENDIDOS POR EL SEMA 165 (1), SEGÚN RED DE SALUD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CASOS ATENDIDOS POR EL SEMA 165 (1), SEGÚN RED DE SALUD, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `167` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número y porcentaje)
- **Última actualización SIT:** `2026-09-19T02:11:43.952Z`
- **Registros extraídos:** 160 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c167-casos-atendidos-por-el-sema-165-1-segun-red-de-salud/datapackage.yaml) y [`data.csv`](../nodes/c167-casos-atendidos-por-el-sema-165-1-segun-red-de-salud/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) A partir de la gestión 2010 el acrónimo SEMA 165 sustituye al de RED 118 por la Resolución emitida por la Superintendencia de Telecomunicaciones Nº 2008/2339 del 07 de octubre de 2008, la cual asigna el número 165 en sustitución del 118. Por otra parte se tiene la necesidad de sustituir el emblema “Cruz Roja” por ser propiedad intelectual de la Cruz Roja Internacional, por lo cual se la sustituye con la Cruz de la Vida de 6 puntas “Cruz Azul” Estas circunstancias determinan el cambio de imagen del servicio, por lo cual se crea el acrónimo SEMA 165 para denominar al Servicio Municipal de Ambulancias que resalta el carácter Municipal del servicio

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c167-casos-atendidos-por-el-sema-165-1-segun-red-de-salud/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=167&o=c`, API `GET cuadro/167`).
