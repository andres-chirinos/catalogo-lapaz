---
type: Dataset
title: CERTIFICADOS DE ÓBITO EMITIDOS EN EL CEMENTERIO GENERAL SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CERTIFICADOS DE ÓBITO EMITIDOS EN EL CEMENTERIO GENERAL
  SEGÚN MES, 2010 - 2021 (p) ((En número de certificados y en bolivianos)). Fuente: Entidad Descentralizada
  Municipal de Cementerios de La Paz.'
resource: /nodes/c30-certificados-de-obito-emitidos-en-el-cementerio-general-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c30-certificados-de-obito-emitidos-en-el-cementerio-general-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de CERTIFICADOS DE ÓBITO EMITIDOS EN EL CEMENTERIO GENERAL
    SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=30&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=30
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c30-certificados-de-obito-emitidos-en-el-cementerio-general-segun-mes/datapackage.yaml
    sha256: bc451bd849b8ab7d746ffffbb659a6c598cd0f2bd2a0f8fcb8fde5870cf90d75
  distributions:
  - path: /nodes/c30-certificados-de-obito-emitidos-en-el-cementerio-general-segun-mes/data.csv
    sha256: 59b2bf4a4f551eeebef0fba02c3b45820df8972a52ecc081c9135de835b78737
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CERTIFICADOS DE ÓBITO EMITIDOS EN EL CEMENTERIO GENERAL SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CERTIFICADOS DE ÓBITO EMITIDOS EN EL CEMENTERIO GENERAL SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `30` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal de Cementerios de La Paz
- **Unidad de medida:** (En número de certificados y en bolivianos)
- **Última actualización SIT:** `2026-09-14T19:12:15.186Z`
- **Registros extraídos:** 384 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c30-certificados-de-obito-emitidos-en-el-cementerio-general-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c30-certificados-de-obito-emitidos-en-el-cementerio-general-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) A partir de Noviembre del 2013 se implementa el Sistema de Óbito en Línea, reporte según Responsable de Sistema
- (2) A partir de 17 de marzo de 2019, se aplica precios con emisión de factura

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c30-certificados-de-obito-emitidos-en-el-cementerio-general-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=30&o=c`, API `GET cuadro/30`).
