---
type: Dataset
title: CANTIDAD DE DIRIGENTES VECINALES QUE PARTICIPARON EN AUDIENCIAS DISTRITALES SEGÚN MACRODISTRITO
  Y DISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE DIRIGENTES VECINALES QUE PARTICIPARON EN
  AUDIENCIAS DISTRITALES SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021(p) ((En número)). Fuente: Subalcaldías.'
resource: /nodes/c575-cantidad-de-dirigentes-vecinales-que-participaron-en-audiencias-distri/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c575-cantidad-de-dirigentes-vecinales-que-participaron-en-audiencias-distri/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE DIRIGENTES VECINALES QUE PARTICIPARON EN AUDIENCIAS
    DISTRITALES SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=575&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=575
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c575-cantidad-de-dirigentes-vecinales-que-participaron-en-audiencias-distri/datapackage.yaml
    sha256: 1c33a083ef5412f1285d75799b42cd254888b30a065e629a25f6f7040829b5a9
  distributions:
  - path: /nodes/c575-cantidad-de-dirigentes-vecinales-que-participaron-en-audiencias-distri/data.csv
    sha256: f93ddd15870f2c5381885177ef47acd5778c33b115e25169e56b3358991479f0
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE DIRIGENTES VECINALES QUE PARTICIPARON EN AUDIENCIAS DISTRITALES SEGÚN MACRODISTRITO Y DISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE DIRIGENTES VECINALES QUE PARTICIPARON EN AUDIENCIAS DISTRITALES SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021(p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `575` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Subalcaldías
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T21:08:47.201Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c575-cantidad-de-dirigentes-vecinales-que-participaron-en-audiencias-distri/datapackage.yaml) y [`data.csv`](../nodes/c575-cantidad-de-dirigentes-vecinales-que-participaron-en-audiencias-distri/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Las Audiencias Distritales se refieren a las reuniones de coordinación con vecinos y la presencia del Alcalde
- Nota 2: Durante la gestión 2019 no se realizaron audiencias distritales con el Alcalde debido a los conflictos de Octubre de 2019
- Nota 3: Durante la gestión 2020 no se realizaron audiencias distritales con el Alcalde debido a la pandemia por COVID-19

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c575-cantidad-de-dirigentes-vecinales-que-participaron-en-audiencias-distri/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=575&o=c`, API `GET cuadro/575`).
