---
type: Dataset
title: INMUEBLES MUNICIPALES REGISTRADOS SEGÚN DISTRITO CATASTRAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INMUEBLES MUNICIPALES REGISTRADOS SEGÚN DISTRITO
  CATASTRAL, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Planificación - Dirección
  de Desarrollo y Administración Territorial.'
resource: /nodes/c295-inmuebles-municipales-registrados-segun-distrito-catastral/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c295-inmuebles-municipales-registrados-segun-distrito-catastral/datapackage.yaml
  title: Contrato Frictionless Data Package de INMUEBLES MUNICIPALES REGISTRADOS SEGÚN DISTRITO CATASTRAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=295&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=295
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c295-inmuebles-municipales-registrados-segun-distrito-catastral/datapackage.yaml
    sha256: de3f8cc8f989b8319107e98ae83d8a8dabd158052bfb1daa52a6a8c49baadad7
  distributions:
  - path: /nodes/c295-inmuebles-municipales-registrados-segun-distrito-catastral/data.csv
    sha256: 51dc30de949d96ddd7eb08648ce70045602ed164684f7d2fce108fa19c8a9926
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INMUEBLES MUNICIPALES REGISTRADOS SEGÚN DISTRITO CATASTRAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INMUEBLES MUNICIPALES REGISTRADOS SEGÚN DISTRITO CATASTRAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `295` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-13T21:13:44.833Z`
- **Registros extraídos:** 672 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c295-inmuebles-municipales-registrados-segun-distrito-catastral/datapackage.yaml) y [`data.csv`](../nodes/c295-inmuebles-municipales-registrados-segun-distrito-catastral/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c295-inmuebles-municipales-registrados-segun-distrito-catastral/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=295&o=c`, API `GET cuadro/295`).
