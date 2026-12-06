---
type: Dataset
title: RECAUDACIÓN POR CONCEPTO DE DUPLICADO DE CERTIFICACIONES CATASTRALES OTORGADAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIÓN POR CONCEPTO DE DUPLICADO DE CERTIFICACIONES
  CATASTRALES OTORGADAS, 2010 - 2021 (p) ((En número de casos y en bolivianos)). Fuente: Secretaría Municipal
  de Planificación - Autoridad Catastral Municipal.'
resource: /nodes/c350-recaudacion-por-concepto-de-duplicado-de-certificaciones-catastrales-o/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c350-recaudacion-por-concepto-de-duplicado-de-certificaciones-catastrales-o/datapackage.yaml
  title: Contrato Frictionless Data Package de RECAUDACIÓN POR CONCEPTO DE DUPLICADO DE CERTIFICACIONES
    CATASTRALES OTORGADAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=350&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=350
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c350-recaudacion-por-concepto-de-duplicado-de-certificaciones-catastrales-o/datapackage.yaml
    sha256: efed4b4c65fd8105ecc3e6ea6db2a022b37f257ff060524d862d5e4e2bd2a0b2
  distributions:
  - path: /nodes/c350-recaudacion-por-concepto-de-duplicado-de-certificaciones-catastrales-o/data.csv
    sha256: 2df46eb08c3dfbd690aeff48346b8e96e1fea0c97a4b4abff8fa122d0cf0f67e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RECAUDACIÓN POR CONCEPTO DE DUPLICADO DE CERTIFICACIONES CATASTRALES OTORGADAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIÓN POR CONCEPTO DE DUPLICADO DE CERTIFICACIONES CATASTRALES OTORGADAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `350` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Autoridad Catastral Municipal
- **Unidad de medida:** (En número de casos y en bolivianos)
- **Última actualización SIT:** `2026-10-29T18:52:54.203Z`
- **Registros extraídos:** 384 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c350-recaudacion-por-concepto-de-duplicado-de-certificaciones-catastrales-o/datapackage.yaml) y [`data.csv`](../nodes/c350-recaudacion-por-concepto-de-duplicado-de-certificaciones-catastrales-o/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Información generada a través del Sistema IFACTURAS V2,0 y GENESIS
- Nota 2: Para la gestión 2017 se considera como fuente de información el subsistema de Soporte Gerencial - RUAT "Ingresos Acumulados por ítem de recaudación - Formulario Único Municipal"
- Nota 3: El monto del trámite para el duplicado de la Certificación Catastral, varía entre Bs.42,4 para la gestión 2010, hasta Bs.56.30 para la gestión 2025
- Nota 4: Se considera duplicado a la copia del Certificado de Registro Catastral vigente
- Nota 5: El número de casos de recaudación no corresponde a la cantidad de certificaciones catastrales emitidas debido a que las proformas de cobro (FUM) engloban varias certificaciones

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c350-recaudacion-por-concepto-de-duplicado-de-certificaciones-catastrales-o/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=350&o=c`, API `GET cuadro/350`).
