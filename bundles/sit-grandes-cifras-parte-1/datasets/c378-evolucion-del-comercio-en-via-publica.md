---
type: Dataset
title: EVOLUCIÓN DEL COMERCIO EN VÍA PÚBLICA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EVOLUCIÓN DEL COMERCIO EN VÍA PÚBLICA, 2010 - 2021
  (p) ((En número y en porcentaje)). Fuente: Despacho Alcalde Municipal - Dirección Municipal de Gobernabilidad.'
resource: /nodes/c378-evolucion-del-comercio-en-via-publica/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c378-evolucion-del-comercio-en-via-publica/datapackage.yaml
  title: Contrato Frictionless Data Package de EVOLUCIÓN DEL COMERCIO EN VÍA PÚBLICA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=378&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=378
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c378-evolucion-del-comercio-en-via-publica/datapackage.yaml
    sha256: fdc2bf0e62d5a7c293945274ec6e25e133f21dcaafdcc16b2d0a6fe0d8063545
  distributions:
  - path: /nodes/c378-evolucion-del-comercio-en-via-publica/data.csv
    sha256: 6f33d80152bbdefc764e930fbdb70945355f670bee6eb0dc4c95a98159360387
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# EVOLUCIÓN DEL COMERCIO EN VÍA PÚBLICA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EVOLUCIÓN DEL COMERCIO EN VÍA PÚBLICA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `378` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección Municipal de Gobernabilidad
- **Unidad de medida:** (En número y en porcentaje)
- **Última actualización SIT:** `2026-09-07T16:26:49.183Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c378-evolucion-del-comercio-en-via-publica/datapackage.yaml) y [`data.csv`](../nodes/c378-evolucion-del-comercio-en-via-publica/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c378-evolucion-del-comercio-en-via-publica/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=378&o=c`, API `GET cuadro/378`).
