---
type: Dataset
title: MAUSOLEOS REFACCIONADOS EN EL CEMENTERIO GENERAL (1)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MAUSOLEOS REFACCIONADOS EN EL CEMENTERIO GENERAL,
  2010 - 2021 (p) ((En número)). Fuente: Entidad Descentralizada Municipal de Cementerios de La Paz.'
resource: /nodes/c31-mausoleos-refaccionados-en-el-cementerio-general-1/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c31-mausoleos-refaccionados-en-el-cementerio-general-1/datapackage.yaml
  title: Contrato Frictionless Data Package de MAUSOLEOS REFACCIONADOS EN EL CEMENTERIO GENERAL (1)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=31&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=31
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c31-mausoleos-refaccionados-en-el-cementerio-general-1/datapackage.yaml
    sha256: 0059b860ef0b9f8995ea9ff22e13ca37f933704a6a44430b9e0b6278b45fecd2
  distributions:
  - path: /nodes/c31-mausoleos-refaccionados-en-el-cementerio-general-1/data.csv
    sha256: e46cf730848468d07f35ae9550ca276766fabbedc3c275ddc90c12720ab5bcf4
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# MAUSOLEOS REFACCIONADOS EN EL CEMENTERIO GENERAL (1)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: MAUSOLEOS REFACCIONADOS EN EL CEMENTERIO GENERAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `31` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal de Cementerios de La Paz
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-14T19:34:39.418Z`
- **Registros extraídos:** 16 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c31-mausoleos-refaccionados-en-el-cementerio-general-1/datapackage.yaml) y [`data.csv`](../nodes/c31-mausoleos-refaccionados-en-el-cementerio-general-1/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Entre los Mausoleos Refaccionados en el Cementerio General se encuentran tanto Mausoleos Institucionales, Familiares, Pabellones con Sepulturas Temporales y Perpetuas y Mausoleos Patrimoniales

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c31-mausoleos-refaccionados-en-el-cementerio-general-1/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=31&o=c`, API `GET cuadro/31`).
