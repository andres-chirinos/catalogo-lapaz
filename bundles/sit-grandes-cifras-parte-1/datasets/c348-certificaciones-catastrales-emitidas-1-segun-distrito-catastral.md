---
type: Dataset
title: CERTIFICACIONES CATASTRALES EMITIDAS (1) SEGÚN DISTRITO CATASTRAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CERTIFICACIONES CATASTRALES EMITIDAS (1) SEGÚN DISTRITO
  CATASTRAL, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Planificación - Autoridad
  Catastral Municipal.'
resource: /nodes/c348-certificaciones-catastrales-emitidas-1-segun-distrito-catastral/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c348-certificaciones-catastrales-emitidas-1-segun-distrito-catastral/datapackage.yaml
  title: Contrato Frictionless Data Package de CERTIFICACIONES CATASTRALES EMITIDAS (1) SEGÚN DISTRITO
    CATASTRAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=348&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=348
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c348-certificaciones-catastrales-emitidas-1-segun-distrito-catastral/datapackage.yaml
    sha256: 607f9e923cad501d0b697a84e18bedc0ec899e2c7873d4b5725cb77bc9dfdfdc
  distributions:
  - path: /nodes/c348-certificaciones-catastrales-emitidas-1-segun-distrito-catastral/data.csv
    sha256: 8c816a993ef9b99dc42d630bb0d35051ab057c879364c6150801ff3ecf108b6d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CERTIFICACIONES CATASTRALES EMITIDAS (1) SEGÚN DISTRITO CATASTRAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CERTIFICACIONES CATASTRALES EMITIDAS (1) SEGÚN DISTRITO CATASTRAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `348` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Autoridad Catastral Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T13:19:16.230Z`
- **Registros extraídos:** 672 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c348-certificaciones-catastrales-emitidas-1-segun-distrito-catastral/datapackage.yaml) y [`data.csv`](../nodes/c348-certificaciones-catastrales-emitidas-1-segun-distrito-catastral/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Se refieren a Certificaciones Catastrales unifamiliares, no incluyen duplicados, cambios de nombre ni re impresiones

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c348-certificaciones-catastrales-emitidas-1-segun-distrito-catastral/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=348&o=c`, API `GET cuadro/348`).
