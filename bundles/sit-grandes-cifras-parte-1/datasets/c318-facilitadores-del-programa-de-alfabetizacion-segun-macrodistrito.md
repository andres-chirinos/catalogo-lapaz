---
type: Dataset
title: FACILITADORES DEL PROGRAMA DE ALFABETIZACIÓN SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: FACILITADORES DEL PROGRAMA DE ALFABETIZACIÓN SEGÚN
  MACRODISTRITO, 2010 - 2016 ((En número de personas)). Fuente: Secretaría Municipal de Educación y Desarrollo
  Social - Dirección de Educación.'
resource: /nodes/c318-facilitadores-del-programa-de-alfabetizacion-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c318-facilitadores-del-programa-de-alfabetizacion-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de FACILITADORES DEL PROGRAMA DE ALFABETIZACIÓN SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=318&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=318
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c318-facilitadores-del-programa-de-alfabetizacion-segun-macrodistrito/datapackage.yaml
    sha256: 0598ae59101d6e8417e7acafc1c5fcee48b7633802422051ddc6eec90a27348e
  distributions:
  - path: /nodes/c318-facilitadores-del-programa-de-alfabetizacion-segun-macrodistrito/data.csv
    sha256: 8666498cb0e197ce5af77cfda7a1b7cafb84606970de243e6dcf67eb7100a3be
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2016-12-31'
---

# FACILITADORES DEL PROGRAMA DE ALFABETIZACIÓN SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: FACILITADORES DEL PROGRAMA DE ALFABETIZACIÓN SEGÚN MACRODISTRITO, 2010 - 2016.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `318` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Educación y Desarrollo Social - Dirección de Educación
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2023-07-12T15:38:23.386Z`
- **Registros extraídos:** 63 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c318-facilitadores-del-programa-de-alfabetizacion-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c318-facilitadores-del-programa-de-alfabetizacion-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Este proyecto se implementó hasta la gestión 2016

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c318-facilitadores-del-programa-de-alfabetizacion-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=318&o=c`, API `GET cuadro/318`).
