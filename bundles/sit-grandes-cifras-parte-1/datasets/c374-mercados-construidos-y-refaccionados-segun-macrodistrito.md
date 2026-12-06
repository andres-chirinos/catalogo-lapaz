---
type: Dataset
title: MERCADOS CONSTRUIDOS Y REFACCIONADOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MERCADOS CONSTRUIDOS Y REFACCIONADOS POR GESTIÓN
  SEGÚN MACRODISTRITO, 2010 - 2021 (p) ((En número de mercados)). Fuente: Despacho Alcalde Municipal -
  Dirección Municipal de Gobernabilidad.'
resource: /nodes/c374-mercados-construidos-y-refaccionados-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c374-mercados-construidos-y-refaccionados-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de MERCADOS CONSTRUIDOS Y REFACCIONADOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=374&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=374
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c374-mercados-construidos-y-refaccionados-segun-macrodistrito/datapackage.yaml
    sha256: 0e6ade8a3fc0c514e3d12b70b532bb0b273d03af068d8023cca24097f39be7c9
  distributions:
  - path: /nodes/c374-mercados-construidos-y-refaccionados-segun-macrodistrito/data.csv
    sha256: 6b816cf65dd6d6a17e07a637f88cd4dd74b3e5716a45bbcdda64a2e6157f7265
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# MERCADOS CONSTRUIDOS Y REFACCIONADOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MERCADOS CONSTRUIDOS Y REFACCIONADOS POR GESTIÓN SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `374` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección Municipal de Gobernabilidad
- **Unidad de medida:** (En número de mercados)
- **Última actualización SIT:** `2026-09-07T21:32:47.454Z`
- **Registros extraídos:** 288 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c374-mercados-construidos-y-refaccionados-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c374-mercados-construidos-y-refaccionados-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Para la gestión 2019 no se realizó cambios en los mercados de la ciudad de La Paz

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c374-mercados-construidos-y-refaccionados-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=374&o=c`, API `GET cuadro/374`).
