---
type: Dataset
title: PLANIMETRÍAS APROBADAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PLANIMETRÍAS APROBADAS SEGÚN MACRODISTRITO, 2010
  - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Planificación - Dirección de Desarrollo y
  Administración Territorial.'
resource: /nodes/c355-planimetrias-aprobadas-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c355-planimetrias-aprobadas-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PLANIMETRÍAS APROBADAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=355&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=355
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c355-planimetrias-aprobadas-segun-macrodistrito/datapackage.yaml
    sha256: 5c2e75c183c8c2b327c1d4602b12665fd5229250f3a94bb3651fc0ec3afd63c1
  distributions:
  - path: /nodes/c355-planimetrias-aprobadas-segun-macrodistrito/data.csv
    sha256: 41190aa1b0b95358197614085e8c9088a544cc2750770a009780d319c14f9a1c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PLANIMETRÍAS APROBADAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PLANIMETRÍAS APROBADAS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `355` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Desarrollo y Administración Territorial
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-04-15T12:55:28.734Z`
- **Registros extraídos:** 40 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c355-planimetrias-aprobadas-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c355-planimetrias-aprobadas-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La información corresponde a planimetrías que fueron procesadas con el RHAT
- Nota 2: En las gestiones 2012, 2016, 2018, 2019, 2020, 2021, 2022, 2023 no se aprobaron planimetrías en el marco del RHAT
- Nota 3: A partir de la gestión 2024, la información se presenta en un nuevo cuadro que integra de manera completa los instrumentos de administración territorial
- RHAT: Reglamento de Habilitación de Tierras para Usos Urbanos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c355-planimetrias-aprobadas-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=355&o=c`, API `GET cuadro/355`).
