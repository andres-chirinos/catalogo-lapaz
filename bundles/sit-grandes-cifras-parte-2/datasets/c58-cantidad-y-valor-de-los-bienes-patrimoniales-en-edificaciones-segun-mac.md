---
type: Dataset
title: CANTIDAD Y VALOR DE LOS BIENES PATRIMONIALES EN EDIFICACIONES SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD Y VALOR DE LOS BIENES PATRIMONIALES EN EDIFICACIONES
  SEGÚN MACRODISTRITO, 2010 - 2021 (p) ((En número de edificaciones y bolivianos)). Fuente: Secretaría
  Municipal de Administración y Finanzas - Dirección de Administración General.'
resource: /nodes/c58-cantidad-y-valor-de-los-bienes-patrimoniales-en-edificaciones-segun-mac/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c58-cantidad-y-valor-de-los-bienes-patrimoniales-en-edificaciones-segun-mac/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD Y VALOR DE LOS BIENES PATRIMONIALES EN EDIFICACIONES
    SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=58&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=58
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c58-cantidad-y-valor-de-los-bienes-patrimoniales-en-edificaciones-segun-mac/datapackage.yaml
    sha256: 53eee6357c680e3abd0ecf39fe0a98ace03dbe9726880c1e49ed486058280b61
  distributions:
  - path: /nodes/c58-cantidad-y-valor-de-los-bienes-patrimoniales-en-edificaciones-segun-mac/data.csv
    sha256: 49417277dd7f64ee7213d9fc71b16bab4d4e48a2adb7e2e94981dc4a2f7caf92
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD Y VALOR DE LOS BIENES PATRIMONIALES EN EDIFICACIONES SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD Y VALOR DE LOS BIENES PATRIMONIALES EN EDIFICACIONES SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `58` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y Finanzas - Dirección de Administración General
- **Unidad de medida:** (En número de edificaciones y bolivianos)
- **Última actualización SIT:** `2026-09-10T21:34:26.826Z`
- **Registros extraídos:** 288 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c58-cantidad-y-valor-de-los-bienes-patrimoniales-en-edificaciones-segun-mac/datapackage.yaml) y [`data.csv`](../nodes/c58-cantidad-y-valor-de-los-bienes-patrimoniales-en-edificaciones-segun-mac/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c58-cantidad-y-valor-de-los-bienes-patrimoniales-en-edificaciones-segun-mac/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=58&o=c`, API `GET cuadro/58`).
