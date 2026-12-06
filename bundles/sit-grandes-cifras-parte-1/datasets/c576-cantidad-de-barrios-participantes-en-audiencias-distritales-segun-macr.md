---
type: Dataset
title: CANTIDAD DE BARRIOS PARTICIPANTES EN AUDIENCIAS DISTRITALES SEGÚN MACRODISTRITO Y DISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE BARRIOS PARTICIPANTES EN AUDIENCIAS DISTRITALES
  SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021 (p) ((En número)). Fuente: Subalcaldías.'
resource: /nodes/c576-cantidad-de-barrios-participantes-en-audiencias-distritales-segun-macr/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c576-cantidad-de-barrios-participantes-en-audiencias-distritales-segun-macr/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE BARRIOS PARTICIPANTES EN AUDIENCIAS DISTRITALES
    SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=576&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=576
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c576-cantidad-de-barrios-participantes-en-audiencias-distritales-segun-macr/datapackage.yaml
    sha256: 712a9a9b1a87d039f126fa7c444f37aa05685c1f4f7523caa09284638a80a886
  distributions:
  - path: /nodes/c576-cantidad-de-barrios-participantes-en-audiencias-distritales-segun-macr/data.csv
    sha256: 8bd6077da73401f5c35c2a9b1b2e65eb9a29bee9cb563be10d2461995c824d3a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE BARRIOS PARTICIPANTES EN AUDIENCIAS DISTRITALES SEGÚN MACRODISTRITO Y DISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE BARRIOS PARTICIPANTES EN AUDIENCIAS DISTRITALES SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `576` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Subalcaldías
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T21:08:50.505Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c576-cantidad-de-barrios-participantes-en-audiencias-distritales-segun-macr/datapackage.yaml) y [`data.csv`](../nodes/c576-cantidad-de-barrios-participantes-en-audiencias-distritales-segun-macr/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Las Audiencias Distritales se refieren a las reuniones de coordinación con vecinos y la presencia del Alcalde
- Nota 2: Durante la gestión 2019 no se realizaron audiencias distritales con el Alcalde debido a los conflictos de Octubre de 2019
- Nota 3: Durante la gestión 2020 no se realizaron audiencias distritales con el Alcalde debido a la pandemia por COVID-19
- (1) En la gestión 2010 se realizó una audiencia ciudadana con el Pleno del Concejo Municipal

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c576-cantidad-de-barrios-participantes-en-audiencias-distritales-segun-macr/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=576&o=c`, API `GET cuadro/576`).
