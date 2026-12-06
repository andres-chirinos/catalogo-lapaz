---
type: Dataset
title: ACTIVOS FIJOS SEGÚN TIPO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVOS FIJOS SEGÚN TIPO, 2010 - 2021 (p) ((En número
  de bienes y bolivianos)). Fuente: Secretaría Municipal de Administración y Finanzas - Dirección de Administración
  General.'
resource: /nodes/c55-activos-fijos-segun-tipo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c55-activos-fijos-segun-tipo/datapackage.yaml
  title: Contrato Frictionless Data Package de ACTIVOS FIJOS SEGÚN TIPO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=55&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=55
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c55-activos-fijos-segun-tipo/datapackage.yaml
    sha256: 3010f60267e9ad52c104cb8b38e93ab7f02e30044b65120b65f73ca07d392712
  distributions:
  - path: /nodes/c55-activos-fijos-segun-tipo/data.csv
    sha256: 019707b7941a74854a751722255c2fe17fc2acf73cbdd5e2efc5184fa5ed71f9
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ACTIVOS FIJOS SEGÚN TIPO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVOS FIJOS SEGÚN TIPO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `55` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y Finanzas - Dirección de Administración General
- **Unidad de medida:** (En número de bienes y bolivianos)
- **Última actualización SIT:** `2026-09-09T22:29:34.657Z`
- **Registros extraídos:** 288 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c55-activos-fijos-segun-tipo/datapackage.yaml) y [`data.csv`](../nodes/c55-activos-fijos-segun-tipo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Se entienden por activos fijos intangibles a aquellos activos no cuantificables físicamente, pero que producen o pueden producir un beneficio, cuya vida es superior a un año a partir del momento que les dio origen, como software y licencias que adquiere el Gobierno Autónomo Municipal de La Paz

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c55-activos-fijos-segun-tipo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=55&o=c`, API `GET cuadro/55`).
