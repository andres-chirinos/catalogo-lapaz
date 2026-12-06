---
type: Dataset
title: SEÑALIZACIÓN DE VÍAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SEÑALIZACIÓN DE VÍAS SEGÚN MACRODISTRITO, 2012 -
  2022 (p) ((En metros cuadrados)). Fuente: Secretaría Municipal de Infraestructura Pública - Dirección
  de Mantenimiento.'
resource: /nodes/c206-senalizacion-de-vias-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c206-senalizacion-de-vias-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de SEÑALIZACIÓN DE VÍAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=206&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=206
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c206-senalizacion-de-vias-segun-macrodistrito/datapackage.yaml
    sha256: 953ba618da843ad1987c59e6473fbd7718fbf773adf8e84d413fb875e60108d7
  distributions:
  - path: /nodes/c206-senalizacion-de-vias-segun-macrodistrito/data.csv
    sha256: 99ec28f0264bebd0b8a15a2e3e4f5d4a7ec3310a3ccd962cb14fe6aa9923a140
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2025-12-31'
---

# SEÑALIZACIÓN DE VÍAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SEÑALIZACIÓN DE VÍAS SEGÚN MACRODISTRITO, 2012 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `206` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (En metros cuadrados)
- **Última actualización SIT:** `2026-11-09T21:33:09.406Z`
- **Registros extraídos:** 98 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c206-senalizacion-de-vias-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c206-senalizacion-de-vias-segun-macrodistrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c206-senalizacion-de-vias-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=206&o=c`, API `GET cuadro/206`).
