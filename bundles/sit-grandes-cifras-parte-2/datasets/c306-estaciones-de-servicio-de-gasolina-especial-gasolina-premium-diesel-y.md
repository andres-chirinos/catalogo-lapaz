---
type: Dataset
title: ESTACIONES DE SERVICIO DE GASOLINA ESPECIAL, GASOLINA PREMIUM, DIÉSEL Y GAS NATURAL VEHICULAR
description: 'MUNICIPIO DE LA PAZ: ESTACIONES DE SERVICIO DE GASOLINA ESPECIAL, GASOLINA PREMIUM, DIÉSEL
  Y GAS NATURAL VEHICULAR, 2021 (p) ((En número de estaciones)). Fuente: Agencia Nacional de Hidrocarburos
  - Dirección de Planificación y Estadística.'
resource: /nodes/c306-estaciones-de-servicio-de-gasolina-especial-gasolina-premium-diesel-y/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c306-estaciones-de-servicio-de-gasolina-especial-gasolina-premium-diesel-y/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTACIONES DE SERVICIO DE GASOLINA ESPECIAL, GASOLINA PREMIUM,
    DIÉSEL Y GAS NATURAL VEHICULAR
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=306&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=306
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c306-estaciones-de-servicio-de-gasolina-especial-gasolina-premium-diesel-y/datapackage.yaml
    sha256: b9140ba1758cf3ab38408fd789bf97259d2be44c1db247d0306b9238d5532bcb
  distributions:
  - path: /nodes/c306-estaciones-de-servicio-de-gasolina-especial-gasolina-premium-diesel-y/data.csv
    sha256: 5d2e4c41c768b4c8874dc7ea18f69e9383bf5407638e2d4934f01d054571440b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# ESTACIONES DE SERVICIO DE GASOLINA ESPECIAL, GASOLINA PREMIUM, DIÉSEL Y GAS NATURAL VEHICULAR

MUNICIPIO DE LA PAZ: ESTACIONES DE SERVICIO DE GASOLINA ESPECIAL, GASOLINA PREMIUM, DIÉSEL Y GAS NATURAL VEHICULAR, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `306` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Agencia Nacional de Hidrocarburos - Dirección de Planificación y Estadística
- **Unidad de medida:** (En número de estaciones)
- **Última actualización SIT:** `2026-09-10T21:04:03.005Z`
- **Registros extraídos:** 61 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c306-estaciones-de-servicio-de-gasolina-especial-gasolina-premium-diesel-y/datapackage.yaml) y [`data.csv`](../nodes/c306-estaciones-de-servicio-de-gasolina-especial-gasolina-premium-diesel-y/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Para la gestión 2022 , 2023, 2024 la Agencia Nacional de Hidrocarburos no remitió la información solicitada, como fuente primaria de información, para la elaboración del presente cuadro
- GNV: Gas Natural Vehicular
- EESS: Estación de servicio

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c306-estaciones-de-servicio-de-gasolina-especial-gasolina-premium-diesel-y/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=306&o=c`, API `GET cuadro/306`).
