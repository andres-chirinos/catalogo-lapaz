---
type: Dataset
title: JÓVENES QUE PARTICIPARON EN EVENTOS COLECTIVOS
description: 'JÓVENES QUE PARTICIPARON EN EVENTOS TRANSFORMADORES COLECTIVOS ((En número de personas)).
  Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral –Instituto
  de la Juventud.'
resource: /nodes/c618-jovenes-que-participaron-en-eventos-colectivos/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c618-jovenes-que-participaron-en-eventos-colectivos/datapackage.yaml
  title: Contrato Frictionless Data Package de JÓVENES QUE PARTICIPARON EN EVENTOS COLECTIVOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=618&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=618
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c618-jovenes-que-participaron-en-eventos-colectivos/datapackage.yaml
    sha256: e6cc84faebe487f92782359e5c05d1b670c6323efc2f3ca03b9abab3e77d2492
  distributions:
  - path: /nodes/c618-jovenes-que-participaron-en-eventos-colectivos/data.csv
    sha256: e52fa51e66ecec7e155cfcb0b7fbf95386c80f178de5a2108fdfe3858ee15f90
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2025-12-31'
---

# JÓVENES QUE PARTICIPARON EN EVENTOS COLECTIVOS

JÓVENES QUE PARTICIPARON EN EVENTOS TRANSFORMADORES COLECTIVOS.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `618` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral –Instituto de la Juventud
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-09-30T15:37:11.038Z`
- **Registros extraídos:** 25 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c618-jovenes-que-participaron-en-eventos-colectivos/datapackage.yaml) y [`data.csv`](../nodes/c618-jovenes-que-participaron-en-eventos-colectivos/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Por la diversidad de actividades realizadas y una mejor exposición desde la gestión 2021 se presenta el presente cuadro; sin embargo, para también se puede revisar el cuadro Nro. 3.06.03.01.10, JÓVENES QUE PARTICIPARON EN ACTIVIDADES MASIVAS

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c618-jovenes-que-participaron-en-eventos-colectivos/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=618&o=c`, API `GET cuadro/618`).
