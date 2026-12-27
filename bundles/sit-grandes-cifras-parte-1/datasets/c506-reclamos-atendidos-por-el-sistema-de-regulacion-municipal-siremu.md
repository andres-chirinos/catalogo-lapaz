---
type: Dataset
title: RECLAMOS ATENDIDOS POR EL SISTEMA DE REGULACIÓN MUNICIPAL (SIREMU)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECLAMOS ATENDIDOS POR EL SISTEMA DE REGULACIÓN MUNICIPAL
  (SIREMU), 2010 - 2021 (p) ((En número)). Fuente: Sistema de Regulación y Supervisión Municipal.'
resource: /nodes/c506-reclamos-atendidos-por-el-sistema-de-regulacion-municipal-siremu/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c506-reclamos-atendidos-por-el-sistema-de-regulacion-municipal-siremu/datapackage.yaml
  title: Contrato Frictionless Data Package de RECLAMOS ATENDIDOS POR EL SISTEMA DE REGULACIÓN MUNICIPAL
    (SIREMU)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=506&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=506
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c506-reclamos-atendidos-por-el-sistema-de-regulacion-municipal-siremu/datapackage.yaml
    sha256: c2fdb148bcb200b6cbf37b8b3cecda518714b6e7519c72a768fef35ab652d719
  distributions:
  - path: /nodes/c506-reclamos-atendidos-por-el-sistema-de-regulacion-municipal-siremu/data.csv
    sha256: 4628933fb53c90da3128c6d067c1abce03f73f363f7ddce83f0701a8138b9ec8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RECLAMOS ATENDIDOS POR EL SISTEMA DE REGULACIÓN MUNICIPAL (SIREMU)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECLAMOS ATENDIDOS POR EL SISTEMA DE REGULACIÓN MUNICIPAL (SIREMU), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `506` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-14T21:46:58.347Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c506-reclamos-atendidos-por-el-sistema-de-regulacion-municipal-siremu/datapackage.yaml) y [`data.csv`](../nodes/c506-reclamos-atendidos-por-el-sistema-de-regulacion-municipal-siremu/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En la gestión 2017, se habilitó la línea telefónica (800-16-1777), en la cual se reciben: reclamos, requerimientos de limpieza, recolección de poda, talleres y capacitaciones sobre aseo urbano; además de los reclamos referidos al Alimento Complementario Escolar
- (2) El dato se refiere a la cantidad de reclamos recibidos en la línea gratuita y atendidos por el personal de supervisión
- (3) El dato es la cantidad de reclamos recibidos en la línea gratuita y atendidos por el personal de supervisión y se recalca que la gestión fue irregular por la pandemia COVID-19

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c506-reclamos-atendidos-por-el-sistema-de-regulacion-municipal-siremu/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=506&o=c`, API `GET cuadro/506`).
