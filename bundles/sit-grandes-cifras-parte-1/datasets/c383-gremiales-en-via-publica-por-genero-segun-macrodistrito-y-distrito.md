---
type: Dataset
title: GREMIALES EN VÍA PÚBLICA POR GÉNERO SEGÚN MACRODISTRITO Y DISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GREMIALES EN VÍA PÚBLICA POR GÉNERO SEGÚN MACRODISTRITO
  Y DISTRITO, 2010 - 2022 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo Económico - Dirección
  de Actividades Económicas y Mercados.'
resource: /nodes/c383-gremiales-en-via-publica-por-genero-segun-macrodistrito-y-distrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c383-gremiales-en-via-publica-por-genero-segun-macrodistrito-y-distrito/datapackage.yaml
  title: Contrato Frictionless Data Package de GREMIALES EN VÍA PÚBLICA POR GÉNERO SEGÚN MACRODISTRITO
    Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=383&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=383
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c383-gremiales-en-via-publica-por-genero-segun-macrodistrito-y-distrito/datapackage.yaml
    sha256: 8fce69c3dc02f869158895884e53b07a9402d086ffbd0b9b9a770db9833114a8
  distributions:
  - path: /nodes/c383-gremiales-en-via-publica-por-genero-segun-macrodistrito-y-distrito/data.csv
    sha256: 1f16b1db3d2af18a2aa58fbc503ebde9120e91b99543bebade4d68e37f0a4ef7
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# GREMIALES EN VÍA PÚBLICA POR GÉNERO SEGÚN MACRODISTRITO Y DISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GREMIALES EN VÍA PÚBLICA POR GÉNERO SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `383` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Económico - Dirección de Actividades Económicas y Mercados
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-08T21:18:13.456Z`
- **Registros extraídos:** 336 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c383-gremiales-en-via-publica-por-genero-segun-macrodistrito-y-distrito/datapackage.yaml) y [`data.csv`](../nodes/c383-gremiales-en-via-publica-por-genero-segun-macrodistrito-y-distrito/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c383-gremiales-en-via-publica-por-genero-segun-macrodistrito-y-distrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=383&o=c`, API `GET cuadro/383`).
