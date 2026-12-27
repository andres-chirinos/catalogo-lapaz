---
type: Dataset
title: RECAUDACIONES DEL CEMENTERIO GENERAL SEGÚN MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIONES DEL CEMENTERIO GENERAL SEGÚN MES, 2010
  - 2021 (p) ((En bolivianos)). Fuente: Entidad Descentralizada Municipal de Cementerios de La Paz.'
resource: /nodes/c32-recaudaciones-del-cementerio-general-segun-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c32-recaudaciones-del-cementerio-general-segun-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de RECAUDACIONES DEL CEMENTERIO GENERAL SEGÚN MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=32&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=32
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c32-recaudaciones-del-cementerio-general-segun-mes/datapackage.yaml
    sha256: ab058450b3712acf6c3427965b7762c56aa28ce3d8d87523a6e4ca059fa96c26
  distributions:
  - path: /nodes/c32-recaudaciones-del-cementerio-general-segun-mes/data.csv
    sha256: 291221e20ea41926e38291e4b75d7d05a415de46681a1fa4b5a741a2407c26be
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RECAUDACIONES DEL CEMENTERIO GENERAL SEGÚN MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIONES DEL CEMENTERIO GENERAL SEGÚN MES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `32` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal de Cementerios de La Paz
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-14T19:12:52.598Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c32-recaudaciones-del-cementerio-general-segun-mes/datapackage.yaml) y [`data.csv`](../nodes/c32-recaudaciones-del-cementerio-general-segun-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) A partir de 2019 las recaudaciones van a la cuenta de la Entidad Descentralizada y no a la cuenta única municipal

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c32-recaudaciones-del-cementerio-general-segun-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=32&o=c`, API `GET cuadro/32`).
