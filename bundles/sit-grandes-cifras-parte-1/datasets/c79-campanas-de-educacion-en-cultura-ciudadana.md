---
type: Dataset
title: CAMPAÑAS DE EDUCACIÓN EN CULTURA CIUDADANA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CAMPAÑAS DE EDUCACIÓN EN CULTURA CIUDADANA, 2010
  - 2021 (p) ((En número)). Fuente: GAMLP - SIT.'
resource: /nodes/c79-campanas-de-educacion-en-cultura-ciudadana/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c79-campanas-de-educacion-en-cultura-ciudadana/datapackage.yaml
  title: Contrato Frictionless Data Package de CAMPAÑAS DE EDUCACIÓN EN CULTURA CIUDADANA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=79&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=79
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c79-campanas-de-educacion-en-cultura-ciudadana/datapackage.yaml
    sha256: 6a6756cae380846a6d51f99ed87b5b1f7a405d6582d783b46ae46ca5289d5087
  distributions:
  - path: /nodes/c79-campanas-de-educacion-en-cultura-ciudadana/data.csv
    sha256: fcdbb7330ad14cff7fcd440b9f2663b0f4561cdff6103fcffb3f2f184aa9b408
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CAMPAÑAS DE EDUCACIÓN EN CULTURA CIUDADANA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CAMPAÑAS DE EDUCACIÓN EN CULTURA CIUDADANA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `79` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** GAMLP - SIT
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-30T15:25:16.163Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c79-campanas-de-educacion-en-cultura-ciudadana/datapackage.yaml) y [`data.csv`](../nodes/c79-campanas-de-educacion-en-cultura-ciudadana/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La Unidad de Promoción y Difusión de Cultura Ciudadana de la Dirección de la Felicidad y Formación Ciudadana Integral cubrió las campañas de difusión del Programa Municipal de Educación Alimentaria Nutricional perteneciente a la Unidad de Alimentación Complementaria Escolar de la Dirección de Educación
- Nota 2: Antes llamada Dirección de Formación Ciudadana Integral luego fue definida como Dirección de la Felicidad y Formación Ciudadana Integral. A partir de la gestión 2021 con la nueva reestructuración del GAMLP la dirección se denomina Dirección de Formación Cultural y Fomento a la Ciudadanía
- (1) En la gestión 2023, no se realizó campañas de comunicación.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c79-campanas-de-educacion-en-cultura-ciudadana/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=79&o=c`, API `GET cuadro/79`).
