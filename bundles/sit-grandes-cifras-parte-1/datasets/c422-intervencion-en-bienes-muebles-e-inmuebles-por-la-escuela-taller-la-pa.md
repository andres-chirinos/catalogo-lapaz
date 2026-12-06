---
type: Dataset
title: INTERVENCIÓN EN BIENES MUEBLES E INMUEBLES POR LA ESCUELA TALLER LA PAZ
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INTERVENCIÓN EN BIENES MUEBLES E INMUEBLES POR LA
  ESCUELA TALLER LA PAZ, 2010 - 2021 (p) ((En número de intervenciones)). Fuente: Secretaría Municipal
  de Culturas - Dirección de Formación Cultural y Fomento a la Ciudadanía.'
resource: /nodes/c422-intervencion-en-bienes-muebles-e-inmuebles-por-la-escuela-taller-la-pa/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c422-intervencion-en-bienes-muebles-e-inmuebles-por-la-escuela-taller-la-pa/datapackage.yaml
  title: Contrato Frictionless Data Package de INTERVENCIÓN EN BIENES MUEBLES E INMUEBLES POR LA ESCUELA
    TALLER LA PAZ
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=422&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=422
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c422-intervencion-en-bienes-muebles-e-inmuebles-por-la-escuela-taller-la-pa/datapackage.yaml
    sha256: 7eb4aac39a9703a2d9748afb31f6d8d7a9455a28bc1049593633424950737ca0
  distributions:
  - path: /nodes/c422-intervencion-en-bienes-muebles-e-inmuebles-por-la-escuela-taller-la-pa/data.csv
    sha256: e9443f98451d82ddd4408f3d6232904eb7c14ef569f0ae665cc647f5e2ab7dd4
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INTERVENCIÓN EN BIENES MUEBLES E INMUEBLES POR LA ESCUELA TALLER LA PAZ

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INTERVENCIÓN EN BIENES MUEBLES E INMUEBLES POR LA ESCUELA TALLER LA PAZ, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `422` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Formación Cultural y Fomento a la Ciudadanía
- **Unidad de medida:** (En número de intervenciones)
- **Última actualización SIT:** `2026-10-06T20:19:59.568Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c422-intervencion-en-bienes-muebles-e-inmuebles-por-la-escuela-taller-la-pa/datapackage.yaml) y [`data.csv`](../nodes/c422-intervencion-en-bienes-muebles-e-inmuebles-por-la-escuela-taller-la-pa/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Intervención patrimonial: acciones de restauración, conservación, renovación y puesta en valor tendiente a lograr la conservación del patrimonio mueble e inmueble.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c422-intervencion-en-bienes-muebles-e-inmuebles-por-la-escuela-taller-la-pa/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=422&o=c`, API `GET cuadro/422`).
