---
type: Dataset
title: CONSUMO Y PAGO POR TIPO DE COMBUSTIBLE
description: 'CONSUMO Y PAGO POR TIPO DE COMBUSTIBLE ((En litros y bolivianos)). Fuente: Secretaría Municipal
  de Administración y Finanzas - Dirección de Administración General.'
resource: /nodes/c61-consumo-y-pago-por-tipo-de-combustible/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c61-consumo-y-pago-por-tipo-de-combustible/datapackage.yaml
  title: Contrato Frictionless Data Package de CONSUMO Y PAGO POR TIPO DE COMBUSTIBLE
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=61&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=61
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c61-consumo-y-pago-por-tipo-de-combustible/datapackage.yaml
    sha256: 5aae934d3f774bc8eff70f5a383a14be3af90f63dd85b1a4edf2017ae2846a73
  distributions:
  - path: /nodes/c61-consumo-y-pago-por-tipo-de-combustible/data.csv
    sha256: ef32de447da150568195db78e16d1d0f139816d7f9408a3b61240589f58e447f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2025-12-31'
---

# CONSUMO Y PAGO POR TIPO DE COMBUSTIBLE

CONSUMO Y PAGO POR TIPO DE COMBUSTIBLE.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `61` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y Finanzas - Dirección de Administración General
- **Unidad de medida:** (En litros y bolivianos)
- **Última actualización SIT:** `2026-09-09T21:17:50.615Z`
- **Registros extraídos:** 672 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c61-consumo-y-pago-por-tipo-de-combustible/datapackage.yaml) y [`data.csv`](../nodes/c61-consumo-y-pago-por-tipo-de-combustible/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Desde la gestión 2012 la empresa que provee combustible al Gobierno Autónomo Municipal de La Paz es la empresa Volcán S.R.L.
- S.R.L.: Sociedad de Responsabilidad Limitada
- Lts: Litros
- Bs: Bolivianos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c61-consumo-y-pago-por-tipo-de-combustible/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=61&o=c`, API `GET cuadro/61`).
