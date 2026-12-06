---
type: Dataset
title: CANTIDAD DE HIDRANTES SEGÚN MACRODISTRITO Y DISTRITO
description: 'MUNICIPIO DE LAPAZ: CANTIDAD DE HIDRANTES SEGÚN MACRODISTRITO Y DISTRITO, 2022 (p) ((En
  Cantidad)). Fuente: Empresa Pública Social de Agua y Saneamiento.'
resource: /nodes/c613-cantidad-de-hidrantes-segun-macrodistrito-y-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c613-cantidad-de-hidrantes-segun-macrodistrito-y-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE HIDRANTES SEGÚN MACRODISTRITO Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=613&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=613
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c613-cantidad-de-hidrantes-segun-macrodistrito-y-distrito/datapackage.yaml
    sha256: 9583507212ec9944468582ad686212bc45a8eb32437aa09b74b4d23025548cab
  distributions:
  - path: /nodes/c613-cantidad-de-hidrantes-segun-macrodistrito-y-distrito/data.csv
    sha256: 4894a2f2bef6c8d224a8e73ec8e9f8e8565d0fc47b3b19af3d19ddbd48b1ac3f
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2022-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE HIDRANTES SEGÚN MACRODISTRITO Y DISTRITO

MUNICIPIO DE LAPAZ: CANTIDAD DE HIDRANTES SEGÚN MACRODISTRITO Y DISTRITO, 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `613` (Capítulo 4: Anexos)
- **Fuente institucional:** Empresa Pública Social de Agua y Saneamiento
- **Unidad de medida:** (En Cantidad)
- **Última actualización SIT:** `2026-11-12T14:26:22.231Z`
- **Registros extraídos:** 28 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c613-cantidad-de-hidrantes-segun-macrodistrito-y-distrito/datapackage.yaml) y [`data.csv`](../nodes/c613-cantidad-de-hidrantes-segun-macrodistrito-y-distrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c613-cantidad-de-hidrantes-segun-macrodistrito-y-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=613&o=c`, API `GET cuadro/613`).
