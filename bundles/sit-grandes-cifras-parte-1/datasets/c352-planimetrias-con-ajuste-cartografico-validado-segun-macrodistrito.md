---
type: Dataset
title: PLANIMETRÍAS CON AJUSTE CARTOGRÁFICO VALIDADO SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PLANIMETRÍAS CON AJUSTE CARTOGRÁFICO VALIDADO, 2010
  - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Planificación - Dirección de Desarrollo y
  Administración Territorial.'
resource: /nodes/c352-planimetrias-con-ajuste-cartografico-validado-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c352-planimetrias-con-ajuste-cartografico-validado-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PLANIMETRÍAS CON AJUSTE CARTOGRÁFICO VALIDADO SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=352&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=352
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c352-planimetrias-con-ajuste-cartografico-validado-segun-macrodistrito/datapackage.yaml
    sha256: 5b1b4cffa1a224077b7a8f789c5abbdbc8d3a461dd659c659d0de205bf8239fa
  distributions:
  - path: /nodes/c352-planimetrias-con-ajuste-cartografico-validado-segun-macrodistrito/data.csv
    sha256: 743ccfecef24d20c85c2da185d7e587a16b85074ad39b5f37e21d1b4423ce88e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PLANIMETRÍAS CON AJUSTE CARTOGRÁFICO VALIDADO SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PLANIMETRÍAS CON AJUSTE CARTOGRÁFICO VALIDADO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `352` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-04-06T13:34:30.507Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c352-planimetrias-con-ajuste-cartografico-validado-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c352-planimetrias-con-ajuste-cartografico-validado-segun-macrodistrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c352-planimetrias-con-ajuste-cartografico-validado-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=352&o=c`, API `GET cuadro/352`).
