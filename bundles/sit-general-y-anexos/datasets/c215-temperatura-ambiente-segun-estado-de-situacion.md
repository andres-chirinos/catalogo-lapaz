---
type: Dataset
title: TEMPERATURA AMBIENTE SEGÚN ESTADO DE SITUACIÓN
description: 'MUNICIPIO DE LA PAZ: TEMPERATURA AMBIENTE SEGÚN ESTADO DE SITUACIÓN, 2010 - 2021 (p) ((En
  grados centígrados)). Fuente: Servicio Nacional de Meteorología e Hidrología - SENAMHI.'
resource: /nodes/c215-temperatura-ambiente-segun-estado-de-situacion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-1
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c215-temperatura-ambiente-segun-estado-de-situacion/datapackage.yaml
  title: Contrato Frictionless Data Package de TEMPERATURA AMBIENTE SEGÚN ESTADO DE SITUACIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=215&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=215
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c215-temperatura-ambiente-segun-estado-de-situacion/datapackage.yaml
    sha256: 3d046112a8a6b0aff3aeea44588dc0baea862362e808b2fbce22873a46f420e3
  distributions:
  - path: /nodes/c215-temperatura-ambiente-segun-estado-de-situacion/data.csv
    sha256: 2999a2f7ef632fa1f04369c0c057941a92a992865a41fb3e62e1b3f492c76a99
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# TEMPERATURA AMBIENTE SEGÚN ESTADO DE SITUACIÓN

MUNICIPIO DE LA PAZ: TEMPERATURA AMBIENTE SEGÚN ESTADO DE SITUACIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `215` (Capítulo 1: Aspectos Generales)
- **Fuente institucional:** Servicio Nacional de Meteorología e Hidrología - SENAMHI
- **Unidad de medida:** (En grados centígrados)
- **Última actualización SIT:** `2026-09-07T14:04:01.468Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c215-temperatura-ambiente-segun-estado-de-situacion/datapackage.yaml) y [`data.csv`](../nodes/c215-temperatura-ambiente-segun-estado-de-situacion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La información corresponde al Observatorio "San Calixto", estación metereológica del Servicio Nacional de Meteorología e Hidrología

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c215-temperatura-ambiente-segun-estado-de-situacion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=215&o=c`, API `GET cuadro/215`).
