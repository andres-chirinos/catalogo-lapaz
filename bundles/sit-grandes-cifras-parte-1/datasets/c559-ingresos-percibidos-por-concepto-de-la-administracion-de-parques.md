---
type: Dataset
title: INGRESOS PERCIBIDOS POR CONCEPTO DE LA ADMINISTRACIÓN DE PARQUES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INGRESOS PERCIBIDOS POR CONCEPTO DE LA ADMINISTRACIÓN
  DE PARQUES, 2010 - 2021 (p) ((En bolivianos)). Fuente: Empresa Municipal de Áreas Verdes, Parques y
  Forestación.'
resource: /nodes/c559-ingresos-percibidos-por-concepto-de-la-administracion-de-parques/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c559-ingresos-percibidos-por-concepto-de-la-administracion-de-parques/datapackage.yaml
  title: Contrato Frictionless Data Package de INGRESOS PERCIBIDOS POR CONCEPTO DE LA ADMINISTRACIÓN DE
    PARQUES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=559&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=559
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c559-ingresos-percibidos-por-concepto-de-la-administracion-de-parques/datapackage.yaml
    sha256: a20e88d3908f2fa2f2c2c388cfe548cd3623306bf9310f45fc7f2479564f3816
  distributions:
  - path: /nodes/c559-ingresos-percibidos-por-concepto-de-la-administracion-de-parques/data.csv
    sha256: 154967c6772191ee332a07e73d6070271cb056422a8cf29587b08d63bcff7862
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INGRESOS PERCIBIDOS POR CONCEPTO DE LA ADMINISTRACIÓN DE PARQUES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INGRESOS PERCIBIDOS POR CONCEPTO DE LA ADMINISTRACIÓN DE PARQUES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `559` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Municipal de Áreas Verdes, Parques y Forestación
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-21T20:50:43.753Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c559-ingresos-percibidos-por-concepto-de-la-administracion-de-parques/datapackage.yaml) y [`data.csv`](../nodes/c559-ingresos-percibidos-por-concepto-de-la-administracion-de-parques/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: En la gestión 2012 no se recaudaron ingresos del Parque del Encuentro, por lo cual se procedió a su cierre y el parque Laikakota pasó a la administración del PUC (Parque Urbano Central). En la gestión 2012 el Jardín Japonés fue remodelado y su dependencia pasó a la Unidad Administrativa Financiera de EMAVERDE
- (1) (2) Monto recaudado de los parques: La Florida, Valle del Sol Mallasa, Bartolina Sisa, Tupac Katari Cota Cota y Jardín Botánico
- (3) En el mes de julio de la gestión 2015, se incrementó el número de espacios administrados por EMAVERDE, llegando a un total de 11. El monto recaudado corresponden a los parques que generan ingresos: La Florida, Tupac Katari, Valle del Sol, Bartolina Sisa, Jardín Botánico, Parque Urbano Central, Pura Pura y Las Cebras
- (4) En la gestion 2019 los ingresos percibidos han tenido una reducción con relación a las 3 gestiones anteriores (monto obtenido del registro contable de la Empresa Municipal de Áreas Verdes)
- (5) En la gestion 2025 a partir del mes de septiembre la Unidad de Parques, Jardines y Espacios (UPJE) inicia servicios de atención al público debido a la Rehabilitación del Parque Bartolina Sisa de Aranjuez (RESOLUCIÓN 787/2025)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c559-ingresos-percibidos-por-concepto-de-la-administracion-de-parques/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=559&o=c`, API `GET cuadro/559`).
