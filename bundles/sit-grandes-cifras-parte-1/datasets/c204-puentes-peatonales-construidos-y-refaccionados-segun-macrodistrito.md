---
type: Dataset
title: PUENTES PEATONALES CONSTRUIDOS Y REFACCIONADOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PUENTES PEATONALES CONSTRUIDOS Y REFACCIONADOS SEGÚN
  MACRODISTRITO, 2010 - 2021 (p) ((En número de puentes)). Fuente: Secretaría Municipal de Infraestructura
  Pública.'
resource: /nodes/c204-puentes-peatonales-construidos-y-refaccionados-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c204-puentes-peatonales-construidos-y-refaccionados-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PUENTES PEATONALES CONSTRUIDOS Y REFACCIONADOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=204&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=204
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c204-puentes-peatonales-construidos-y-refaccionados-segun-macrodistrito/datapackage.yaml
    sha256: 92492794037493a9f59cb9974eb67aa15c78198f0ec151139c0dee6d5c447416
  distributions:
  - path: /nodes/c204-puentes-peatonales-construidos-y-refaccionados-segun-macrodistrito/data.csv
    sha256: 84d9d53ead4dd16222aa968354ababc3a7b2049a5bd08fe9ed81110a43341ad4
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PUENTES PEATONALES CONSTRUIDOS Y REFACCIONADOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PUENTES PEATONALES CONSTRUIDOS Y REFACCIONADOS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `204` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública
- **Unidad de medida:** (En número de puentes)
- **Última actualización SIT:** `2026-09-22T14:55:11.678Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c204-puentes-peatonales-construidos-y-refaccionados-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c204-puentes-peatonales-construidos-y-refaccionados-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Durante la gestión 2020 no se realizó la construcción ni refacción de puentes peatonales debido a la pandemia por COVID-19

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c204-puentes-peatonales-construidos-y-refaccionados-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=204&o=c`, API `GET cuadro/204`).
