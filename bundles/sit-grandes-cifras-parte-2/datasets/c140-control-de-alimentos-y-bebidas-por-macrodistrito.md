---
type: Dataset
title: CONTROL DE ALIMENTOS Y BEBIDAS POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONTROL DE ALIMENTOS Y BEBIDAS POR MACRODISTRITOS,
  2012 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección de Salud
  y Deportes.'
resource: /nodes/c140-control-de-alimentos-y-bebidas-por-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c140-control-de-alimentos-y-bebidas-por-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de CONTROL DE ALIMENTOS Y BEBIDAS POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=140&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=140
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c140-control-de-alimentos-y-bebidas-por-macrodistrito/datapackage.yaml
    sha256: ca2ca8b64278d1657a980a6470954e5540b844f73040048e5dda64c2220c17e2
  distributions:
  - path: /nodes/c140-control-de-alimentos-y-bebidas-por-macrodistrito/data.csv
    sha256: 349c444e141392d6bb99e2c3767eebb7b039b3e63a0ffc9c7dd234afd38251eb
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2025-12-31'
---

# CONTROL DE ALIMENTOS Y BEBIDAS POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONTROL DE ALIMENTOS Y BEBIDAS POR MACRODISTRITOS, 2012 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `140` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-05-21T14:11:48.155Z`
- **Registros extraídos:** 280 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c140-control-de-alimentos-y-bebidas-por-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c140-control-de-alimentos-y-bebidas-por-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- la informacion brindada se presenta preliminarmente

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c140-control-de-alimentos-y-bebidas-por-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=140&o=c`, API `GET cuadro/140`).
