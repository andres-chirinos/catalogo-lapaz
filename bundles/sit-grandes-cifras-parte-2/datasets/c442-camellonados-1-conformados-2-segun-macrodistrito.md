---
type: Dataset
title: CAMELLONADOS (1) CONFORMADOS (2) SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CAMELLONADOS (1) CONFORMADOS (2) SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades
  - Dirección de Reducción del Riesgo de Desastres.'
resource: /nodes/c442-camellonados-1-conformados-2-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c442-camellonados-1-conformados-2-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de CAMELLONADOS (1) CONFORMADOS (2) SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=442&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=442
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c442-camellonados-1-conformados-2-segun-macrodistrito/datapackage.yaml
    sha256: 4bfb015016e53cd7a91039bea3f4ac547dd9e7ae3ae893687856a7f184bc4ee4
  distributions:
  - path: /nodes/c442-camellonados-1-conformados-2-segun-macrodistrito/data.csv
    sha256: 9d0ee5f2c4a19cd515a594bb1c5873838cf0b847cfeed1b9f9a4fb7f4e8992d2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CAMELLONADOS (1) CONFORMADOS (2) SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CAMELLONADOS (1) CONFORMADOS (2) SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `442` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Resiliencia y Gestión de Vulnerabilidades - Dirección de Reducción del Riesgo de Desastres
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T16:27:25.557Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c442-camellonados-1-conformados-2-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c442-camellonados-1-conformados-2-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Camellonado: Medida de mitigación de erosión hídrica que consiste en el colocado de material azolvado proveniente del mismo lecho del río hacia los márgenes hidráulicos, con el fin de encauce, limpieza y protección de los sectores adyacentes
- (2) Nuevos y reconformados

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c442-camellonados-1-conformados-2-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=442&o=c`, API `GET cuadro/442`).
