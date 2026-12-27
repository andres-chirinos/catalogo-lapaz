---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN PROMOCIÓN DE LA CULTURA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN PROMOCIÓN DE
  LA CULTURA, 2010 - 2021 (p) ((En bolivianos)). Fuente: Secretaría Municipal de Planificación - Dirección
  de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal.'
resource: /nodes/c321-inversion-programada-y-ejecutada-en-promocion-de-la-cultura/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c321-inversion-programada-y-ejecutada-en-promocion-de-la-cultura/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN PROMOCIÓN DE LA CULTURA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=321&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=321
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c321-inversion-programada-y-ejecutada-en-promocion-de-la-cultura/datapackage.yaml
    sha256: b3c845bb0e23e3560120ac566e4a42bd13a442d04127ceb58d6498b63f0686da
  distributions:
  - path: /nodes/c321-inversion-programada-y-ejecutada-en-promocion-de-la-cultura/data.csv
    sha256: bb4af1d55bf6434952d7f8954e85e18bcade123d0ce1b563198edec9fa3ca287
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN PROMOCIÓN DE LA CULTURA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN PROMOCIÓN DE LA CULTURA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `321` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Línea Base Histórica de Inversión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-11-12T22:12:47.508Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c321-inversion-programada-y-ejecutada-en-promocion-de-la-cultura/datapackage.yaml) y [`data.csv`](../nodes/c321-inversion-programada-y-ejecutada-en-promocion-de-la-cultura/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c321-inversion-programada-y-ejecutada-en-promocion-de-la-cultura/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=321&o=c`, API `GET cuadro/321`).
