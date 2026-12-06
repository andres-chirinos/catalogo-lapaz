---
type: Dataset
title: MICROPROGRAMA Y PERIÓDICO "LAS COSAS CLARAS PARA LA PAZ" EMITIDOS SEGÚN TIPO DE MEDIO DE COMUNICACIÓN
  Y MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MICROPROGRAMA Y PERIÓDICO "LAS COSAS CLARAS PARA
  LA PAZ" EMITIDOS SEGÚN TIPO DE MEDIO Y MES, 2010 - 2021 (p) ((En número)). Fuente: Despacho Alcalde
  Municipal - Dirección de Comunicación.'
resource: /nodes/c19-microprograma-y-periodico-las-cosas-claras-para-la-paz-emitidos-segun-t/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c19-microprograma-y-periodico-las-cosas-claras-para-la-paz-emitidos-segun-t/datapackage.yaml
  title: Contrato Frictionless Data Package de MICROPROGRAMA Y PERIÓDICO "LAS COSAS CLARAS PARA LA PAZ"
    EMITIDOS SEGÚN TIPO DE MEDIO DE COMUNICACIÓN Y MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=19&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=19
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c19-microprograma-y-periodico-las-cosas-claras-para-la-paz-emitidos-segun-t/datapackage.yaml
    sha256: 2e980513e901fba9e9064168a8a1c76279a783a649ed35a4f91b3058c794f321
  distributions:
  - path: /nodes/c19-microprograma-y-periodico-las-cosas-claras-para-la-paz-emitidos-segun-t/data.csv
    sha256: 9d9c48095ace113a3a3205b2eac33c94c6e2a346642d643033ae5295c555012b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# MICROPROGRAMA Y PERIÓDICO "LAS COSAS CLARAS PARA LA PAZ" EMITIDOS SEGÚN TIPO DE MEDIO DE COMUNICACIÓN Y MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MICROPROGRAMA Y PERIÓDICO "LAS COSAS CLARAS PARA LA PAZ" EMITIDOS SEGÚN TIPO DE MEDIO Y MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `19` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección de Comunicación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-21T21:03:03.311Z`
- **Registros extraídos:** 36 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c19-microprograma-y-periodico-las-cosas-claras-para-la-paz-emitidos-segun-t/datapackage.yaml) y [`data.csv`](../nodes/c19-microprograma-y-periodico-las-cosas-claras-para-la-paz-emitidos-segun-t/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El Microprograma y Periódico "Las Cosas Claras Para La Paz", implementó a partir de la gestión 2015 el formato de Prensa
- Nota 2: El Microprograma y Periódico "Las Cosas Claras Para La Paz" dejó de emitirse desde mayo de 2021 debido al cambio de Gestión Municipal
- (1): Los datos presentados para la gestión 2015, corresponden al periodo 31 de mayo - 31 de diciembre 2015. No se cuenta con registro alguno de la gestión en el periodo de transición municipal
- (2) Las Cosas Claras Para La Paz formato periódico circulo en 3 números en el mes de marzo posteriormente dejo de circular debido a la pandemia por la COVID-19
- (3) El microprograma y periódico "LAS COSAS CLARAS PARA LA PAZ" se emitió en radio y televisión solamente en el mes de enero debido al cambio de Gestión Municipal
- s.d.: Sin dato
- n.c.: No corresponde

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c19-microprograma-y-periodico-las-cosas-claras-para-la-paz-emitidos-segun-t/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=19&o=c`, API `GET cuadro/19`).
