---
type: Dataset
title: CANTIDAD Y VALOR DE LOS BIENES PATRIMONIALES EN TERRENOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD Y VALOR DE LOS BIENES PATRIMONIALES EN TERRENOS
  SEGÚN MACRODISTRITOS, 2010 - 2021 (p) ((En número de terrenos y bolivianos)). Fuente: Secretaría Municipal
  de Administración y Finanzas - Dirección de Administración General.'
resource: /nodes/c57-cantidad-y-valor-de-los-bienes-patrimoniales-en-terrenos-segun-macrodis/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c57-cantidad-y-valor-de-los-bienes-patrimoniales-en-terrenos-segun-macrodis/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD Y VALOR DE LOS BIENES PATRIMONIALES EN TERRENOS
    SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=57&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=57
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c57-cantidad-y-valor-de-los-bienes-patrimoniales-en-terrenos-segun-macrodis/datapackage.yaml
    sha256: ab8f3bb88581fb7218662b2f3dd4756415b929088dcff54d8737dcfc3737e024
  distributions:
  - path: /nodes/c57-cantidad-y-valor-de-los-bienes-patrimoniales-en-terrenos-segun-macrodis/data.csv
    sha256: 1568f5970350e1f78ae9a4bc21e0272db0a178e72f58fe9fafa899a2e86c2f1e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD Y VALOR DE LOS BIENES PATRIMONIALES EN TERRENOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD Y VALOR DE LOS BIENES PATRIMONIALES EN TERRENOS SEGÚN MACRODISTRITOS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `57` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y Finanzas - Dirección de Administración General
- **Unidad de medida:** (En número de terrenos y bolivianos)
- **Última actualización SIT:** `2026-09-10T21:33:58.433Z`
- **Registros extraídos:** 288 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c57-cantidad-y-valor-de-los-bienes-patrimoniales-en-terrenos-segun-macrodis/datapackage.yaml) y [`data.csv`](../nodes/c57-cantidad-y-valor-de-los-bienes-patrimoniales-en-terrenos-segun-macrodis/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c57-cantidad-y-valor-de-los-bienes-patrimoniales-en-terrenos-segun-macrodis/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=57&o=c`, API `GET cuadro/57`).
