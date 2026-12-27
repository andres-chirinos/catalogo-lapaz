---
type: Dataset
title: INGRESOS DE VIAJEROS A ESTABLECIMIENTOS DE HOSPEDAJE, SEGÚN CIUDAD Y TIPO DE VIAJERO
description: 'DEPARTAMENTO DE LA PAZ: INGRESOS DE VIAJEROS A ESTABLECIMIENTOS DE HOSPEDAJE, SEGÚN CIUDAD
  Y TIPO DE VIAJERO, 2010 - 2021 (p) (( En número de viajeros)). Fuente: Instituto Nacional de Estadística
  - Viceministerio de Turismo.'
resource: /nodes/c335-ingresos-de-viajeros-a-establecimientos-de-hospedaje-segun-ciudad-y-ti/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c335-ingresos-de-viajeros-a-establecimientos-de-hospedaje-segun-ciudad-y-ti/datapackage.yaml
  title: Contrato Frictionless Data Package de INGRESOS DE VIAJEROS A ESTABLECIMIENTOS DE HOSPEDAJE, SEGÚN
    CIUDAD Y TIPO DE VIAJERO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=335&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=335
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c335-ingresos-de-viajeros-a-establecimientos-de-hospedaje-segun-ciudad-y-ti/datapackage.yaml
    sha256: 4407742467e110dbdd27e48133eec55c2b1a53f9b444320d430e4b2e084192af
  distributions:
  - path: /nodes/c335-ingresos-de-viajeros-a-establecimientos-de-hospedaje-segun-ciudad-y-ti/data.csv
    sha256: 5e3f68520b0a279d8b2448564524a605b77cea7cae9438cca528627afc05abf2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INGRESOS DE VIAJEROS A ESTABLECIMIENTOS DE HOSPEDAJE, SEGÚN CIUDAD Y TIPO DE VIAJERO

DEPARTAMENTO DE LA PAZ: INGRESOS DE VIAJEROS A ESTABLECIMIENTOS DE HOSPEDAJE, SEGÚN CIUDAD Y TIPO DE VIAJERO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `335` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Instituto Nacional de Estadística - Viceministerio de Turismo
- **Unidad de medida:** ( En número de viajeros)
- **Última actualización SIT:** `2026-11-13T19:33:42.250Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c335-ingresos-de-viajeros-a-establecimientos-de-hospedaje-segun-ciudad-y-ti/datapackage.yaml) y [`data.csv`](../nodes/c335-ingresos-de-viajeros-a-establecimientos-de-hospedaje-segun-ciudad-y-ti/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c335-ingresos-de-viajeros-a-establecimientos-de-hospedaje-segun-ciudad-y-ti/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=335&o=c`, API `GET cuadro/335`).
