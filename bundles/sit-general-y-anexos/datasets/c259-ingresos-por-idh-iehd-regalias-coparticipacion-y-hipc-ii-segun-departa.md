---
type: Dataset
title: INGRESOS POR IDH, IEHD, REGALÍAS, COPARTICIPACIÓN Y HIPC II SEGÚN DEPARTAMENTO
description: 'BOLIVIA: INGRESOS POR IDH, IEHD, REGALÍAS, COPARTICIPACIÓN Y HIPC II SEGÚN DEPARTAMENTO,
  2010 - 2020 ((En millones de bolivianos)). Fuente: Ministerio de Economía y Finanzas Públicas.'
resource: /nodes/c259-ingresos-por-idh-iehd-regalias-coparticipacion-y-hipc-ii-segun-departa/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c259-ingresos-por-idh-iehd-regalias-coparticipacion-y-hipc-ii-segun-departa/datapackage.yaml
  title: Contrato Frictionless Data Package de INGRESOS POR IDH, IEHD, REGALÍAS, COPARTICIPACIÓN Y HIPC
    II SEGÚN DEPARTAMENTO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=259&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=259
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c259-ingresos-por-idh-iehd-regalias-coparticipacion-y-hipc-ii-segun-departa/datapackage.yaml
    sha256: 07f6d4397ffac23528e2a99fcd21100383f6bdf568a462a20ca5830d18edb926
  distributions:
  - path: /nodes/c259-ingresos-por-idh-iehd-regalias-coparticipacion-y-hipc-ii-segun-departa/data.csv
    sha256: e253b28e260c885436568a3483123770083b347d4c458f74d1f4a0573b9149ef
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2023-12-31'
---

# INGRESOS POR IDH, IEHD, REGALÍAS, COPARTICIPACIÓN Y HIPC II SEGÚN DEPARTAMENTO

BOLIVIA: INGRESOS POR IDH, IEHD, REGALÍAS, COPARTICIPACIÓN Y HIPC II SEGÚN DEPARTAMENTO, 2010 - 2020.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `259` (Capítulo 2: Información General)
- **Fuente institucional:** Ministerio de Economía y Finanzas Públicas
- **Unidad de medida:** (En millones de bolivianos)
- **Última actualización SIT:** `2024-09-24T20:39:46.923Z`
- **Registros extraídos:** 126 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c259-ingresos-por-idh-iehd-regalias-coparticipacion-y-hipc-ii-segun-departa/datapackage.yaml) y [`data.csv`](../nodes/c259-ingresos-por-idh-iehd-regalias-coparticipacion-y-hipc-ii-segun-departa/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- IDH: Impuesto Directo a los Hidrocarburos
- IEHD: Impuesto Especial a los Hidrocarburos y sus Derivados
- HIPC: Heavily Indebted Poor Countries

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c259-ingresos-por-idh-iehd-regalias-coparticipacion-y-hipc-ii-segun-departa/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=259&o=c`, API `GET cuadro/259`).
