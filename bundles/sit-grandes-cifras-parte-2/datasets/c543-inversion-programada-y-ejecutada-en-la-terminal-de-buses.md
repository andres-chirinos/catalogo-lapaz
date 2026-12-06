---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN LA TERMINAL DE BUSES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN LA TERMINAL DE
  BUSES, 2010 - 2021 (p) ((En bolivianos)). Fuente: Entidad Descentralizada Municipal Terminal de Buses
  La Paz.'
resource: /nodes/c543-inversion-programada-y-ejecutada-en-la-terminal-de-buses/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c543-inversion-programada-y-ejecutada-en-la-terminal-de-buses/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN LA TERMINAL DE BUSES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=543&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=543
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c543-inversion-programada-y-ejecutada-en-la-terminal-de-buses/datapackage.yaml
    sha256: bae8a24105d5c70383b35ce7edcfc0f1751aac4139daa06ad14370ff034190e8
  distributions:
  - path: /nodes/c543-inversion-programada-y-ejecutada-en-la-terminal-de-buses/data.csv
    sha256: 4a7a38ab1733c4535fa865f37c0166c3120f9c754d19df0e0c586a8426d3598a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN LA TERMINAL DE BUSES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN LA TERMINAL DE BUSES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `543` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-09T18:11:40.860Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c543-inversion-programada-y-ejecutada-en-la-terminal-de-buses/datapackage.yaml) y [`data.csv`](../nodes/c543-inversion-programada-y-ejecutada-en-la-terminal-de-buses/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: En la gestión 2025 no se realizó la división en la inversión programada y ejecutada para la terminal de Buses La Paz y Minasa, se destinaron presupuesto a ambas en la misma Categoría Programática

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c543-inversion-programada-y-ejecutada-en-la-terminal-de-buses/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=543&o=c`, API `GET cuadro/543`).
