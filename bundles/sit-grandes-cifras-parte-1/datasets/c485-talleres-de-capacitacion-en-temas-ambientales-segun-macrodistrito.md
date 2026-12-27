---
type: Dataset
title: TALLERES DE CAPACITACIÓN EN TEMAS AMBIENTALES SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TALLERES DE CAPACITACIÓN EN TEMAS AMBIENTALES SEGÚN
  MACRODISTRITO, 2010 - 2021 (p) ((En número)). Fuente: Autoridad Ambiental Municipal.'
resource: /nodes/c485-talleres-de-capacitacion-en-temas-ambientales-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c485-talleres-de-capacitacion-en-temas-ambientales-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de TALLERES DE CAPACITACIÓN EN TEMAS AMBIENTALES SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=485&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=485
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c485-talleres-de-capacitacion-en-temas-ambientales-segun-macrodistrito/datapackage.yaml
    sha256: 4b344bb386731cf7c7d5977a8e2216eb53aacdd320019cfbfe1c159f076ac2ff
  distributions:
  - path: /nodes/c485-talleres-de-capacitacion-en-temas-ambientales-segun-macrodistrito/data.csv
    sha256: 18931948cda8bb1b6c818f310e7c0be7460f35e6a3b01a58daca1622677ad29d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# TALLERES DE CAPACITACIÓN EN TEMAS AMBIENTALES SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TALLERES DE CAPACITACIÓN EN TEMAS AMBIENTALES SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `485` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T20:38:04.433Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c485-talleres-de-capacitacion-en-temas-ambientales-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c485-talleres-de-capacitacion-en-temas-ambientales-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Los talleres de capacitación son llevados a cabo en Unidades Educativas, cuarteles, regimientos y/o batallones de policía
- Nota 2: En la gestión 2020, debido a la emergencia sanitaria, no se contó con muchas actividades de capacitación sobre la temática ambiental

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c485-talleres-de-capacitacion-en-temas-ambientales-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=485&o=c`, API `GET cuadro/485`).
